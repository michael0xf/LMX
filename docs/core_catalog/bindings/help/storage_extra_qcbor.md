# storage_extra:qcbor — method reference

Pinned source version: `1.7.0 header/CMake version at pinned snapshot`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_68f759436cc20ed5"></a>
## `QCBORDecode_EndCheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_EndCheck ( QCBORDecodeContext * pCtx )
```

Tell whether cursor is at end of the input.

Public function, see header qcbor/qcbor_decode.h file

**Result:** Error code possibly indicating end of input.

This returns the same as QCBORDecode_GetError() except that @ref
QCBOR_ERR_NO_MORE_ITEMS is returned if the travseral cursor is at
the end of the CBOR input bytes (not the end of an entered array or
map).

**Call shape [`QCBORDecode_EndCheck`](../document.lm2#L13731):**

```lm2
document\binary\qcbor\QCBORDecode_EndCheck(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3218)

Source: [qcbor_decode.c:3214](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3214) · [qcbor_decode.h:1113](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1113) · [qcbor_decode.h:1126](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1126)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_a6c23271a94b39e4"></a>
## `QCBORDecode_EnterArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItem` | `@QCBORItem` | [out] The optionally returned QCBORItem that has the label and tags for the array. May be `NULL` (and usually is).  This enters an array for decoding in bounded mode. The items in the array are decoded in order the same as when not in bounded mode, but the decoding will not proceed past the end or the array.  The typical way to iterate over items in an array is to call QCBORDecode_VGetNext() until QCBORDecode_GetError() returns |

```c
static void QCBORDecode_EnterArray ( QCBORDecodeContext * pCtx , QCBORItem * pItem )
```

Enter an array for decoding in bounded mode.

QCBOR_ERR_NO_MORE_ITEMS. Other methods like QCBORDecode_GetInt64(),
QCBORDecode_GetBignum() and such may also called until
QCBORDecode_GetError() doesn't return QCBOR_SUCCESS.

Another option is to get the array item count from
pItem->val.uCount, but note that that will not work with
indefinte-length arrays, where as QCBORDecode_GetError() will.

Nested decoding of arrays may be handled by calling
QCBORDecode_EnterArray() or by using QCBORDecode_VGetNext() to
descend into and back out of the nested array.

QCBORDecode_Rewind() can be called to restart decoding from the
first item in the array.

When all decoding in an array is complete, QCBORDecode_ExitArray() must
be called. It is a decoding error to not have a corresponding call
to QCBORDecode_ExitArray() for every call to QCBORDecode_EnterArray().
If not, `QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN` will be returned when
QCBORDecode_Finish() is called.

After QCBORDecode_ExitArray() is called the traversal cusor is at
the item right after the array. This is true whether or not all
items in the array were consumed. QCBORDecode_ExitArray() can even
be called right after QCBORDecode_EnterArray() as a way to skip
over an array and all its contents.

This works the same for definite and indefinite length arrays.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

If attempting to enter a data item that is not an array
QCBOR_ERR_UNEXPECTED_TYPE wil be set.

Nested arrays and maps may be entered to a depth of
QCBOR_MAX_ARRAY_NESTING.

See also QCBORDecode_ExitArray(), QCBORDecode_EnterMap(),
QCBORDecode_EnterBstrWrapped() and QCBORDecode_GetArray().

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterArray`](../document.lm2#L10178):**

```lm2
document\binary\qcbor\QCBORDecode_EnterArray(input_pCtx input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2256)

Source: [qcbor_spiffy_decode.h:650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L650) · [qcbor_spiffy_decode.h:705](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L705)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L705)


<a id="method-capi_84785822a1b275a1"></a>
## `QCBORDecode_EnterArrayFromMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uLabel` | `int64_t` | Integer key selecting the CBOR map entry to decode. † |

```c
void QCBORDecode_EnterArrayFromMapN ( QCBORDecodeContext * pMe , int64_t uLabel )
```

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterArrayFromMapN`](../document.lm2#L9595):**

```lm2
document\binary\qcbor\QCBORDecode_EnterArrayFromMapN(input_pMe input_uLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4116)

Source: [qcbor_decode.c:4112](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4112) · [qcbor_spiffy_decode.h:708](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L708) · [qcbor_decode.c:4112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L4112)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterArrayFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L708)


<a id="method-capi_72788ab6dad08ce3"></a>
## `QCBORDecode_EnterArrayFromMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
void QCBORDecode_EnterArrayFromMapSZ ( QCBORDecodeContext * pMe , const char * szLabel )
```

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterArrayFromMapSZ`](../document.lm2#L9059):**

```lm2
document\binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(input_pMe input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4131)

Source: [qcbor_decode.c:4127](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4127) · [qcbor_spiffy_decode.h:711](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L711)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterArrayFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L711)


<a id="method-capi_2928f73f1a1cb071"></a>
## `QCBORDecode_EnterBstrWrapped`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pBstr` | `@UsefulBufC` | [out] Pointer and length of byte-string wrapped CBOR (optional).  This is for use on some CBOR that has been wrapped in a byte string. There are several ways that this can occur.  First is tag 24 and tag 63. Tag 24 wraps a single CBOR data item and 63 a CBOR sequence.  This implementation doesn't distinguish between the two (it would be more code and doesn't seem important).  The `Tag`-Usage discussion on the tag requirement applies here just the same as any other tag.  In other cases, CBOR is wrapped in a byte string, but it is identified as CBOR by other means. The contents of a COSE payload are one example of that. They can be identified by the COSE content type, or they can be identified as CBOR indirectly by the protocol that uses COSE. for example, if a blob of CBOR is identified as a CWT, then the COSE payload is CBOR.  To enter into CBOR of this type use the `QCBOR_TAG_REQUIREMENT_NOT_A_TAG` as the \c uTagRequirement argument.  Note that byte string wrapped CBOR can also be decoded by getting the byte string with QCBORDecode_GetItem() or QCBORDecode_GetByteString() and feeding it into another instance of QCBORDecode. Doing it with this function has the advantage of using less memory as another instance of QCBORDecode is not necessary.  When the wrapped CBOR is entered with this function, the pre-order traversal and such are bounded to the wrapped CBOR. QCBORDecode_ExitBstrWrapped() must be called to resume processing CBOR outside the wrapped CBOR.  This does not work on indefinite-length strings. The error `QCBOR_ERR_CANNOT_ENTER_ALLOCATED_STRING` will be set.  If `pBstr` is not `NULL` the pointer and length of the wrapped CBOR will be returned. This is usually not needed, but sometimes useful, particularly in the case of verifying signed data like the COSE payload. This is usually the pointer and length of the data is that is hashed or MACed.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See also QCBORDecode_ExitBstrWrapped(), QCBORDecode_EnterMap() and QCBORDecode_EnterArray(). |

```c
void QCBORDecode_EnterBstrWrapped ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pBstr )
```

Decode some byte-string wrapped CBOR.

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterBstrWrapped`](../document.lm2#L10735):**

```lm2
document\binary\qcbor\QCBORDecode_EnterBstrWrapped(input_pCtx input_uTagRequirement input_pBstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4451)

Source: [qcbor_spiffy_decode.h:1950](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1950) · [qcbor_spiffy_decode.h:2002](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2002)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterBstrWrapped](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2002)


<a id="method-capi_01f4e009dbd3f7e3"></a>
## `QCBORDecode_EnterBstrWrappedFromMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pBstr` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_EnterBstrWrappedFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pBstr )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterBstrWrappedFromMapN`](../document.lm2#L9943):**

```lm2
document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(input_pCtx input_nLabel input_uTagRequirement input_pBstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4467)

Source: [qcbor_spiffy_decode.h:2007](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2007)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterBstrWrappedFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2007)


<a id="method-capi_b37ed48811b60e79"></a>
## `QCBORDecode_EnterBstrWrappedFromMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pBstr` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_EnterBstrWrappedFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pBstr )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterBstrWrappedFromMapSZ`](../document.lm2#L9399):**

```lm2
document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pBstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4483)

Source: [qcbor_spiffy_decode.h:2013](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2013)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterBstrWrappedFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2013)


<a id="method-capi_68d6dd2a23e4c6ca"></a>
## `QCBORDecode_EnterMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItem` | `@QCBORItem` | [out] The optionally returned QCBORItem that has the label and tags for the map. May be `NULL` (and usually is).  The next item in the CBOR input must be map or this sets an error.  This puts the decoder in bounded mode which narrows decoding to the map entered and enables getting items by label.  All items in the map must be well-formed to be able to search it by label because a full traversal is done for each search. If not, the search will retun an error for the item that is not well-formed. This will be the first non-well-formed item which may not be the item with the label that is the target of the search.  Nested maps can be decoded like this by entering each map in turn.  Call QCBORDecode_ExitMap() to exit the current map decoding level. When all map decoding layers are exited then bounded mode is fully exited.  While in bounded mode, QCBORDecode_GetNext() works as usual on the map and the traversal cursor is maintained. It starts out at the first item in the map just entered. Attempts to get items off the end of the map will give error `QCBOR_ERR_NO_MORE_ITEMS` rather going to the next item after the map as it would when not in bounded mode.  It is possible to mix use of the traversal cursor with the fetching of items in a map by label with the caveat that fetching non-aggregate items by label behaves differently from entering subordinate aggregate items by label.  See dicussion in `SpiffyDecode`.  Exiting leaves the traversal cursor at the data item following the last entry in the map or at the end of the input CBOR if there nothing after the map.  Entering and Exiting a map is a way to skip over an entire map and its contents. After QCBORDecode_ExitMap(), the traversal cursor will be at the first item after the map.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See also QCBORDecode_EnterArray() and QCBORDecode_EnterBstrWrapped().  Entering and exiting any nested combination of maps, arrays and bstr-wrapped CBOR is supported up to the maximum of `QCBOR_MAX_ARRAY_NESTING`.  See also QCBORDecode_GetMap(). |

```c
static void QCBORDecode_EnterMap ( QCBORDecodeContext * pCtx , QCBORItem * pItem )
```

Enter a map for decoding and searching.

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterMap`](../document.lm2#L10204):**

```lm2
document\binary\qcbor\QCBORDecode_EnterMap(input_pCtx input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2251)

Source: [qcbor_spiffy_decode.h:796](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L796) · [qcbor_spiffy_decode.h:851](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L851)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L851)


<a id="method-capi_aac9a0f6db3def5a"></a>
## `QCBORDecode_EnterMapFromMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
void QCBORDecode_EnterMapFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel )
```

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterMapFromMapN`](../document.lm2#L9572):**

```lm2
document\binary\qcbor\QCBORDecode_EnterMapFromMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4079)

Source: [qcbor_decode.c:4075](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4075) · [qcbor_spiffy_decode.h:854](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L854)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterMapFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L854)


<a id="method-capi_6879d6e6fc80f44e"></a>
## `QCBORDecode_EnterMapFromMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
void QCBORDecode_EnterMapFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterMapFromMapSZ`](../document.lm2#L9036):**

```lm2
document\binary\qcbor\QCBORDecode_EnterMapFromMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4096)

Source: [qcbor_decode.c:4092](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4092) · [qcbor_spiffy_decode.h:857](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L857)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterMapFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L857)


<a id="method-capi_0aca1ce275336039"></a>
## `QCBORDecode_ExitArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  An array must have been entered for this to succeed.  The items in the array that was entered do not have to have been consumed for this to succeed.  This sets the traversal cursor to the item after the array that was exited.  This will result in an error if any item in the array is not well formed (since all items in the array must be decoded to find its end), or there are not enough items in the array. |

```c
static void QCBORDecode_ExitArray ( QCBORDecodeContext * pCtx )
```

Exit an array that has been enetered.

**Native result:** `void`.

**Call shape [`QCBORDecode_ExitArray`](../document.lm2#L13804):**

```lm2
document\binary\qcbor\QCBORDecode_ExitArray(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2262)

Source: [qcbor_spiffy_decode.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L714) · [qcbor_spiffy_decode.h:732](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L732)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_ExitArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L732)


<a id="method-capi_e5e2233ceb82b1b7"></a>
## `QCBORDecode_ExitBstrWrapped`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  Bstr-wrapped CBOR must have been entered for this to succeed.  The items in the wrapped CBOR that was entered do not have to have been consumed for this to succeed.  The this sets the traversal cursor to the item after the byte string that was exited. |

```c
void QCBORDecode_ExitBstrWrapped ( QCBORDecodeContext * pCtx )
```

Exit some bstr-wrapped CBOR has been enetered.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_ExitBstrWrapped`](../document.lm2#L13812):**

```lm2
document\binary\qcbor\QCBORDecode_ExitBstrWrapped(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4499)

Source: [qcbor_decode.c:4495](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4495) · [qcbor_spiffy_decode.h:2019](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2019) · [qcbor_spiffy_decode.h:2033](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2033)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_ExitBstrWrapped](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2033)


<a id="method-capi_1d9b3ce434185c7f"></a>
## `QCBORDecode_ExitMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  A map must have been entered for this to succeed.  The items in the map that was entered do not have to have been consumed for this to succeed.  This sets the traversal cursor to the item after the map that was exited.  This will result in an error if any item in the map is not well formed (since all items in the map must be decoded to find its end), or there are not enough items in the map. |

```c
static void QCBORDecode_ExitMap ( QCBORDecodeContext * pCtx )
```

Exit a map that has been enetered.

**Native result:** `void`.

**Call shape [`QCBORDecode_ExitMap`](../document.lm2#L13822):**

```lm2
document\binary\qcbor\QCBORDecode_ExitMap(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2268)

Source: [qcbor_spiffy_decode.h:860](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L860) · [qcbor_spiffy_decode.h:878](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L878)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_ExitMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L878)


<a id="method-capi_c46dc32f0a97fc64"></a>
## `QCBORDecode_Finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The context to check. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_Finish ( QCBORDecodeContext * pCtx )
```

Check that a decode completed successfully.

QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN
or `QCBOR_ERR_EXTRA_BYTES`.

This calls the destructor for the string allocator, if one is in
use. Because of this, It can't be called multiple times like
QCBORDecode_PartialFinish().

Some CBOR protocols use a CBOR sequence defined in [RFC 8742]
(https://tools.ietf.org/html/rfc8742). A CBOR sequence typically
doesn't start out with a map or an array. The end of the CBOR is
determined in some other way, perhaps by external framing, or by
the occurrence of some particular CBOR data item or such. The
buffer given to decode must start out with valid CBOR, but it can
have extra bytes at the end that are not CBOR or CBOR that is to be
ignored.

QCBORDecode_Finish() should still be called when decoding CBOR
sequences to check that the input decoded was well-formed. If the
input was well-formed and there are extra bytes at the end @ref
QCBOR_ERR_EXTRA_BYTES will be returned.  This can be considered a
successful decode.  See also QCBORDecode_PartialFinish().

Public function, see header qcbor/qcbor_decode.h file

**Result:** The internal tracked decode error or `QCBOR_SUCCESS`.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

This should always be called at the end of a decode to determine if
it completed successfully.  For some protocols, checking the return
value here may be the only error check necessary.

This returns the internal tracked error if the decoder is in the
error state, the same one returned by QCBORDecode_GetError().  This
performs final checks at the end of the decode, and may also return

**Call shape [`QCBORDecode_Finish`](../document.lm2#L13742):**

```lm2
document\binary\qcbor\QCBORDecode_Finish(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2885)

Source: [qcbor_decode.c:2881](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2881) · [qcbor_decode.h:1189](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1189) · [qcbor_decode.h:1228](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1228)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_437e63fdca1688e8"></a>
## `QCBORDecode_GetAndResetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |

**LMX result type:** `QCBORError`.

```c
static QCBORError QCBORDecode_GetAndResetError ( QCBORDecodeContext * pCtx )
```

Get and reset the decoding error.

**Result:** The decoding error.

This returns the same as QCBORDecode_GetError() and also resets the
error state to `QCBOR_SUCCESS`.

**Call shape [`QCBORDecode_GetAndResetError`](../document.lm2#L13750):**

```lm2
document\binary\qcbor\QCBORDecode_GetAndResetError(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1662)

Source: [qcbor_decode.h:1304](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1304) · [qcbor_decode.h:1314](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1314)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_9fd894c50f7b67a4"></a>
## `QCBORDecode_GetArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItem` | `@QCBORItem` | [out] Place to return the item. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Place to return pointer and length of the array.  The next item to decode must be an array.  The encoded bytes of the array will be returned. They can be decoded by another decoder instance. |

```c
static void QCBORDecode_GetArray ( QCBORDecodeContext * pCtx , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

Get the encoded bytes that make up an array.

pItem will have the label and tags for the array. It is filled
in the same as if QCBORDecode_GetNext() were called on the array item. In
particular, the array count will be filled in for definite-length
arrays and set to `UINT16_MAX` for indefinite-length arrays.

This works on both definite and indefinite length arrays (unless
indefinite length array decoding has been disabled).

The pointer returned is to the data item that opens the array. The
length in bytes includes it and all the member data items. If the array
occurs in another map and thus has a label, the label is not included
in what is returned.

If the array is preceeded by tags, those encoded tags are included
in the encoded CBOR that is returned.

QCBORDecode_GetArray() consumes the entire array and leaves the
traversal cursor at the item after the array.
QCBORDecode_GetArrayFromMapN() and QCBORDecode_GetArrayFromMapSZ()
don't affect the traversal cursor.

This traverses the whole array and every subordinate array or map in
it. This is necessary to determine the length of the array.

This will fail if any item in the array is not well-formed.

This uses a few hundred bytes of stack, more than most methods.

See also QCBORDecode_EnterArray().

**Native result:** `void`.

**Call shape [`QCBORDecode_GetArray`](../document.lm2#L10262):**

```lm2
document\binary\qcbor\QCBORDecode_GetArray(input_pCtx input_pItem input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2291)

Source: [qcbor_spiffy_decode.h:736](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L736) · [qcbor_spiffy_decode.h:779](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L779)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L779)


<a id="method-capi_dfccf4ca4e04e607"></a>
## `QCBORDecode_GetArrayFromMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pEncodedCBOR` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetArrayFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetArrayFromMapN`](../document.lm2#L9626):**

```lm2
document\binary\qcbor\QCBORDecode_GetArrayFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2300)

Source: [qcbor_spiffy_decode.h:784](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L784)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetArrayFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L784)


<a id="method-capi_106eec530b745175"></a>
## `QCBORDecode_GetArrayFromMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pEncodedCBOR` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetArrayFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetArrayFromMapSZ`](../document.lm2#L9090):**

```lm2
document\binary\qcbor\QCBORDecode_GetArrayFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2316)

Source: [qcbor_spiffy_decode.h:790](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L790)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetArrayFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L790)


<a id="method-capi_48275e1d7760fb04"></a>
## `QCBORDecode_GetB64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pB64Text` | `@UsefulBufC` | [out] The decoded base64 text.  This decodes a standard CBOR base64 tag, integer tag number of 34, or encoded CBOR that is not a tag, that is base64 encoded bytes encoded in a text string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  Note that this does not actually remove the base64 encoding.  See also `CBOR_TAG_B64`, QCBOREncode_AddB64Text() and |

```c
static void QCBORDecode_GetB64 ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

Decode the next item as base64 encoded text.

QCBOR_TYPE_BASE64.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64`](../document.lm2#L10692):**

```lm2
document\binary\qcbor\QCBORDecode_GetB64(input_pCtx input_uTagRequirement input_pB64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2817)

Source: [qcbor_spiffy_decode.h:1751](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1751) · [qcbor_spiffy_decode.h:1772](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1772)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1772)


<a id="method-capi_ef0e3b8ac8d35bdb"></a>
## `QCBORDecode_GetB64InMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pB64Text` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetB64InMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64InMapN`](../document.lm2#L9921):**

```lm2
document\binary\qcbor\QCBORDecode_GetB64InMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2832)

Source: [qcbor_spiffy_decode.h:1777](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1777)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64InMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1777)


<a id="method-capi_b341e277a9e0c08c"></a>
## `QCBORDecode_GetB64InMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pB64Text` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetB64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64InMapSZ`](../document.lm2#L9377):**

```lm2
document\binary\qcbor\QCBORDecode_GetB64InMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2848)

Source: [qcbor_spiffy_decode.h:1783](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1783)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64InMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1783)


<a id="method-capi_8ec51c10b8f23db6"></a>
## `QCBORDecode_GetB64URL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pB64Text` | `@UsefulBufC` | [out] The decoded base64 text.  This decodes a standard CBOR base64url tag, integer tag number of 33, or encoded CBOR that is not a tag, that is base64url encoded bytes encoded in a text string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  Note that this does not actually remove the base64url encoding.  See also `CBOR_TAG_B64URL`, QCBOREncode_AddTB64URLText() and |

```c
static void QCBORDecode_GetB64URL ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

Decode the next item as base64URL encoded text.

QCBOR_TYPE_BASE64URL.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64URL`](../document.lm2#L10704):**

```lm2
document\binary\qcbor\QCBORDecode_GetB64URL(input_pCtx input_uTagRequirement input_pB64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2864)

Source: [qcbor_spiffy_decode.h:1788](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1788) · [qcbor_spiffy_decode.h:1809](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1809)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64URL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1809)


<a id="method-capi_63a3d6d4803e202d"></a>
## `QCBORDecode_GetB64URLInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pB64Text` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetB64URLInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64URLInMapN`](../document.lm2#L9929):**

```lm2
document\binary\qcbor\QCBORDecode_GetB64URLInMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2879)

Source: [qcbor_spiffy_decode.h:1814](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1814)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64URLInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1814)


<a id="method-capi_b53fb4b2bbd70442"></a>
## `QCBORDecode_GetB64URLInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pB64Text` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetB64URLInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64URLInMapSZ`](../document.lm2#L9385):**

```lm2
document\binary\qcbor\QCBORDecode_GetB64URLInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2895)

Source: [qcbor_spiffy_decode.h:1820](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1820)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64URLInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1820)


<a id="method-capi_c235b44fb7f0aa02"></a>
## `QCBORDecode_GetBigFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnMantissa` | `@int64_t` | [out] The mantissa. |
| `pnExponent` | `@int64_t` | [out] The base 2 exponent.  This decodes a standard CBOR big float, integer tag number of 5, or encoded CBOR that is not a tag, but borrows the content format.  This is the same as QCBORDecode_GetDecimalFraction() with the important distinction that the value is computed by:  mantissa * ( 2 ** exponent )  If the mantissa is a tag that is a positive or negative big number, this will attempt to fit it into the int64_t that `pnMantissa` is and set an overflow error if it doesn't fit.  See also QCBORDecode_GetInt64ConvertAll(), QCBORDecode_GetUInt64ConvertAll() and QCBORDecode_GetDoubleConvertAll() which can convert big floats.  See also `CBOR_TAG_BIGFLOAT`, QCBOREncode_AddTBigFloat(), @ref QCBOR_TYPE_BIGFLOAT and QCBORDecode_GetBigFloatBig(). |

```c
void QCBORDecode_GetBigFloat ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

Decode the next item as a big float.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloat`](../document.lm2#L10910):**

```lm2
document\binary\qcbor\QCBORDecode_GetBigFloat(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7191)

Source: [qcbor_spiffy_decode.h:1612](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1612) · [qcbor_spiffy_decode.h:1640](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1640)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1640)


<a id="method-capi_649f8d0f0917d253"></a>
## `QCBORDecode_GetBigFloatBig`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `MantissaBuffer` | `UsefulBuf` | [in] The buffer in which to put the mantissa. |
| `pMantissa` | `@UsefulBufC` | [out] The big num mantissa. |
| `pbMantissaIsNegative` | `@native_bool` | [out] Is `true` if `pMantissa` is negative. |
| `pnExponent` | `@int64_t` | [out] The base 2 exponent.  This is the same as QCBORDecode_GetDecimalFractionBig() with the important distinction that the value is computed by:  mantissa * ( 2 ** exponent )  This has the same issue with negative mantissas as QCBORDecode_GetDecimalFractionBig().  See also QCBORDecode_GetInt64ConvertAll(), QCBORDecode_GetUInt64ConvertAll() and QCBORDecode_GetDoubleConvertAll() which can convert big floats.  See also `CBOR_TAG_BIGFLOAT`, QCBOREncode_AddTBigFloat(), |

```c
void QCBORDecode_GetBigFloatBig ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

Decode the next item as a big float with a big number mantissa.

QCBOR_TYPE_BIGFLOAT and QCBORDecode_GetBigFloat().

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloatBig`](../document.lm2#L10620):**

```lm2
document\binary\qcbor\QCBORDecode_GetBigFloatBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7277)

Source: [qcbor_spiffy_decode.h:1660](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1660) · [qcbor_spiffy_decode.h:1686](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1686)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatBig](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1686)


<a id="method-capi_911b17b72d9bfc62"></a>
## `QCBORDecode_GetBigFloatBigInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MantissaBuffer` | `UsefulBuf` | Buffer view pairing a data address with its length. † |
| `pMantissa` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbMantissaIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |
| `pnExponent` | `@int64_t` | Receives the base-2 exponent of the decoded bigfloat value. † |

```c
void QCBORDecode_GetBigFloatBigInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloatBigInMapN`](../document.lm2#L9870):**

```lm2
document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7309)

Source: [qcbor_spiffy_decode.h:1694](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1694)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatBigInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1694)


<a id="method-capi_a74b2b12c64faf8e"></a>
## `QCBORDecode_GetBigFloatBigInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MantissaBuffer` | `UsefulBuf` | Buffer view pairing a data address with its length. † |
| `pMantissa` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbMantissaIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |
| `pnExponent` | `@int64_t` | Receives the base-2 exponent of the decoded bigfloat value. † |

```c
void QCBORDecode_GetBigFloatBigInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloatBigInMapSZ`](../document.lm2#L9335):**

```lm2
document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7342)

Source: [qcbor_spiffy_decode.h:1703](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1703)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatBigInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1703)


<a id="method-capi_2188b27a74c9fdc2"></a>
## `QCBORDecode_GetBigFloatInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnMantissa` | `@int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `pnExponent` | `@int64_t` | Receives the base-2 exponent of the decoded bigfloat value. † |

```c
void QCBORDecode_GetBigFloatInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloatInMapN`](../document.lm2#L10088):**

```lm2
document\binary\qcbor\QCBORDecode_GetBigFloatInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7219)

Source: [qcbor_spiffy_decode.h:1646](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1646)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1646)


<a id="method-capi_2a9603369b985c79"></a>
## `QCBORDecode_GetBigFloatInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnMantissa` | `@int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `pnExponent` | `@int64_t` | Receives the base-2 exponent of the decoded bigfloat value. † |

```c
void QCBORDecode_GetBigFloatInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloatInMapSZ`](../document.lm2#L9544):**

```lm2
document\binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7248)

Source: [qcbor_spiffy_decode.h:1653](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1653)


<a id="method-capi_3aed8a430d485ca3"></a>
## `QCBORDecode_GetBignum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pValue` | `@UsefulBufC` | [out] The returned big number. |
| `pbIsNegative` | `@native_bool` | [out] Is `true` if the big number is negative. This is only valid when `uTagRequirement` is |

```c
void QCBORDecode_GetBignum ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pValue , bool * pbIsNegative )
```

Decode the next item as a big number.

QCBOR_TAG_REQUIREMENT_TAG.

This decodes a standard CBOR big number, integer tag number of 2 or
3, or encoded CBOR that is not a tag, but borrows the content
format.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

The big number is in network byte order. The first byte in @c
pValue is the most significant byte. There may be leading zeros.

The negative value is computed as -1 - n, where n is the postive
big number in `pValue.` There is no standard representation for
big numbers, positive or negative in C, so this implementation
leaves it up to the caller to apply this computation for negative
big numbers.

RFC 8949 preferred serialization requires that big numbers
that fit into integers be encoded as integers. This function
will error if the input CBOR is a type 0 or 1 integers. A
future version of QCBOR fixes this, but in the mean time
the application must handle this manually.

See `Tag`-Usage for discussion on tag requirements.

Determination of the sign of the big number depends on the tag
requirement of the protocol using the big number. If the protocol
requires tagging, `QCBOR_TAG_REQUIREMENT_TAG`, then the sign
indication is in the protocol and `pbIsNegative` indicates the
sign. If the protocol doesn't use a tag, `QCBOR_TAG_REQUIREMENT_NOT_A_TAG`,
then the protocol design must have some way of indicating the sign.

See also QCBORDecode_GetInt64ConvertAll(),
QCBORDecode_GetUInt64ConvertAll() and
QCBORDecode_GetDoubleConvertAll() which can convert big numbers.

See also `CBOR_TAG_POS_BIGNUM`, `CBOR_TAG_NEG_BIGNUM`,
QCBOREncode_AddTPositiveBignum(), QCBOREncode_AddTNegativeBignum(),
QCBOR_TYPE_POSBIGNUM and `QCBOR_TYPE_NEGBIGNUM`.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBignum`](../document.lm2#L10846):**

```lm2
document\binary\qcbor\QCBORDecode_GetBignum(input_pCtx input_uTagRequirement input_pValue input_pbIsNegative)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4957)

Source: [qcbor_spiffy_decode.h:1402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1402) · [qcbor_spiffy_decode.h:1451](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1451)


<a id="method-capi_08e421a21f242338"></a>
## `QCBORDecode_GetBignumInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pValue` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |

```c
void QCBORDecode_GetBignumInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pValue , bool * pbIsNegative )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBignumInMapN`](../document.lm2#L10040):**

```lm2
document\binary\qcbor\QCBORDecode_GetBignumInMapN(input_pCtx input_nLabel input_uTagRequirement input_pValue input_pbIsNegative)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4979)

Source: [qcbor_spiffy_decode.h:1457](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1457)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBignumInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1457)


<a id="method-capi_d7edbfc5536ee5b3"></a>
## `QCBORDecode_GetBignumInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pValue` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |

```c
void QCBORDecode_GetBignumInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pValue , bool * pbIsNegative )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBignumInMapSZ`](../document.lm2#L9496):**

```lm2
document\binary\qcbor\QCBORDecode_GetBignumInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pValue input_pbIsNegative)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:5002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5002)

Source: [qcbor_spiffy_decode.h:1464](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1464)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBignumInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1464)


<a id="method-capi_87927bc4249dc322"></a>
## `QCBORDecode_GetBinaryUUID`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pUUID` | `@UsefulBufC` | [out] The decoded UUID  This decodes a standard CBOR UUID tag, integer tag number of 37, or encoded CBOR that is not a tag, that is a UUID encoded in a byte string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_BIN_UUID`, QCBOREncode_AddTBinaryUUID() and |

```c
static void QCBORDecode_GetBinaryUUID ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pUUID )
```

Decode the next item as a UUID.

QCBOR_TYPE_UUID.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBinaryUUID`](../document.lm2#L10810):**

```lm2
document\binary\qcbor\QCBORDecode_GetBinaryUUID(input_pCtx input_uTagRequirement input_pUUID)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3021)

Source: [qcbor_spiffy_decode.h:1913](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1913) · [qcbor_spiffy_decode.h:1932](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1932)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBinaryUUID](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1932)


<a id="method-capi_c36eb74f122f813a"></a>
## `QCBORDecode_GetBinaryUUIDInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pUUID` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetBinaryUUIDInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pUUID )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBinaryUUIDInMapN`](../document.lm2#L10007):**

```lm2
document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(input_pCtx input_nLabel input_uTagRequirement input_pUUID)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:3036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3036)

Source: [qcbor_spiffy_decode.h:1937](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1937)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBinaryUUIDInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1937)


<a id="method-capi_5cdc575c2bfcd25f"></a>
## `QCBORDecode_GetBinaryUUIDInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pUUID` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetBinaryUUIDInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pUUID )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBinaryUUIDInMapSZ`](../document.lm2#L9463):**

```lm2
document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pUUID)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:3052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3052)

Source: [qcbor_spiffy_decode.h:1943](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBinaryUUIDInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1943)


<a id="method-capi_27686f8d5cf74f40"></a>
## `QCBORDecode_GetBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pbBool` | `@native_bool` | [out] The decoded byte string.  The CBOR item to decode must be either the CBOR simple value (CBOR type 7) `true` or `false.`  Please see `Decode`-Errors-Overview "Decode Errors Overview". If the CBOR item to decode is not true or false the @ref QCBOR_ERR_UNEXPECTED_TYPE error is set. |

```c
void QCBORDecode_GetBool ( QCBORDecodeContext * pCtx , bool * pbBool )
```

Decode the next item as a Boolean.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBool`](../document.lm2#L10409):**

```lm2
document\binary\qcbor\QCBORDecode_GetBool(input_pCtx input_pbBool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4567)

Source: [qcbor_decode.c:4563](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4563) · [qcbor_spiffy_decode.h:1127](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1127) · [qcbor_spiffy_decode.h:1141](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1141)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBool](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1141)


<a id="method-capi_834b21dd3cd1a045"></a>
## `QCBORDecode_GetBoolInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `pbBool` | `@native_bool` | Receives the decoded CBOR Boolean value. † |

```c
void QCBORDecode_GetBoolInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , bool * pbBool )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBoolInMapN`](../document.lm2#L9698):**

```lm2
document\binary\qcbor\QCBORDecode_GetBoolInMapN(input_pCtx input_nLabel input_pbBool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4579)

Source: [qcbor_spiffy_decode.h:1144](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1144)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBoolInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1144)


<a id="method-capi_a7f35d7f0e950820"></a>
## `QCBORDecode_GetBoolInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `pbBool` | `@native_bool` | Receives the decoded CBOR Boolean value. † |

```c
void QCBORDecode_GetBoolInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , bool * pbBool )
```

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBoolInMapSZ`](../document.lm2#L9163):**

```lm2
document\binary\qcbor\QCBORDecode_GetBoolInMapSZ(input_pCtx input_szLabel input_pbBool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4593)

Source: [qcbor_decode.c:4589](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4589) · [qcbor_spiffy_decode.h:1149](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1149) · [qcbor_decode.c:4589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L4589)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBoolInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1149)


<a id="method-capi_cef7cbad33ab23d6"></a>
## `QCBORDecode_GetByteString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pBytes` | `@UsefulBufC` | [out] The decoded byte string.  The CBOR item to decode must be a byte string, CBOR type 2.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  If the CBOR item to decode is not a byte string, the |

```c
static void QCBORDecode_GetByteString ( QCBORDecodeContext * pCtx , UsefulBufC * pBytes )
```

Decode the next item as a byte string

QCBOR_ERR_UNEXPECTED_TYPE error is set.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetByteString`](../document.lm2#L10301):**

```lm2
document\binary\qcbor\QCBORDecode_GetByteString(input_pCtx input_pBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2527)

Source: [qcbor_spiffy_decode.h:460](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L460) · [qcbor_spiffy_decode.h:474](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L474)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetByteString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L474)


<a id="method-capi_3c090c61e6666667"></a>
## `QCBORDecode_GetByteStringInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `pBytes` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetByteStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , UsefulBufC * pBytes )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetByteStringInMapN`](../document.lm2#L9647):**

```lm2
document\binary\qcbor\QCBORDecode_GetByteStringInMapN(input_pCtx input_nLabel input_pBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2541)

Source: [qcbor_spiffy_decode.h:478](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L478)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetByteStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L478)


<a id="method-capi_e2b4c2e5e0bbe7f0"></a>
## `QCBORDecode_GetByteStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `pBytes` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetByteStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , UsefulBufC * pBytes )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetByteStringInMapSZ`](../document.lm2#L9111):**

```lm2
document\binary\qcbor\QCBORDecode_GetByteStringInMapSZ(input_pCtx input_szLabel input_pBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2555)

Source: [qcbor_spiffy_decode.h:483](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L483)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetByteStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L483)


<a id="method-capi_112f698b009792ed"></a>
## `QCBORDecode_GetDateString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pDateString` | `@UsefulBufC` | [out] The decoded date.  This decodes the standard CBOR date/time string tag, integer tag number of 0, or encoded CBOR that is not a tag, but borrows the date string content format.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_DATE_STRING`, QCBOREncode_AddDateString() and |

```c
static void QCBORDecode_GetDateString ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

Decode the next item as a date string.

QCBOR_TYPE_DATE_STRING.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDateString`](../document.lm2#L10751):**

```lm2
document\binary\qcbor\QCBORDecode_GetDateString(input_pCtx input_uTagRequirement input_pDateString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2673)

Source: [qcbor_spiffy_decode.h:1230](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1230) · [qcbor_spiffy_decode.h:1249](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDateString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1249)


<a id="method-capi_7bb249e46163df25"></a>
## `QCBORDecode_GetDateStringInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pDateString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetDateStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDateStringInMapN`](../document.lm2#L9957):**

```lm2
document\binary\qcbor\QCBORDecode_GetDateStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2688)

Source: [qcbor_spiffy_decode.h:1254](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1254)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDateStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1254)


<a id="method-capi_c867b9752a83652e"></a>
## `QCBORDecode_GetDateStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pDateString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetDateStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDateStringInMapSZ`](../document.lm2#L9413):**

```lm2
document\binary\qcbor\QCBORDecode_GetDateStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2704)

Source: [qcbor_spiffy_decode.h:1260](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDateStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1260)


<a id="method-capi_1844462dfbdf800a"></a>
## `QCBORDecode_GetDaysString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pDateString` | `@UsefulBufC` | [out] The decoded date.  This decodes the CBOR date-only string tag, integer tag number of 1004, or encoded CBOR that is not a tag, but borrows the date-only string content format. An example of the format is "1985-04-12".  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_DAYS_STRING`, QCBOREncode_AddDaysString() and |

```c
static void QCBORDecode_GetDaysString ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

Decode the next item as a date-only string.

QCBOR_TYPE_DAYS_STRING.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDaysString`](../document.lm2#L10762):**

```lm2
document\binary\qcbor\QCBORDecode_GetDaysString(input_pCtx input_uTagRequirement input_pDateString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2720)

Source: [qcbor_spiffy_decode.h:1266](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1266) · [qcbor_spiffy_decode.h:1285](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDaysString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1285)


<a id="method-capi_a465f4c36b50bb92"></a>
## `QCBORDecode_GetDaysStringInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pDateString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetDaysStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDaysStringInMapN`](../document.lm2#L9965):**

```lm2
document\binary\qcbor\QCBORDecode_GetDaysStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2735)

Source: [qcbor_spiffy_decode.h:1290](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1290)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDaysStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1290)


<a id="method-capi_6b38df4a184f64e1"></a>
## `QCBORDecode_GetDaysStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pDateString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetDaysStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDaysStringInMapSZ`](../document.lm2#L9421):**

```lm2
document\binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2751)

Source: [qcbor_spiffy_decode.h:1296](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1296)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDaysStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1296)


<a id="method-capi_1cd7f8e99f6b4afb"></a>
## `QCBORDecode_GetDecimalFraction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnMantissa` | `@int64_t` | [out] The mantissa. |
| `pnExponent` | `@int64_t` | [out] The base 10 exponent.  This decodes a standard CBOR decimal fraction, integer tag number of 4, or encoded CBOR that is not a tag, but borrows the content format.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  The  value of this is computed by:  mantissa * ( 10 ** exponent )  In the encoded CBOR, the mantissa may be of CBOR type 0 (positive integer), type 1 (negative integer), type 2 tag 2 (positive big number) or type 2 tag 3 (negative big number). This implementation will attempt to convert the mantissa for all of these to an @c int64_t. If the value won't fit, `QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW` or `QCBOR_ERR_BAD_EXP_AND_MANTISSA` will be set.  This implementation limits the exponent to between `INT64_MIN` and |

```c
void QCBORDecode_GetDecimalFraction ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

Decode the next item as a decimal fraction.

INT64_MAX while CBOR allows the range of @c -UINT64_MAX to
UINT64_MAX.

Various format and type issues will result in
QCBOR_ERR_BAD_EXP_AND_MANTISSA being set.

See `Tag`-Usage for discussion on tag requirements.

See also QCBORDecode_GetInt64ConvertAll(),
QCBORDecode_GetUInt64ConvertAll() and
QCBORDecode_GetDoubleConvertAll() which can convert big numbers.

See also `CBOR_TAG_DECIMAL_FRACTION`,
QCBOREncode_AddTDecimalFraction(), `QCBOR_TYPE_DECIMAL_FRACTION`
and QCBORDecode_GetDecimalFractionBig().

If QCBOR_DISABLE_TAGS is set, the only input this will decode is an
array of two integers. It will set an error if the the array is
preceded by by a tag number or if the mantissa is a big number.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFraction`](../document.lm2#L10926):**

```lm2
document\binary\qcbor\QCBORDecode_GetDecimalFraction(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7006)

Source: [qcbor_spiffy_decode.h:1474](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1474) · [qcbor_spiffy_decode.h:1521](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1521)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFraction](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1521)


<a id="method-capi_674286e72af02209"></a>
## `QCBORDecode_GetDecimalFractionBig`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `MantissaBuffer` | `UsefulBuf` | [in] The buffer in which to put the mantissa. |
| `pMantissa` | `@UsefulBufC` | [out] The big num mantissa. |
| `pbMantissaIsNegative` | `@native_bool` | [out] Is `true` if `pMantissa` is negative. |
| `pnExponent` | `@int64_t` | [out] The base 10 exponent.  This is the same as QCBORDecode_GetDecimalFraction() except the mantissa is returned as a big number.  In the encoded CBOR, the mantissa may be a type 0 (positive integer), type 1 (negative integer), type 2 tag 2 (positive big number) or type 2 tag 3 (negative big number). This implementation will convert all these to a big number. The limit to this conversion is the size of `MantissaBuffer.`  The mantissa returned does NOT have the offset of one applied when it is negative. To get the true value one must be added to `*pMantissa` (which requires some big number arithmetic and may increase the length of it by one).  For QCBOR before v1.5, this function had a bug where by the negative mantissa sometimes had the offset of one applied, making this function somewhat usless for negative mantissas. Specifically if the to-be-decoded CBOR was a type 1 integer the offset was applied and when it was a tag 3, the offset was not applied. It is possible that a tag 3 could contain a value in the range of a type 1 integer. `QCBORExpAndMantissa` is correct and can be used instead of this.  See also QCBORDecode_GetInt64ConvertAll(), QCBORDecode_GetUInt64ConvertAll() and QCBORDecode_GetDoubleConvertAll() which can convert decimal fractions.  See also `CBOR_TAG_DECIMAL_FRACTION`, QCBOREncode_AddTDecimalFraction(), `QCBOR_TYPE_DECIMAL_FRACTION` and QCBORDecode_GetDecimalFraction(). |

```c
void QCBORDecode_GetDecimalFractionBig ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

Decode the next item as a decimal fraction with a big number mantissa.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFractionBig`](../document.lm2#L10644):**

```lm2
document\binary\qcbor\QCBORDecode_GetDecimalFractionBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7092)

Source: [qcbor_spiffy_decode.h:1541](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1541) · [qcbor_spiffy_decode.h:1586](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1586)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionBig](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1586)


<a id="method-capi_ba9538e5e36ec1a0"></a>
## `QCBORDecode_GetDecimalFractionBigInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MantissaBuffer` | `UsefulBuf` | Buffer view pairing a data address with its length. † |
| `pbMantissaIsNegative` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |
| `pnExponent` | `@int64_t` | Receives the base-10 exponent of the decoded decimal fraction. † |

```c
void QCBORDecode_GetDecimalFractionBigInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pbMantissaIsNegative , bool * pbIsNegative , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFractionBigInMapN`](../document.lm2#L9890):**

```lm2
document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pbMantissaIsNegative input_pbIsNegative input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7124)

Source: [qcbor_spiffy_decode.h:1594](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1594)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionBigInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1594)


<a id="method-capi_99f1713232cc2a93"></a>
## `QCBORDecode_GetDecimalFractionBigInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MantissaBuffer` | `UsefulBuf` | Buffer view pairing a data address with its length. † |
| `pMantissa` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbMantissaIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |
| `pnExponent` | `@int64_t` | Receives the base-10 exponent of the decoded decimal fraction. † |

```c
void QCBORDecode_GetDecimalFractionBigInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFractionBigInMapSZ`](../document.lm2#L9346):**

```lm2
document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7158)

Source: [qcbor_spiffy_decode.h:1603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1603)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionBigInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1603)


<a id="method-capi_b5bb981e04cc1f85"></a>
## `QCBORDecode_GetDecimalFractionInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnMantissa` | `@int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `pnExponent` | `@int64_t` | Receives the base-10 exponent of the decoded decimal fraction. † |

```c
void QCBORDecode_GetDecimalFractionInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFractionInMapN`](../document.lm2#L10097):**

```lm2
document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7034)

Source: [qcbor_spiffy_decode.h:1527](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1527)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1527)


<a id="method-capi_48aee0961251bbd0"></a>
## `QCBORDecode_GetDecimalFractionInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnMantissa` | `@int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `pnExponent` | `@int64_t` | Receives the base-10 exponent of the decoded decimal fraction. † |

```c
void QCBORDecode_GetDecimalFractionInMapSZ ( QCBORDecodeContext * pMe , const char * szLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFractionInMapSZ`](../document.lm2#L9560):**

```lm2
document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(input_pMe input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:7063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7063)

Source: [qcbor_spiffy_decode.h:1534](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1534)


<a id="method-capi_e27c798bae766011"></a>
## `QCBORDecode_GetDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pValue` | `@double` | [out] The returned floating-point value.  The CBOR data item to decode must be a half-precision, single-precision or double-precision floating-point value. If not |

```c
static void QCBORDecode_GetDouble ( QCBORDecodeContext * pCtx , double * pValue )
```

Decode next item into a double floating-point value.

QCBOR_ERR_UNEXPECTED_TYPE is set.

If floating-point HW use is disabled this will set
QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
encountered. If half-precision support is disabled, this will set
QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number
is encountered.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

See also QCBORDecode_GetDoubleConvert() and
QCBORDecode_GetDoubleConvertAll().

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDouble`](../document.lm2#L10381):**

```lm2
document\binary\qcbor\QCBORDecode_GetDouble(input_pCtx input_pValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2494)

Source: [qcbor_spiffy_decode.h:521](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L521) · [qcbor_spiffy_decode.h:543](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L543)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L543)


<a id="method-capi_2722a07809cd7d6a"></a>
## `QCBORDecode_GetDoubleConvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `pdValue` | `@double` | [out] The returned floating-point value.  This will decode CBOR integer and floating-point numbers, returning them as a double floating-point number. This function supports |

```c
static void QCBORDecode_GetDoubleConvert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , double * pdValue )
```

Decode next item into a double floating-point with basic conversion.

QCBOR_CONVERT_TYPE_XINT64 and `QCBOR_CONVERT_TYPE_FLOAT`
conversions. If the encoded CBOR is not one of the requested types
or a type not supported by this function, `QCBOR_ERR_UNEXPECTED_TYPE`
is set.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

If floating-point HW use is disabled this will set
QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
encountered. If half-precision support is disabled, this will set
QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number is
encountered.

Positive and negative integers can always be converted to
floating-point, so this will never error on CBOR major type 0 or 1.

Note that a large 64-bit integer can have more precision (64 bits)
than even a double floating-point (52 bits) value, so there is loss
of precision in some conversions.

See also QCBORDecode_GetDouble() and QCBORDecode_GetDoubleConvertAll().

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvert`](../document.lm2#L10473):**

```lm2
document\binary\qcbor\QCBORDecode_GetDoubleConvert(input_pCtx input_uConvertTypes input_pdValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2457)

Source: [qcbor_spiffy_decode.h:557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L557) · [qcbor_spiffy_decode.h:589](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L589)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L589)


<a id="method-capi_fbc597a058dd8249"></a>
## `QCBORDecode_GetDoubleConvertAll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `pdValue` | `@double` | [out] The returned floating-point value.  This is the same as QCBORDecode_GetDoubleConvert() but supports many more conversions at the cost of linking in more object code. The conversion types supported are `QCBOR_CONVERT_TYPE_XINT64`, |

```c
void QCBORDecode_GetDoubleConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , double * pdValue )
```

Decode next item as a double floating-point value with conversion.

QCBOR_CONVERT_TYPE_FLOAT, `QCBOR_CONVERT_TYPE_BIG_NUM`,
QCBOR_CONVERT_TYPE_DECIMAL_FRACTION and
QCBOR_CONVERT_TYPE_BIGFLOAT.

Big numbers, decimal fractions and big floats that are too small or
too large to be reprented as a double floating-point number will be
returned as plus or minus zero or infinity rather than setting an
under or overflow error.

There is often loss of precision in the conversion.

See also QCBORDecode_GetDoubleConvert() and QCBORDecode_GetDoubleConvert().

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvertAll`](../document.lm2#L10483):**

```lm2
document\binary\qcbor\QCBORDecode_GetDoubleConvertAll(input_pCtx input_uConvertTypes input_pdValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6606)

Source: [qcbor_spiffy_decode.h:606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L606) · [qcbor_spiffy_decode.h:630](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L630)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertAll](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L630)


<a id="method-capi_4a600a216af48471"></a>
## `QCBORDecode_GetDoubleConvertAllInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
void QCBORDecode_GetDoubleConvertAllInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvertAllInMapN`](../document.lm2#L9740):**

```lm2
document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6635)

Source: [qcbor_spiffy_decode.h:635](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L635)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertAllInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L635)


<a id="method-capi_811c49839eea803e"></a>
## `QCBORDecode_GetDoubleConvertAllInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
void QCBORDecode_GetDoubleConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvertAllInMapSZ`](../document.lm2#L9205):**

```lm2
document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6668)

Source: [qcbor_spiffy_decode.h:641](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L641)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertAllInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L641)


<a id="method-capi_0552689181f9a7f1"></a>
## `QCBORDecode_GetDoubleConvertInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
static void QCBORDecode_GetDoubleConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvertInMapN`](../document.lm2#L9748):**

```lm2
document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2466)

Source: [qcbor_spiffy_decode.h:594](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L594)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L594)


<a id="method-capi_db27994ce0e48d67"></a>
## `QCBORDecode_GetDoubleConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
static void QCBORDecode_GetDoubleConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvertInMapSZ`](../document.lm2#L9213):**

```lm2
document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2480)

Source: [qcbor_spiffy_decode.h:600](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L600)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L600)


<a id="method-capi_c2df94aaed52fd87"></a>
## `QCBORDecode_GetDoubleInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
static void QCBORDecode_GetDoubleInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleInMapN`](../document.lm2#L9672):**

```lm2
document\binary\qcbor\QCBORDecode_GetDoubleInMapN(input_pCtx input_nLabel input_pdValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2500)

Source: [qcbor_spiffy_decode.h:547](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L547)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L547)


<a id="method-capi_3b67c2aa9cc2be09"></a>
## `QCBORDecode_GetDoubleInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
static void QCBORDecode_GetDoubleInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleInMapSZ`](../document.lm2#L9136):**

```lm2
document\binary\qcbor\QCBORDecode_GetDoubleInMapSZ(input_pCtx input_szLabel input_pdValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2511)

Source: [qcbor_spiffy_decode.h:552](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L552)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L552)


<a id="method-capi_40416f53ff21db76"></a>
## `QCBORDecode_GetEpochDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnTime` | `@int64_t` | [out] The decoded epoch date.  This decodes the standard CBOR epoch date/time tag, integer tag number of 1. This will also decode any integer or floating-point number as an epoch date (a tag 1 epoch date is just an integer or floating-point number).  This will set `QCBOR_ERR_DATE_OVERFLOW` if the input integer will not fit in an `int64_t.` Note that an `int64_t` can represent a range of over 500 billion years with one second resolution.  Floating-point dates are always returned as an `int64_t.` The fractional part is discarded.  If the input is a floating-point date and the QCBOR library is compiled with some or all floating-point features disabled, the following errors will be set.  If the input is half-precision and half-precision is disabled `QCBOR_ERR_HALF_PRECISION_DISABLED` is set. This function needs hardware floating-point to convert the floating-point value to an integer so if HW floating point is disabled `QCBOR_ERR_HW_FLOAT_DISABLED` is set. If all floating-point is disabled then `QCBOR_ERR_ALL_FLOAT_DISABLED` is set.  A previous version of this function would return |

```c
void QCBORDecode_GetEpochDate ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnTime )
```

Decode the next item as an epoch date.

QCBOR_ERR_FLOAT_DATE_DISABLED in some, but not all, cases when
floating-point decoding was disabled.

Floating-point dates that are plus infinity, minus infinity or NaN
(not-a-number) will result in the `QCBOR_ERR_DATE_OVERFLOW`
error.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

See `Tag`-Usage for discussion on tag requirements.

See also `CBOR_TAG_DATE_EPOCH`, QCBOREncode_AddTDateEpoch() and
QCBOR_TYPE_DATE_EPOCH.

Public function, see header qcbor/qcbor_spiffy_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDate`](../document.lm2#L10887):**

```lm2
document\binary\qcbor\QCBORDecode_GetEpochDate(input_pCtx input_uTagRequirement input_pnTime)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4747)

Source: [qcbor_decode.c:4743](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4743) · [qcbor_spiffy_decode.h:1302](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1302) · [qcbor_spiffy_decode.h:1346](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1346)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDate](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1346)


<a id="method-capi_02a1ddd2f526091c"></a>
## `QCBORDecode_GetEpochDateInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnTime` | `@int64_t` | Receives the epoch date value as a count of seconds since 1970-01-01 UTC. † |

```c
void QCBORDecode_GetEpochDateInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t * pnTime )
```

Public function, see header qcbor/qcbor_spiffy_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDateInMapN`](../document.lm2#L10071):**

```lm2
document\binary\qcbor\QCBORDecode_GetEpochDateInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnTime)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4761)

Source: [qcbor_decode.c:4757](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4757) · [qcbor_spiffy_decode.h:1351](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1351) · [qcbor_decode.c:4757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L4757)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDateInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1351)


<a id="method-capi_0fa4bd328b692ff6"></a>
## `QCBORDecode_GetEpochDateInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnTime` | `@int64_t` | Receives the epoch date value as a count of seconds since 1970-01-01 UTC. † |

```c
void QCBORDecode_GetEpochDateInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnTime )
```

Public function, see header qcbor/qcbor_spiffy_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDateInMapSZ`](../document.lm2#L9527):**

```lm2
document\binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnTime)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4776)

Source: [qcbor_decode.c:4772](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4772) · [qcbor_spiffy_decode.h:1357](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1357) · [qcbor_decode.c:4772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L4772)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDateInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1357)


<a id="method-capi_5fc43eeaea282276"></a>
## `QCBORDecode_GetEpochDays`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnDays` | `@int64_t` | [out] The decoded epoch date.  This decodes the CBOR epoch date tag, integer tag number of 100, or encoded CBOR that is not a tag, but borrows the content format. The date is the number of days (not number of seconds) before or after Jan 1, 1970.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_DAYS_EPOCH`, QCBOREncode_AddTDaysEpoch() and |

```c
void QCBORDecode_GetEpochDays ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnDays )
```

Decode the next item as an days-count epoch date.

QCBOR_TYPE_DAYS_EPOCH.

Public function, see header qcbor/qcbor_decode.h

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDays`](../document.lm2#L10864):**

```lm2
document\binary\qcbor\QCBORDecode_GetEpochDays(input_pCtx input_uTagRequirement input_pnDays)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4843)

Source: [qcbor_decode.c:4839](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4839) · [qcbor_spiffy_decode.h:1363](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1363) · [qcbor_spiffy_decode.h:1383](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1383)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDays](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1383)


<a id="method-capi_db441bd5632fbb0b"></a>
## `QCBORDecode_GetEpochDaysInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnDays` | `@int64_t` | Receives the epoch date as a count of days relative to 1970-01-01. † |

```c
void QCBORDecode_GetEpochDaysInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t * pnDays )
```

Public function, see header qcbor/qcbor_decode.h

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDaysInMapN`](../document.lm2#L10056):**

```lm2
document\binary\qcbor\QCBORDecode_GetEpochDaysInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnDays)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4857)

Source: [qcbor_decode.c:4853](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4853) · [qcbor_spiffy_decode.h:1388](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1388) · [qcbor_decode.c:4853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L4853)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDaysInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1388)


<a id="method-capi_f5f5771a986bcb2d"></a>
## `QCBORDecode_GetEpochDaysInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnDays` | `@int64_t` | Receives the epoch date as a count of days relative to 1970-01-01. † |

```c
void QCBORDecode_GetEpochDaysInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnDays )
```

Public function, see header qcbor/qcbor_decode.h

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDaysInMapSZ`](../document.lm2#L9512):**

```lm2
document\binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnDays)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4872)

Source: [qcbor_decode.c:4868](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4868) · [qcbor_spiffy_decode.h:1394](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1394) · [qcbor_decode.c:4868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L4868)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDaysInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1394)


<a id="method-capi_d98dfc818f786412"></a>
## `QCBORDecode_GetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |

**LMX result type:** `QCBORError`.

```c
static QCBORError QCBORDecode_GetError ( QCBORDecodeContext * pCtx )
```

Get the decoding error.

**Result:** The decoding error.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

The returns the tracked internal error code. All decoding functions
set the internal error except QCBORDecode_GetNext() and
QCBORDecode_PeekNext().

For many protocols it is only necessary to check the return code
from QCBORDecode_Finish() at the end of all the decoding.  It is
unnecessary to call this.

For some protocols, the decoding sequence depends on the types,
values or labels of data items. If so, this must be called before
using decoded values to know the decode was a success and the
type, value and label is valid.

Some errors, like integer conversion overflow, date string format
may not affect the flow of a protocol. The protocol decoder may
wish to proceed even if they occur. In that case
QCBORDecode_GetAndResetError() may be called after these data items
are fetched.

**Call shape [`QCBORDecode_GetError`](../document.lm2#L13765):**

```lm2
document\binary\qcbor\QCBORDecode_GetError(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1656)

Source: [qcbor_decode.h:1273](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1273) · [qcbor_decode.h:1301](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1301)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_9d8eceb67b66215c"></a>
## `QCBORDecode_GetInt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pnValue` | `@int64_t` | [out] The returned 64-bit signed integer.  The CBOR data item to decode must be a positive or negative integer (CBOR major type 0 or 1). If not `QCBOR_ERR_UNEXPECTED_TYPE` is set.  If the CBOR integer is either too large or too small to fit in an int64_t, the error `QCBOR_ERR_INT_OVERFLOW` or |

```c
static void QCBORDecode_GetInt64 ( QCBORDecodeContext * pCtx , int64_t * pnValue )
```

Decode next item into a signed 64-bit integer.

QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW is set.  Note that type 0
unsigned integers can be larger than will fit in an int64_t and
type 1 negative integers can be smaller than will fit in an
int64_t.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

See also QCBORDecode_GetUInt64(), QCBORDecode_GetInt64Convert(),
QCBORDecode_GetInt64ConvertAll() and QCBORDecode_GetDoubleConvert()

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64`](../document.lm2#L10395):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64(input_pCtx input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2424)

Source: [qcbor_spiffy_decode.h:209](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L209) · [qcbor_spiffy_decode.h:231](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L231)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L231)


<a id="method-capi_970e70b4591166b4"></a>
## `QCBORDecode_GetInt64Convert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `pnValue` | `@int64_t` | [out] The returned 64-bit signed integer. |

```c
static void QCBORDecode_GetInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , int64_t * pnValue )
```

Decode next item into a signed 64-bit integer with basic conversions.

uConvertTypes controls what conversions this will perform and
thus what CBOR types will be decoded.  `uConvertType` is a bit map
listing the conversions to be allowed. This function supports
QCBOR_CONVERT_TYPE_XINT64 and `QCBOR_CONVERT_TYPE_FLOAT`
conversions.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

If the CBOR data type can never be convered by this function or the
conversion was not selected in `uConversionTypes`
QCBOR_ERR_UNEXPECTED_TYPE is set.

When converting floating-point values, the integer is rounded to
the nearest integer using llround(). By default, floating-point
suport is enabled for QCBOR.

If floating-point HW use is disabled this will set
QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
encountered. If half-precision support is disabled, this will set
QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number
is encountered.

If floating-point usage is disabled this will set
QCBOR_ERR_ALL_FLOAT_DISABLED if a floating point value is
encountered.

See also QCBORDecode_GetInt64ConvertAll() which will perform the
same conversions as this and a lot more at the cost of adding more
object code to your executable.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64Convert`](../document.lm2#L10513):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2387)

Source: [qcbor_spiffy_decode.h:245](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L245) · [qcbor_spiffy_decode.h:283](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L283)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64Convert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L283)


<a id="method-capi_ff1b8edb11b428be"></a>
## `QCBORDecode_GetInt64ConvertAll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `pnValue` | `@int64_t` | [out] The returned 64-bit signed integer.  This is the same as QCBORDecode_GetInt64Convert() but additionally supports conversion from positive and negative bignums, decimal fractions and big floats, including decimal fractions and big floats that use bignums. The conversion types supported are |

```c
void QCBORDecode_GetInt64ConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , int64_t * pnValue )
```

Decode next item into a signed 64-bit integer with conversions.

QCBOR_CONVERT_TYPE_XINT64, `QCBOR_CONVERT_TYPE_FLOAT`,
QCBOR_CONVERT_TYPE_BIG_NUM,
QCBOR_CONVERT_TYPE_DECIMAL_FRACTION and
QCBOR_CONVERT_TYPE_BIGFLOAT.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

Note that most these types can support numbers much larger that can
be represented by in a 64-bit integer, so
QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW may often be encountered.

When converting bignums and decimal fractions,
QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW will be set if the result
is below 1, unless the mantissa is zero, in which case the
coversion is successful and the value of 0 is returned.

See also QCBORDecode_GetInt64ConvertAll() which does some of these
conversions, but links in much less object code. See also
QCBORDecode_GetUInt64ConvertAll().

This relies on CBOR tags to identify big numbers, decimal fractions
and big floats. It will not attempt to decode non-tag CBOR that might
be one of these.  (If QCBOR_DISABLE_TAGS is set, this is effectively
the same as QCBORDecode_GetInt64Convert() because all the additional
number types this decodes are tags).

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64ConvertAll`](../document.lm2#L10524):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64ConvertAll(input_pCtx input_uConvertTypes input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:5800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5800)

Source: [qcbor_spiffy_decode.h:300](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L300) · [qcbor_spiffy_decode.h:338](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L338)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertAll](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L338)


<a id="method-capi_1adb48ac336f51ca"></a>
## `QCBORDecode_GetInt64ConvertAllInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
void QCBORDecode_GetInt64ConvertAllInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64ConvertAllInMapN`](../document.lm2#L9781):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:5828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5828)

Source: [qcbor_spiffy_decode.h:343](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L343)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertAllInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L343)


<a id="method-capi_ec5424325926d34e"></a>
## `QCBORDecode_GetInt64ConvertAllInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
void QCBORDecode_GetInt64ConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64ConvertAllInMapSZ`](../document.lm2#L9246):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:5861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5861)

Source: [qcbor_spiffy_decode.h:349](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L349)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertAllInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L349)


<a id="method-capi_3d48bfc090753083"></a>
## `QCBORDecode_GetInt64ConvertInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetInt64ConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64ConvertInMapN`](../document.lm2#L9789):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2396)

Source: [qcbor_spiffy_decode.h:288](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L288)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L288)


<a id="method-capi_fadd33cdeb17846d"></a>
## `QCBORDecode_GetInt64ConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64ConvertInMapSZ`](../document.lm2#L9254):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2410)

Source: [qcbor_spiffy_decode.h:294](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L294)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L294)


<a id="method-capi_ee64f8dd8efc3884"></a>
## `QCBORDecode_GetInt64InMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetInt64InMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64InMapN`](../document.lm2#L9685):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64InMapN(input_pCtx input_nLabel input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2430)

Source: [qcbor_spiffy_decode.h:235](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L235)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64InMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L235)


<a id="method-capi_cd03128b56f6de1f"></a>
## `QCBORDecode_GetInt64InMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetInt64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64InMapSZ`](../document.lm2#L9149):**

```lm2
document\binary\qcbor\QCBORDecode_GetInt64InMapSZ(input_pCtx input_szLabel input_pnValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2441)

Source: [qcbor_spiffy_decode.h:240](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L240)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64InMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L240)


<a id="method-capi_01056ac818259299"></a>
## `QCBORDecode_GetItemInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `nLabel` | `int64_t` | [in] The integer label. |
| `uQcborType` | `uint8_t` | [in] The QCBOR type. One of `QCBOR_TYPE_XXX.` |
| `pItem` | `@QCBORItem` | [out] The returned item.  A map must have been entered to use this. If not |

```c
void QCBORDecode_GetItemInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uQcborType , QCBORItem * pItem )
```

Get an item in map by label and type.

QCBOR_ERR_MAP_NOT_ENTERED is set.

The map is searched for an item of the requested label and type.
QCBOR_TYPE_ANY can be given to search for the label without
matching the type.

This will always search the entire map. This will always perform
duplicate label detection, setting `QCBOR_ERR_DUPLICATE_LABEL`
if there is more than one occurance of the label being searched
for.

Duplicate label detection is performed for the item being sought
and only for the item being sought.

This performs a full decode of every item in the map being
searched which involves a full traversal of every item. For maps
with little nesting, this is of little consequence, but may be of
consequence for large deeply nested CBOR structures on slow CPUs.

The position of the traversal cursor is not changed.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

See also QCBORDecode_GetItemsInMap() for error discussion.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetItemInMapN`](../document.lm2#L9906):**

```lm2
document\binary\qcbor\QCBORDecode_GetItemInMapN(input_pCtx input_nLabel input_uQcborType input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3535)

Source: [qcbor_decode.c:3531](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3531) · [qcbor_spiffy_decode.h:966](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L966) · [qcbor_spiffy_decode.h:1001](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1001)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetItemInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1001)


<a id="method-capi_b66ba4262de31122"></a>
## `QCBORDecode_GetItemInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uQcborType` | `uint8_t` | Expected QCBOR item/container type used to validate the selected decoded item. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_GetItemInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uQcborType , QCBORItem * pItem )
```

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetItemInMapSZ`](../document.lm2#L9362):**

```lm2
document\binary\qcbor\QCBORDecode_GetItemInMapSZ(input_pCtx input_szLabel input_uQcborType input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3574)

Source: [qcbor_decode.c:3570](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3570) · [qcbor_spiffy_decode.h:1007](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1007) · [qcbor_decode.c:3570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L3570)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetItemInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1007)


<a id="method-capi_a9f0d8abb54d91b2"></a>
## `QCBORDecode_GetItemsInMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItemList` | `@QCBORItem` | [in,out] On input, the items to search for. On output, the returned items. |

```c
void QCBORDecode_GetItemsInMap ( QCBORDecodeContext * pCtx , QCBORItem * pItemList )
```

Get multiple labeled items from a CBOR map efficiently.

pItemList is an array of up to `QCBOR_DECODE_MAX_GET_ITEMS` items,
terminated by an item with `uLabelType` == `QCBOR_TYPE_NONE`.

On input, each item in `pItemList` specifies:
- A label to search for (`uLabelType` and `label` fields).
- An expected CBOR type (`uDataType`).
- To match any type regardless of its CBOR type, set `uDataType` to
QCBOR_TYPE_ANY.

On output, each item in `pItemList` may contain a found item:
- `uDataType` is the data type for found items or `QCBOR_TYPE_NONE`
if the label was not matched.
- `value` is the value of the found item.

This is CPU-efficient because the map is traversed only once,
rather than scanning for each label individually.

This function returns maps and arrays contained within the map, but
does not provide a way to descend into or decode them. To process
nested maps and arrays, use functions like
QCBORDecode_EnterMapFromMapN(), QCBORDecode_EnterArrayFromMapN(),
and similar.

The cursor position in the decoder is preserved; it is not advanced
by this function.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

This function may set the following errors:

- `QCBOR_ERR_MAP_NOT_ENTERED` --- called before entering a map
with QCBORDecode_EnterMap() or similar.

- `QCBOR_ERR_DUPLICATE_LABEL` --- One of the labels being
searched for is duplicated in the input CBOR.

- `QCBOR_ERR_HIT_END` --- and other well-formedness errors as
per QCBORDecode_IsNotWellFormedError().

- `QCBOR_ERR_UNEXPECTED_TYPE` --- The type of a found item does
not match the expected `uDataType.`

- `QCBOR_ERR_ARRAY_NESTING_TOO_DEEP` --- and other QCBOR implementation
Limitations errors.

Because the entire map is traversed, these errors can occur on
unrelated items—not just those being searched for.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

sa: QCBORDecode_GetItemInMapN(), QCBORDecode_GetItemInMapSZ() and
QCBORDecode_GetItemsInMapWithCallback().

**Call shape [`QCBORDecode_GetItemsInMap`](../document.lm2#L10163):**

```lm2
document\binary\qcbor\QCBORDecode_GetItemsInMap(input_pCtx input_pItemList)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3986)

Source: [qcbor_decode.c:3982](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3982) · [qcbor_spiffy_decode.h:1013](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1013) · [qcbor_spiffy_decode.h:1072](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1072)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetItemsInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1072)


<a id="method-capi_3b10f3f342b58df9"></a>
## `QCBORDecode_GetItemsInMapWithCallback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItemList` | `@QCBORItem` | [in,out] On input, the items to search for. On output, the returne *d items. |
| `pCallbackCtx` | `@` | [in,out] Pointer to a context structure for |
| `pfCB` | `QCBORItemCallback` | [in] Pointer to function of type |

```c
void QCBORDecode_GetItemsInMapWithCallback ( QCBORDecodeContext * pCtx , QCBORItem * pItemList , void * pCallbackCtx , QCBORItemCallback pfCB )
```

Get a group of labeled items all at once from a map with a callback.

QCBORItemCallback
QCBORItemCallback that is called on
unmatched items.

This searchs a map like QCBORDecode_GetItemsInMap(), but calls a
callback on items not matched rather than ignoring them. If @c
pItemList is empty, the call back will be called on every item in the
map.

Like QCBORDecode_GetItemsInMap(), this only matches and calls back on
the items at the top level of the map entered. Items in nested
maps and arrays are skipped over and not candidate for matching or the
callback.

See QCBORItemCallback() for error handling.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetItemsInMapWithCallback`](../document.lm2#L10287):**

```lm2
document\binary\qcbor\QCBORDecode_GetItemsInMapWithCallback(input_pCtx input_pItemList input_pCallbackCtx input_pfCB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3996)

Source: [qcbor_decode.c:3992](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3992) · [qcbor_spiffy_decode.h:1094](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1094) · [qcbor_spiffy_decode.h:1119](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1119)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetItemsInMapWithCallback](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1119)


<a id="method-capi_4b045a9ddc743e7a"></a>
## `QCBORDecode_GetMIMEMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pMessage` | `@UsefulBufC` | [out] The decoded regular expression. |
| `pbIsTag257` | `@native_bool` | [out] `true` if tag was 257. May be `NULL.`  This decodes the standard CBOR MIME and binary MIME tags, integer tag numbers of 36 or 257, or encoded CBOR that is not a tag, that is a MIME message encoded in a text or binary string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  The MIME message itself is not parsed.  This decodes both tag 36 and 257. If it is tag 257, pbIsTag257 is |

```c
static void QCBORDecode_GetMIMEMessage ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pMessage , bool * pbIsTag257 )
```

Decode the next item as a MIME message.

true. The difference between the two is that tag 36 is utf8 and
tag 257 is a byte string that can carry binary MIME. QCBOR
processes them exactly the same. Possibly the difference can be
ignored.  NULL can be passed to have no value returned.

See also `CBOR_TAG_MIME`, `CBOR_TAG_BINARY_MIME`,
QCBOREncode_AddTMIMEData(), `QCBOR_TYPE_MIME` and
QCBOR_TYPE_BINARY_MIME.

This does no translation of line endings. See QCBOREncode_AddText()
for a discussion of line endings in CBOR.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMIMEMessage`](../document.lm2#L10830):**

```lm2
document\binary\qcbor\QCBORDecode_GetMIMEMessage(input_pCtx input_uTagRequirement input_pMessage input_pbIsTag257)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2960)

Source: [qcbor_spiffy_decode.h:1861](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1861) · [qcbor_spiffy_decode.h:1893](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1893)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMIMEMessage](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1893)


<a id="method-capi_ea5e1eb3196af387"></a>
## `QCBORDecode_GetMIMEMessageInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pMessage` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsTag257` | `@native_bool` | Receives whether the MIME message uses CBOR tag 257 rather than the text MIME tag. † |

```c
static void QCBORDecode_GetMIMEMessageInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pMessage , bool * pbIsTag257 )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMIMEMessageInMapN`](../document.lm2#L10024):**

```lm2
document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(input_pCtx input_nLabel input_uTagRequirement input_pMessage input_pbIsTag257)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2984)

Source: [qcbor_spiffy_decode.h:1899](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1899)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMIMEMessageInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1899)


<a id="method-capi_89e0775921dbb7e4"></a>
## `QCBORDecode_GetMIMEMessageInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pMessage` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsTag257` | `@native_bool` | Receives whether the MIME message uses CBOR tag 257 rather than the text MIME tag. † |

```c
static void QCBORDecode_GetMIMEMessageInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pMessage , bool * pbIsTag257 )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMIMEMessageInMapSZ`](../document.lm2#L9480):**

```lm2
document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pMessage input_pbIsTag257)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:3002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3002)

Source: [qcbor_spiffy_decode.h:1907](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1907)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMIMEMessageInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1907)


<a id="method-capi_3033a66d80253bbf"></a>
## `QCBORDecode_GetMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItem` | `@QCBORItem` | [out] Place to return the item. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Place to return pointer and length of the map.  The next item to decode must be a map.  The encoded bytes of the map will be returned. They can be decoded by another decoder instance. |

```c
static void QCBORDecode_GetMap ( QCBORDecodeContext * pCtx , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

Get the bytes that make up a map.

pItem will have the label and tags for the array. It is filled
in the same as if QCBORDecode_GetNext() were called on the map item. In
particular, the map count will be filled in for definite-length
maps and set to `UINT16_MAX` for indefinite-length maps.

This works on both definite and indefinite length maps (unless
indefinite length map decoding has been disabled).

The pointer returned is to the data item that opens the map. The
length in bytes includes it and all the member data items. If the map
occurs in another map and thus has a label, the label is not included
in what is returned.

If the map is preceeded by tags, those encoded tags are included in
the encoded CBOR that is returned.

QCBORDecode_GetMap() consumes the entire array and leaves the
traversal cursor at the item after the map.
QCBORDecode_GetMapFromMapN() and QCBORDecode_GetMapFromMapSZ()
don't affect the traversal cursor.

This traverses the whole map and every subordinate array or map in
it. This is necessary to determine the length of the map. The
traversal cursor is left at the first item after the map.

This will fail if any item in the map is not well-formed.

This uses a few hundred bytes of stack, more than most methods.

See also QCBORDecode_EnterMap().

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMap`](../document.lm2#L10271):**

```lm2
document\binary\qcbor\QCBORDecode_GetMap(input_pCtx input_pItem input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2338)

Source: [qcbor_spiffy_decode.h:881](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L881) · [qcbor_spiffy_decode.h:925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L925)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L925)


<a id="method-capi_fd9c983236d57170"></a>
## `QCBORDecode_GetMapFromMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pEncodedCBOR` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetMapFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMapFromMapN`](../document.lm2#L9634):**

```lm2
document\binary\qcbor\QCBORDecode_GetMapFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2347)

Source: [qcbor_spiffy_decode.h:930](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L930)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMapFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L930)


<a id="method-capi_d5e71383d045ac66"></a>
## `QCBORDecode_GetMapFromMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pEncodedCBOR` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetMapFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMapFromMapSZ`](../document.lm2#L9098):**

```lm2
document\binary\qcbor\QCBORDecode_GetMapFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2363)

Source: [qcbor_spiffy_decode.h:936](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L936)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMapFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L936)


<a id="method-capi_b0a224d1ec3e7b28"></a>
## `QCBORDecode_GetNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_GetNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.

Public function, see header qcbor/qcbor_decode.h file

**Result:** See error table of decoding errors set by QCBORDecode_VGetNext().

This is the same as QCBORDecode_VGetNext() except it
doesn't set the internal decoding error and will attempt to decode
even if the decoder is in the error state.

**Call shape [`QCBORDecode_GetNext`](../document.lm2#L10113):**

```lm2
document\binary\qcbor\QCBORDecode_GetNext(input_pCtx input_pDecodedItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2705)

Source: [qcbor_decode.c:2701](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2701) · [qcbor_decode.h:982](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L982) · [qcbor_decode.h:996](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L996)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_cb8e2c52bfe288b2"></a>
## `QCBORDecode_GetNextWithTags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] Holds the CBOR item just decoded. |
| `pTagList` | `@QCBORTagListOut` | [in,out] On input array to put tags in; on output the tags on this item. See |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_GetNextWithTags ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem , QCBORTagListOut * pTagList )
```

Deprecated -- Gets the next item including full list of tags for item.

QCBORTagListOut.

Public function, see header qcbor/qcbor_decode.h file

**Result:** See return values for QCBORDecode_GetNext().

QCBOR_ERR_TOO_MANY_TAGS  The size of `pTagList` is too small.

This is retained for backwards compatibility. It is replaced by
QCBORDecode_GetNthTag() which also returns all the tags that have
been decoded.

This is not backwards compatibile in two ways. First, it is limited
to `QCBOR_MAX_TAGS_PER_ITEM` items whereas previously it was
unlimited. Second, it will not inlucde the tags that QCBOR decodes
internally.

This works the same as QCBORDecode_GetNext() except that it also
returns the list of tags for the data item in `pTagList.`

The 0th tag returned here is the one furthest from the data
item. This is opposite the order for QCBORDecode_GetNthTag().

CBOR has no upper bound or limit on the number of tags that can be
associated with a data item but in practice the number of tags on
an item will usually be small. This will return @ref
QCBOR_ERR_TOO_MANY_TAGS if the array in `pTagList` is too small to
hold all the tags for the item.

**Call shape [`QCBORDecode_GetNextWithTags`](../document.lm2#L10246):**

```lm2
document\binary\qcbor\QCBORDecode_GetNextWithTags(input_pCtx input_pDecodedItem input_pTagList)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2783)

Source: [qcbor_decode.c:2779](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2779) · [qcbor_decode.h:1587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1587) · [qcbor_decode.h:1622](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1622)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_d5ae757195ca7bc1"></a>
## `QCBORDecode_GetNthTag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pItem` | `@const_QCBORItem` | [in] The CBOR item to get the tag for. |
| `uIndex` | `uint32_t` | [in] The index of the tag to get. |

**LMX result type:** `uint64_t`.

```c
uint64_t QCBORDecode_GetNthTag ( QCBORDecodeContext * pCtx , const QCBORItem * pItem , uint32_t uIndex )
```

Returns the tag numbers for an item.

QCBOR_MAX_TAGS_PER_ITEM on nesting and returns @ref
QCBOR_ERR_TOO_MANY_TAGS if there are more. This is a limit of this
implementation, not of CBOR. (To be able to handle deeper
nesting, the constant can be increased and the library
recompiled. It will use more memory).

See also `CBORTags`, `Tag`-Usage and `Tags`-Overview.

To reduce memory used by a QCBORItem, tag numbers larger than
UINT16_MAX are mapped so the tag numbers in `uTags` should be
accessed with this function rather than directly.

This returns `CBOR_TAG_INVALID64` if any error occurred when
getting the item. This is also returned if there are no tags on the
item or no tag at `uIndex.`

Public function, see header qcbor/qcbor_decode.h file

**Result:** The nth tag number or CBOR_TAG_INVALID64.

When QCBOR decodes an item that is a tag, it will fully decode tags
it is able to. Tags that it is unable to process are put in a list
in the QCBORItem.

Tags nest. Here the tag with index 0 has the data item as its content. The
tag with index 1 has the tag at index 0 has its content and so forth.

Deep tag nesting is rare so this implementation imposes a limit of

**Call shape [`QCBORDecode_GetNthTag`](../document.lm2#L10333):**

```lm2
document\binary\qcbor\QCBORDecode_GetNthTag(input_pCtx input_pItem input_uIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2902)

Source: [qcbor_decode.c:2898](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2898) · [qcbor_decode.h:1129](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1129) · [qcbor_decode.h:1163](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1163)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_cc95a573f602c605"></a>
## `QCBORDecode_GetNthTagOfLast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@const_QCBORDecodeContext` | [in] The decoder context. |
| `uIndex` | `uint32_t` | [in] The index of the tag to get. |

**LMX result type:** `uint64_t`.

```c
uint64_t QCBORDecode_GetNthTagOfLast ( const QCBORDecodeContext * pCtx , uint32_t uIndex )
```

Returns the tag numbers for last-decoded item.

QCBORItem, so it is not necessary.

If a decoding error is set, then this returns CBOR_TAG_INVALID64.

Public function, see header qcbor/qcbor_decode.h file

**Result:** The nth tag number or CBOR_TAG_INVALID64.

This returns tags of the most recently decoded item.  See
QCBORDecode_GetNthTag(). This is particularly of use for spiffy
decode functions that don't return a `QCBORItem`.

This does not work for QCBORDecode_GetNext(),
QCBORDecode_PeekNext(), QCBORDecode_VPeekNext() or
QCBORDecode_VGetNextConsume() but these all return a

**Call shape [`QCBORDecode_GetNthTagOfLast`](../document.lm2#L13700):**

```lm2
document\binary\qcbor\QCBORDecode_GetNthTagOfLast(input_pCtx input_uIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2929)

Source: [qcbor_decode.c:2925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2925) · [qcbor_decode.h:1166](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1166) · [qcbor_decode.h:1186](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_db2cb44ee7e57ee0"></a>
## `QCBORDecode_GetNull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  The CBOR item to decode must be the CBOR simple value (CBOR type 7) |

```c
static void QCBORDecode_GetNull ( QCBORDecodeContext * pCtx )
```

Decode the next item as a null.

null. The reason to call this is to see if an error is returned
or not indicating whether the item is a CBOR null. If it is not
then the `QCBOR_ERR_UNEXPECTED_TYPE` error is set.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetNull`](../document.lm2#L13829):**

```lm2
document\binary\qcbor\QCBORDecode_GetNull(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2617)

Source: [qcbor_spiffy_decode.h:1154](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1154) · [qcbor_spiffy_decode.h:1165](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetNull](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1165)


<a id="method-capi_695e6a75d6ff24cd"></a>
## `QCBORDecode_GetNullInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBORDecode_GetNullInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetNullInMapN`](../document.lm2#L9578):**

```lm2
document\binary\qcbor\QCBORDecode_GetNullInMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2628)

Source: [qcbor_spiffy_decode.h:1168](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetNullInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1168)


<a id="method-capi_f5bd69e163543174"></a>
## `QCBORDecode_GetNullInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBORDecode_GetNullInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetNullInMapSZ`](../document.lm2#L9042):**

```lm2
document\binary\qcbor\QCBORDecode_GetNullInMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2636)

Source: [qcbor_spiffy_decode.h:1172](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1172)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetNullInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1172)


<a id="method-capi_9032818cd0eabe55"></a>
## `QCBORDecode_GetRegex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pRegex` | `@UsefulBufC` | [out] The decoded regular expression.  This decodes a standard CBOR regex tag, integer tag number of 35, or encoded CBOR that is not a tag, that is a PERL-compatible regular expression encoded in a text string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_REGEX`, QCBOREncode_AddTRegex() and |

```c
static void QCBORDecode_GetRegex ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pRegex )
```

Decode the next item as a regular expression.

QCBOR_TYPE_REGEX.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetRegex`](../document.lm2#L10778):**

```lm2
document\binary\qcbor\QCBORDecode_GetRegex(input_pCtx input_uTagRequirement input_pRegex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2912)

Source: [qcbor_spiffy_decode.h:1825](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1825) · [qcbor_spiffy_decode.h:1844](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1844)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetRegex](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1844)


<a id="method-capi_c7bc51f1783517d2"></a>
## `QCBORDecode_GetRegexInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pRegex` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetRegexInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pRegex )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetRegexInMapN`](../document.lm2#L9979):**

```lm2
document\binary\qcbor\QCBORDecode_GetRegexInMapN(input_pCtx input_nLabel input_uTagRequirement input_pRegex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2927)

Source: [qcbor_spiffy_decode.h:1849](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1849)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetRegexInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1849)


<a id="method-capi_a140aa3aab0ab591"></a>
## `QCBORDecode_GetRegexInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pRegex` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetRegexInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pRegex )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetRegexInMapSZ`](../document.lm2#L9435):**

```lm2
document\binary\qcbor\QCBORDecode_GetRegexInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pRegex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2943)

Source: [qcbor_spiffy_decode.h:1855](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1855)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetRegexInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1855)


<a id="method-capi_9fda14ebdc9eacf6"></a>
## `QCBORDecode_GetSimple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `puSimpleValue` | `@uint8_t` | [out] The simplle value returned.  The purpose of this is to get a CBOR simple value other than a Boolean, NULL or "undefined", but this works on all simple values. See QCBOREncode_AddSimple() for more details on simple values in general.  See QCBORDecode_GetBool(), QCBORDecode_GetNull(), QCBORDecode_GetUndefined() for the preferred way of getting those simple values. |

```c
void QCBORDecode_GetSimple ( QCBORDecodeContext * pCtx , uint8_t * puSimpleValue )
```

Decode the next item as a CBOR simple value.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetSimple`](../document.lm2#L10458):**

```lm2
document\binary\qcbor\QCBORDecode_GetSimple(input_pCtx input_puSimpleValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4657)

Source: [qcbor_decode.c:4653](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4653) · [qcbor_spiffy_decode.h:1199](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1199) · [qcbor_spiffy_decode.h:1215](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetSimple](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1215)


<a id="method-capi_04e2d4372bf0581d"></a>
## `QCBORDecode_GetSimpleInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `puSimpleValue` | `@uint8_t` | Receives the CBOR simple-value code. † |

```c
void QCBORDecode_GetSimpleInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t * puSimpleValue )
```

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetSimpleInMapN`](../document.lm2#L9725):**

```lm2
document\binary\qcbor\QCBORDecode_GetSimpleInMapN(input_pCtx input_nLabel input_puSimpleValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4668)

Source: [qcbor_decode.c:4664](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4664) · [qcbor_spiffy_decode.h:1218](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1218) · [qcbor_decode.c:4664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L4664)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetSimpleInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1218)


<a id="method-capi_7b6bcef90ca90c5c"></a>
## `QCBORDecode_GetSimpleInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `puSimpleValue` | `@uint8_t` | Receives the CBOR simple-value code. † |

```c
void QCBORDecode_GetSimpleInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t * puSimpleValue )
```

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_GetSimpleInMapSZ`](../document.lm2#L9190):**

```lm2
document\binary\qcbor\QCBORDecode_GetSimpleInMapSZ(input_pCtx input_szLabel input_puSimpleValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4681)

Source: [qcbor_decode.c:4677](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4677) · [qcbor_spiffy_decode.h:1223](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1223) · [qcbor_decode.c:4677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/src/qcbor_decode.c#L4677)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetSimpleInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1223)


<a id="method-capi_c752c68d97cb1a7c"></a>
## `QCBORDecode_GetTextString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pText` | `@UsefulBufC` | [out] The decoded byte string.  The CBOR item to decode must be a text string, CBOR type 3.  Please see `Decode`-Errors-Overview "Decode Errors Overview". It the CBOR item to decode is not a text string, the |

```c
static void QCBORDecode_GetTextString ( QCBORDecodeContext * pCtx , UsefulBufC * pText )
```

Decode the next item as a text string.

QCBOR_ERR_UNEXPECTED_TYPE error is set.

This does no translation of line endings. See QCBOREncode_AddText()
for a discussion of line endings in CBOR.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetTextString`](../document.lm2#L10314):**

```lm2
document\binary\qcbor\QCBORDecode_GetTextString(input_pCtx input_pText)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2571)

Source: [qcbor_spiffy_decode.h:488](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L488) · [qcbor_spiffy_decode.h:504](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L504)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetTextString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L504)


<a id="method-capi_b6d5d2cfd99dec7a"></a>
## `QCBORDecode_GetTextStringInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `pText` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetTextStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , UsefulBufC * pText )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetTextStringInMapN`](../document.lm2#L9659):**

```lm2
document\binary\qcbor\QCBORDecode_GetTextStringInMapN(input_pCtx input_nLabel input_pText)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2585)

Source: [qcbor_spiffy_decode.h:508](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L508)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetTextStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L508)


<a id="method-capi_2560018ff2cb1db7"></a>
## `QCBORDecode_GetTextStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `pText` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetTextStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , UsefulBufC * pText )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetTextStringInMapSZ`](../document.lm2#L9123):**

```lm2
document\binary\qcbor\QCBORDecode_GetTextStringInMapSZ(input_pCtx input_szLabel input_pText)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2602)

Source: [qcbor_spiffy_decode.h:513](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L513)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetTextStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L513)


<a id="method-capi_51538dae0c49d0db"></a>
## `QCBORDecode_GetUInt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `puValue` | `@uint64_t` | [out] The returned 64-bit unsigned integer.  This is the same as QCBORDecode_GetInt64(), but returns an unsigned integer and thus can only decode CBOR positive integers. |

```c
static void QCBORDecode_GetUInt64 ( QCBORDecodeContext * pCtx , uint64_t * puValue )
```

Decode next item into an unsigned 64-bit integer.

QCBOR_ERR_NUMBER_SIGN_CONVERSION is set if the input is a negative
integer.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

See also QCBORDecode_GetUInt64Convert() and QCBORDecode_GetUInt64ConvertAll().

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64`](../document.lm2#L10443):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64(input_pCtx input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2222)

Source: [qcbor_spiffy_decode.h:355](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L355) · [qcbor_spiffy_decode.h:371](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L371)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L371)


<a id="method-capi_801c46144f508163"></a>
## `QCBORDecode_GetUInt64Convert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `puValue` | `@uint64_t` | [out] The returned 64-bit unsigned integer.  This is the same as QCBORDecode_GetInt64Convert(), but returns an unsigned integer and thus sets `QCBOR_ERR_NUMBER_SIGN_CONVERSION` if the value to be decoded is negatve.  If floating-point HW use is disabled this will set |

```c
static void QCBORDecode_GetUInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , uint64_t * puValue )
```

Decode next item as an unsigned 64-bit integer with basic conversions.

QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
encountered. If half-precision support is disabled, this will set
QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number
is encountered.

If floating-point usage is disabled this will set
QCBOR_ERR_ALL_FLOAT_DISABLED if a floating point value is
encountered.

See also QCBORDecode_GetUInt64Convert() and
QCBORDecode_GetUInt64ConvertAll().

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64Convert`](../document.lm2#L10557):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2185)

Source: [qcbor_spiffy_decode.h:385](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L385) · [qcbor_spiffy_decode.h:410](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L410)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64Convert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L410)


<a id="method-capi_ec2820adcacffe4e"></a>
## `QCBORDecode_GetUInt64ConvertAll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `puValue` | `@uint64_t` | [out] The returned 64-bit unsigned integer.  This is the same as QCBORDecode_GetInt64ConvertAll(), but returns an unsigned integer and thus sets `QCBOR_ERR_NUMBER_SIGN_CONVERSION` if the value to be decoded is negatve.  See also QCBORDecode_GetUInt64() and QCBORDecode_GetUInt64Convert(). |

```c
void QCBORDecode_GetUInt64ConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , uint64_t * puValue )
```

Decode next item into an unsigned 64-bit integer with conversions

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64ConvertAll`](../document.lm2#L10568):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64ConvertAll(input_pCtx input_uConvertTypes input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6195)

Source: [qcbor_spiffy_decode.h:427](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L427) · [qcbor_spiffy_decode.h:441](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L441)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertAll](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L441)


<a id="method-capi_310a2dfb181804d0"></a>
## `QCBORDecode_GetUInt64ConvertAllInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
void QCBORDecode_GetUInt64ConvertAllInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64ConvertAllInMapN`](../document.lm2#L9823):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6223)

Source: [qcbor_spiffy_decode.h:446](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertAllInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L446)


<a id="method-capi_9ad6ff6216da4f4d"></a>
## `QCBORDecode_GetUInt64ConvertAllInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
void QCBORDecode_GetUInt64ConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64ConvertAllInMapSZ`](../document.lm2#L9288):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6256)

Source: [qcbor_spiffy_decode.h:452](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L452)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertAllInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L452)


<a id="method-capi_8ca8f441ec027697"></a>
## `QCBORDecode_GetUInt64ConvertInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetUInt64ConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64ConvertInMapN`](../document.lm2#L9831):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2194)

Source: [qcbor_spiffy_decode.h:415](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L415)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L415)


<a id="method-capi_da46b3f11f7aa5ed"></a>
## `QCBORDecode_GetUInt64ConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetUInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64ConvertInMapSZ`](../document.lm2#L9296):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2208)

Source: [qcbor_spiffy_decode.h:421](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L421)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L421)


<a id="method-capi_2fb9c759a0a3e8e9"></a>
## `QCBORDecode_GetUInt64InMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetUInt64InMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64InMapN`](../document.lm2#L9711):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64InMapN(input_pCtx input_nLabel input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2228)

Source: [qcbor_spiffy_decode.h:375](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L375)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64InMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L375)


<a id="method-capi_563fe7284d056dfe"></a>
## `QCBORDecode_GetUInt64InMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetUInt64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64InMapSZ`](../document.lm2#L9176):**

```lm2
document\binary\qcbor\QCBORDecode_GetUInt64InMapSZ(input_pCtx input_szLabel input_puValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2239)

Source: [qcbor_spiffy_decode.h:380](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L380)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64InMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L380)


<a id="method-capi_c29ae75e9a8d8d5a"></a>
## `QCBORDecode_GetURI`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pURI` | `@UsefulBufC` | [out] The decoded URI.  This decodes a standard CBOR URI tag, integer tag number of 32, or encoded CBOR that is not a tag, that is a URI encoded in a text string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_URI`, QCBOREncode_AddTURI() and |

```c
static void QCBORDecode_GetURI ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pURI )
```

Decode the next item as a URI.

QCBOR_TYPE_URI.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetURI`](../document.lm2#L10794):**

```lm2
document\binary\qcbor\QCBORDecode_GetURI(input_pCtx input_uTagRequirement input_pURI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2769)

Source: [qcbor_spiffy_decode.h:1715](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1715) · [qcbor_spiffy_decode.h:1734](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1734)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetURI](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1734)


<a id="method-capi_6ccdaf0d4de17daa"></a>
## `QCBORDecode_GetURIInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pURI` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetURIInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pURI )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetURIInMapN`](../document.lm2#L9993):**

```lm2
document\binary\qcbor\QCBORDecode_GetURIInMapN(input_pCtx input_nLabel input_uTagRequirement input_pURI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2784)

Source: [qcbor_spiffy_decode.h:1739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1739)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetURIInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1739)


<a id="method-capi_fb62d6ebba42dfff"></a>
## `QCBORDecode_GetURIInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pURI` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetURIInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pURI )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetURIInMapSZ`](../document.lm2#L9449):**

```lm2
document\binary\qcbor\QCBORDecode_GetURIInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pURI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2800)

Source: [qcbor_spiffy_decode.h:1745](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1745)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetURIInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1745)


<a id="method-capi_7d2eb9efd5c3f890"></a>
## `QCBORDecode_GetUndefined`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  The CBOR item to decode must be the CBOR simple value (CBOR type 7) |

```c
static void QCBORDecode_GetUndefined ( QCBORDecodeContext * pCtx )
```

Decode the next item as a CBOR "undefined" item.

undefined. The reason to call this is to see if an error is
returned or not indicating whether the item is a CBOR undefed
item. If it is not then the `QCBOR_ERR_UNEXPECTED_TYPE` error is
set.

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUndefined`](../document.lm2#L13836):**

```lm2
document\binary\qcbor\QCBORDecode_GetUndefined(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2644)

Source: [qcbor_spiffy_decode.h:1176](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1176) · [qcbor_spiffy_decode.h:1188](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1188)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUndefined](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1188)


<a id="method-capi_90bbd4741ef9d6a1"></a>
## `QCBORDecode_GetUndefinedInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBORDecode_GetUndefinedInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUndefinedInMapN`](../document.lm2#L9584):**

```lm2
document\binary\qcbor\QCBORDecode_GetUndefinedInMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2655)

Source: [qcbor_spiffy_decode.h:1191](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1191)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUndefinedInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1191)


<a id="method-capi_26f242b70a10b3c6"></a>
## `QCBORDecode_GetUndefinedInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBORDecode_GetUndefinedInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUndefinedInMapSZ`](../document.lm2#L9048):**

```lm2
document\binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_spiffy_decode.h:2663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2663)

Source: [qcbor_spiffy_decode.h:1195](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1195)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUndefinedInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1195)


<a id="method-capi_65483e9b2ce7864a"></a>
## `QCBORDecode_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The context to initialize. |
| `EncodedCBOR` | `UsefulBufC` | [in] The buffer with CBOR encoded bytes to be decoded. |
| `nMode` | `QCBORDecodeMode` | [in] See below and `QCBORDecodeMode`.  Initialize context for a pre-order traversal of the encoded CBOR tree.  Most CBOR decoding can be completed by calling this function to start and QCBORDecode_GetNext() in a loop.  If indefinite-length strings are to be decoded, then QCBORDecode_SetMemPool() or QCBORDecode_SetUpAllocator() must be called to set up a string allocator.  Three decoding modes are supported.  In normal mode, @ref QCBOR_DECODE_MODE_NORMAL, maps are decoded and strings and integers are accepted as map labels. If a label is other than these, the error `QCBOR_ERR_MAP_LABEL_TYPE` is returned by QCBORDecode_GetNext().  In strings-only mode, `QCBOR_DECODE_MODE_MAP_STRINGS_ONLY`, only text strings are accepted for map labels.  This lines up with CBOR that converts to JSON. The error `QCBOR_ERR_MAP_LABEL_TYPE` is returned by QCBORDecode_GetNext() if anything but a text string label is encountered.  In `QCBOR_DECODE_MODE_MAP_AS_ARRAY` maps are treated as special arrays.  They will be returned with special `uDataType` @ref QCBOR_TYPE_MAP_AS_ARRAY and `uCount`, the number of items, will be double what it would be for a normal map because the labels are also counted. This mode is useful for decoding CBOR that has labels that are not integers or text strings, but the caller must manage much of the map decoding. |

```c
void QCBORDecode_Init ( QCBORDecodeContext * pCtx , UsefulBufC EncodedCBOR , QCBORDecodeMode nMode )
```

Initialize the CBOR decoder context.

Public function, see header file

**Native result:** `void`.

**Call shape [`QCBORDecode_Init`](../document.lm2#L8992):**

```lm2
document\binary\qcbor\QCBORDecode_Init(input_pCtx input_EncodedCBOR input_nMode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-656)

Source: [qcbor_decode.c:652](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L652) · [qcbor_decode.h:666](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L666) · [qcbor_decode.h:704](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L704)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_f90a71f4dabd3f9b"></a>
## `QCBORDecode_IsNotWellFormedError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uErr` | `QCBORError` | [in] The QCBOR error code. |

**LMX result type:** `native_bool`.

```c
static bool QCBORDecode_IsNotWellFormedError ( QCBORError uErr )
```

Whether an error indicates non-well-formed CBOR.

**Result:** `true` if the error code indicates non-well-formed CBOR.

**Call shape [`QCBORDecode_IsNotWellFormedError`](../document.lm2#L8360):**

```lm2
document\binary\qcbor\QCBORDecode_IsNotWellFormedError(input_uErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1670)

Source: [qcbor_decode.h:1317](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1317) · [qcbor_decode.h:1324](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1324)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_571879618416c0c7"></a>
## `QCBORDecode_IsTagged`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pItem` | `@const_QCBORItem` | [in] The CBOR item to check. |
| `uTag` | `uint64_t` | [in] The tag to check, one of `CBOR_TAG_XXX`, for example, `CBOR_TAG_DATE_STRING`. |

**LMX result type:** `native_bool`.

```c
bool QCBORDecode_IsTagged ( QCBORDecodeContext * pCtx , const QCBORItem * pItem , uint64_t uTag )
```

Deprecated -- Determine if a CBOR item is a particular tag.

Public function, see header qcbor/qcbor_decode.h file

**Result:** true if it was tagged, false if not.

See QCBORDecode_GetNext() for the main description of tag
handling. For tags that are not fully decoded a bit corresponding
to the tag is set in in `uTagBits` in the `QCBORItem`. The
particular bit depends on an internal mapping table. This function
checks for set bits against the mapping table.

Typically, a protocol implementation just wants to know if a
particular tag is present. That is what this provides. To get the
full list of tags on a data item, see
QCBORDecode_GetNextWithTags().

Also see QCBORDecode_SetCallerConfiguredTagList() for the means to
add new tags to the internal list so they can be checked for with
this function.

**Call shape [`QCBORDecode_IsTagged`](../document.lm2#L10355):**

```lm2
document\binary\qcbor\QCBORDecode_IsTagged(input_pCtx input_pItem input_uTag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2826)

Source: [qcbor_decode.c:2822](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2822) · [qcbor_decode.h:1556](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1556) · [qcbor_decode.h:1582](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1582)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_7a39bb14e002db6a"></a>
## `QCBORDecode_IsUnrecoverableError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uErr` | `QCBORError` | [in] The QCBOR error code. |

**LMX result type:** `native_bool`.

```c
static bool QCBORDecode_IsUnrecoverableError ( QCBORError uErr )
```

Whether a decoding error is recoverable.

QCBORError.

**Result:** `true` if the error code indicates and uncrecoverable error.

When an error is unrecoverable, no further decoding of the input is
possible.  CBOR is a compact format with almost no redundancy so
errors like incorrect lengths or array counts are
unrecoverable. Unrecoverable errors also occur when implementation
limits such as the limit on array and map nesting are encountered.
When the built-in decoding of a tag like an epoch date encounters
an error such as a data item of an unexpected type, this is also an
unrecoverable error because the internal decoding doesn't try to
decode everything in the tag.

The unrecoverable errors are a range of the errors in

**Call shape [`QCBORDecode_IsUnrecoverableError`](../document.lm2#L8373):**

```lm2
document\binary\qcbor\QCBORDecode_IsUnrecoverableError(input_uErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1681)

Source: [qcbor_decode.h:1327](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1327) · [qcbor_decode.h:1347](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1347)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_d951d800ddd3c79e"></a>
## `QCBORDecode_PartialFinish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The context to check. |
| `puConsumed` | `@size_t` | [out] The number of bytes consumed so far. May be `NULL.` |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_PartialFinish ( QCBORDecodeContext * pCtx , size_t * puConsumed )
```

Return number of bytes consumed so far.

Public function, see header qcbor/qcbor_decode.h file

**Result:** The same as QCBORDecode_Finish();

This is primarily for partially decoding CBOR sequences. It is the
same as QCBORDecode_Finish() except it returns the number of bytes
consumed and doesn't call the destructor for the string allocator
(See `QCBORDecode_SetMemPool`()).

When this is called before all input bytes are consumed, @ref
QCBOR_ERR_EXTRA_BYTES will be returned as QCBORDecode_Finish()
does. For typical use of this, that particular error is disregarded.

Decoding with the same `QCBORDecodeContext` can continue after
calling this and this may be called many times.

Another way to resume decoding is to call QCBORDecode_Init() with the
bytes not decoded, but this only works on CBOR sequences when the
decoding stopped with no open arrays, maps or byte strings.

**Call shape [`QCBORDecode_PartialFinish`](../document.lm2#L10430):**

```lm2
document\binary\qcbor\QCBORDecode_PartialFinish(input_pCtx input_puConsumed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2853)

Source: [qcbor_decode.c:2849](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2849) · [qcbor_decode.h:1231](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1231) · [qcbor_decode.h:1257](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1257)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_f87265f93f97a317"></a>
## `QCBORDecode_PeekNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item.  This is the same as QCBORDecode_VPeekNext() except it doesn't set the internal decoding error and will attempt to decode even if the decoder is in the error state. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_PeekNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

Get the next data item without consuming it without use of internal error state.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `QCBORError`.

**Call shape [`QCBORDecode_PeekNext`](../document.lm2#L10121):**

```lm2
document\binary\qcbor\QCBORDecode_PeekNext(input_pCtx input_pDecodedItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2721)

Source: [qcbor_decode.c:2717](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2717) · [qcbor_decode.h:1052](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1052) · [qcbor_decode.h:1064](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1064)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_5b008b01cfe3c1ed"></a>
## `QCBORDecode_Private_EnterBoundedMapOrArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uType` | `uint8_t` | Expected QCBOR item/container type used to validate the selected decoded item. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_EnterBoundedMapOrArray ( QCBORDecodeContext * pCtx , uint8_t uType , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_EnterBoundedMapOrArray`](../document.lm2#L10658):**

```lm2
document\binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(input_pCtx input_uType input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4160)

Source: [qcbor_spiffy_decode.h:2068](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2068) · [qcbor_spiffy_decode.h:2070](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2070) · [qcbor_spiffy_decode.h:2068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2068)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_EnterBoundedMapOrArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2070)


<a id="method-capi_7a15f3ff18fbde70"></a>
## `QCBORDecode_Private_ExitBoundedMapOrArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uType` | `uint8_t` | Expected QCBOR item/container type used to validate the selected decoded item. † |

```c
void QCBORDecode_Private_ExitBoundedMapOrArray ( QCBORDecodeContext * pCtx , uint8_t uType )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_ExitBoundedMapOrArray`](../document.lm2#L10596):**

```lm2
document\binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(input_pCtx input_uType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4299)

Source: [qcbor_spiffy_decode.h:2074](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2074) · [qcbor_spiffy_decode.h:2076](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2076) · [qcbor_spiffy_decode.h:2074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2074)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_ExitBoundedMapOrArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2076)


<a id="method-capi_56d2907f64f7d6f7"></a>
## `QCBORDecode_Private_GetArrayOrMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uType` | `uint8_t` | Expected QCBOR item/container type used to validate the selected decoded item. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pEncodedCBOR` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_Private_GetArrayOrMap ( QCBORDecodeContext * pCtx , uint8_t uType , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetArrayOrMap`](../document.lm2#L10674):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetArrayOrMap(input_pCtx input_uType input_pItem input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3637)

Source: [qcbor_spiffy_decode.h:2274](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2274) · [qcbor_spiffy_decode.h:2276](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2276) · [qcbor_spiffy_decode.h:2274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2274)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetArrayOrMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2276)


<a id="method-capi_5664cafa407a243a"></a>
## `QCBORDecode_Private_GetDoubleConvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_GetDoubleConvert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , double * pValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetDoubleConvert`](../document.lm2#L10499):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetDoubleConvert(input_pCtx input_uConvertTypes input_pValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6376)

Source: [qcbor_spiffy_decode.h:2105](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2105) · [qcbor_spiffy_decode.h:2107](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2107) · [qcbor_spiffy_decode.h:2105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2105)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetDoubleConvert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2107)


<a id="method-capi_f7b3fd051f9181b8"></a>
## `QCBORDecode_Private_GetDoubleConvertInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_GetDoubleConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , double * pdValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetDoubleConvertInMapN`](../document.lm2#L9766):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6404)

Source: [qcbor_spiffy_decode.h:2112](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2112) · [qcbor_spiffy_decode.h:2114](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2114) · [qcbor_spiffy_decode.h:2112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2112)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetDoubleConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2114)


<a id="method-capi_eebb4071c7a5f6cc"></a>
## `QCBORDecode_Private_GetDoubleConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_GetDoubleConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetDoubleConvertInMapSZ`](../document.lm2#L9231):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6433)

Source: [qcbor_spiffy_decode.h:2120](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2120) · [qcbor_spiffy_decode.h:2122](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2122) · [qcbor_spiffy_decode.h:2120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2120)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetDoubleConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2122)


<a id="method-capi_0522e8e7ca85bde7"></a>
## `QCBORDecode_Private_GetInt64Convert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] Bit mask list of conversion options. |
| `pnValue` | `@int64_t` | [out] Result of the conversion. |
| `pItem` | `@QCBORItem` | [in,out] Temporary space to store Item, returned item.  See QCBORDecode_GetInt64Convert(). |

```c
void QCBORDecode_Private_GetInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , int64_t * pnValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

Almost-public method to decode a number and convert to int64_t (semi-private).

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetInt64Convert`](../document.lm2#L10540):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:5590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5590)

Source: [qcbor_decode.c:5579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5579) · [qcbor_spiffy_decode.h:2080](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2080) · [qcbor_spiffy_decode.h:2082](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2082)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetInt64Convert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2082)


<a id="method-capi_1d18962b5ec167d0"></a>
## `QCBORDecode_Private_GetInt64ConvertInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `nLabel` | `int64_t` | [in] Label to find in map. |
| `uConvertTypes` | `uint32_t` | [in] Bit mask list of conversion options. |
| `pnValue` | `@int64_t` | [out] Result of the conversion. |
| `pItem` | `@QCBORItem` | [in,out] Temporary space to store Item, returned item.  See QCBORDecode_GetInt64ConvertInMapN(). |

```c
void QCBORDecode_Private_GetInt64ConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , int64_t * pnValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

Almost-public method to decode a number and convert to int64_t (semi-private).

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetInt64ConvertInMapN`](../document.lm2#L9808):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:5617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5617)

Source: [qcbor_decode.c:5605](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5605) · [qcbor_spiffy_decode.h:2087](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2087) · [qcbor_spiffy_decode.h:2089](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2089)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetInt64ConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2089)


<a id="method-capi_f6d5c30954f1a357"></a>
## `QCBORDecode_Private_GetInt64ConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `szLabel` | `const_char_ptr` | [in] Label to find in map. |
| `uConvertTypes` | `uint32_t` | [in] Bit mask list of conversion options. |
| `pnValue` | `@int64_t` | [out] Result of the conversion. |
| `pItem` | `@QCBORItem` | [in,out] Temporary space to store Item, returned item.  See QCBORDecode_GetInt64ConvertInMapSZ(). |

```c
void QCBORDecode_Private_GetInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

Almost-public method to decode a number and convert to int64_t (semi-private).

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetInt64ConvertInMapSZ`](../document.lm2#L9273):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:5645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5645)

Source: [qcbor_decode.c:5633](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5633) · [qcbor_spiffy_decode.h:2095](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2095) · [qcbor_spiffy_decode.h:2097](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2097)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetInt64ConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2097)


<a id="method-capi_302e9db6f3f24ce6"></a>
## `QCBORDecode_Private_GetMIME`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pItem` | `@const_QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pMessage` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsTag257` | `@native_bool` | Receives whether the MIME message uses CBOR tag 257 rather than the text MIME tag. † |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_Private_GetMIME ( uint8_t uTagRequirement , const QCBORItem * pItem , UsefulBufC * pMessage , bool * pbIsTag257 )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `QCBORError`.

**Call shape [`QCBORDecode_Private_GetMIME`](../document.lm2#L13717):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetMIME(input_uTagRequirement input_pItem input_pMessage input_pbIsTag257)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:5035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5035)

Source: [qcbor_spiffy_decode.h:2173](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2173) · [qcbor_spiffy_decode.h:2175](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2175) · [qcbor_spiffy_decode.h:2173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetMIME](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2175)


<a id="method-capi_f0cecab83943d12d"></a>
## `QCBORDecode_Private_GetTaggedString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `TagSpec` | `QCBOR_Private_TagSpec` | Accepted CBOR tag/type combinations for this tagged-string decoding operation. † |
| `pBstr` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_Private_GetTaggedString ( QCBORDecodeContext * pCtx , QCBOR_Private_TagSpec TagSpec , UsefulBufC * pBstr )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetTaggedString`](../document.lm2#L8966):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetTaggedString(input_pCtx input_TagSpec input_pBstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:4888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4888)

Source: [qcbor_spiffy_decode.h:2151](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2151) · [qcbor_spiffy_decode.h:2153](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2153) · [qcbor_spiffy_decode.h:2151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetTaggedString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2153)


<a id="method-capi_c80661fbe60b893c"></a>
## `QCBORDecode_Private_GetTaggedStringInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `TagSpec` | `QCBOR_Private_TagSpec` | Accepted CBOR tag/type combinations for this tagged-string decoding operation. † |
| `pString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_Private_GetTaggedStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , QCBOR_Private_TagSpec TagSpec , UsefulBufC * pString )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetTaggedStringInMapN`](../document.lm2#L9611):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(input_pCtx input_nLabel input_TagSpec input_pString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3944)

Source: [qcbor_spiffy_decode.h:2158](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2158) · [qcbor_spiffy_decode.h:2160](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2160) · [qcbor_spiffy_decode.h:2158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2158)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetTaggedStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2160)


<a id="method-capi_2428de3807fdc886"></a>
## `QCBORDecode_Private_GetTaggedStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `TagSpec` | `QCBOR_Private_TagSpec` | Accepted CBOR tag/type combinations for this tagged-string decoding operation. † |
| `pString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_Private_GetTaggedStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBOR_Private_TagSpec TagSpec , UsefulBufC * pString )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetTaggedStringInMapSZ`](../document.lm2#L9075):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(input_pCtx input_szLabel input_TagSpec input_pString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3969)

Source: [qcbor_spiffy_decode.h:2165](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2165) · [qcbor_spiffy_decode.h:2167](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2167) · [qcbor_spiffy_decode.h:2165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetTaggedStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2167)


<a id="method-capi_ae754ec887b38f9d"></a>
## `QCBORDecode_Private_GetUInt64Convert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_GetUInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , uint64_t * puValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetUInt64Convert`](../document.lm2#L10584):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6000)

Source: [qcbor_spiffy_decode.h:2043](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2043) · [qcbor_spiffy_decode.h:2045](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2045) · [qcbor_spiffy_decode.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2043)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetUInt64Convert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2045)


<a id="method-capi_b2b95ee9d6aa6758"></a>
## `QCBORDecode_Private_GetUInt64ConvertInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_GetUInt64ConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , uint64_t * puValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapN`](../document.lm2#L9849):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6028)

Source: [qcbor_spiffy_decode.h:2051](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2051) · [qcbor_spiffy_decode.h:2053](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2053) · [qcbor_spiffy_decode.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2051)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetUInt64ConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2053)


<a id="method-capi_3a96df8b7b7e60e0"></a>
## `QCBORDecode_Private_GetUInt64ConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_GetUInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue , QCBORItem * pItem )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../document.lm2#L9314):**

```lm2
document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue input_pItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:6057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6057)

Source: [qcbor_spiffy_decode.h:2060](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2060) · [qcbor_spiffy_decode.h:2062](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2062) · [qcbor_spiffy_decode.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_spiffy_decode.h#L2060)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetUInt64ConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2062)


<a id="method-capi_8203417f995bc9ca"></a>
## `QCBORDecode_Private_SearchAndGetArrayOrMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pTarget` | `@QCBORItem` | [in] The label and type of the array or map to retrieve. |
| `pItem` | `@QCBORItem` | [out] The item for the array/map. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Pointer and length of the encoded map or array.  When this is complete, the traversal cursor is unchanged. |

```c
void QCBORDecode_Private_SearchAndGetArrayOrMap ( QCBORDecodeContext * pCtx , QCBORItem * pTarget , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

Semi-private funcion used by public inline functions. See qcbor_decode.c

Semi-private. Get pointer, length and item count of an array or map.

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_SearchAndGetArrayOrMap`](../document.lm2#L10221):**

```lm2
document\binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(input_pCtx input_pTarget input_pItem input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3736)

Source: [qcbor_decode.c:3725](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3725) · [qcbor_spiffy_decode.h:2282](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2282) · [qcbor_spiffy_decode.h:2284](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2284)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_SearchAndGetArrayOrMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2284)


<a id="method-capi_76ff5b7be265bff9"></a>
## `QCBORDecode_RetrieveUndecodedInput`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |

**LMX result type:** `UsefulBufC`.

```c
static UsefulBufC QCBORDecode_RetrieveUndecodedInput ( QCBORDecodeContext * pCtx )
```

Retrieve the undecoded input buffer.

**Result:** The input that was given to QCBORDecode_Init().

A simple convenience method, should it be useful to get the original input back.

**Call shape [`QCBORDecode_RetrieveUndecodedInput`](../document.lm2#L13777):**

```lm2
document\binary\qcbor\QCBORDecode_RetrieveUndecodedInput(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1650)

Source: [qcbor_decode.h:1260](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1260) · [qcbor_decode.h:1270](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1270)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_ccbcbd1666b2789f"></a>
## `QCBORDecode_Rewind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  If an array, map or wrapping byte string has been entered this sets the traversal cursor to its beginning. If several arrays, maps or byte strings have been entered, this sets the traversal cursor to the beginning of the one most recently entered.  If no map or array has been entered, this resets the traversal cursor to the beginning of the input CBOR.  This also resets the error state. |

```c
void QCBORDecode_Rewind ( QCBORDecodeContext * pCtx )
```

Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_Rewind`](../document.lm2#L13846):**

```lm2
document\binary\qcbor\QCBORDecode_Rewind(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3263)

Source: [qcbor_decode.c:3259](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3259) · [qcbor_spiffy_decode.h:942](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L942) · [qcbor_spiffy_decode.h:959](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L959)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Rewind](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L959)


<a id="method-capi_0167fbf710a5c6d6"></a>
## `QCBORDecode_SetCallerConfiguredTagList`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pTagList` | `@const_QCBORTagListIn` | [out] Structure holding the list of tags to configure.  Tag handling has been revised and it is no longer ncessary to use this.  See QCBORDecode_GetNthTag(). |

```c
void QCBORDecode_SetCallerConfiguredTagList ( QCBORDecodeContext * pCtx , const QCBORTagListIn * pTagList )
```

Deprecated -- Configure list of caller-selected tags to be recognized.

Deprecated public function, see header file

**Native result:** `void`.

**Call shape [`QCBORDecode_SetCallerConfiguredTagList`](../document.lm2#L10368):**

```lm2
document\binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(input_pCtx input_pTagList)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-698)

Source: [qcbor_decode.c:694](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L694) · [qcbor_decode.h:1542](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1542) · [qcbor_decode.h:1552](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1552)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_d11ccf369440d35e"></a>
## `QCBORDecode_SetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `uError` | `QCBORError` | [in] The error code to set.  Once set, none of the QCBORDecode methods will do anything and the error code set will stay until cleared with QCBORDecode_GetAndResetError().  A user-defined error can be set deep in some decoding layers to short-circuit further decoding and propagate up.  When the error condition is set, QCBORDecode_VGetNext() will always return an item with data and label type as `QCBOR_TYPE_NONE`.  The main intent of this is to set a user-defined error code in the range of `QCBOR_ERR_FIRST_USER_DEFINED` to |

```c
static void QCBORDecode_SetError ( QCBORDecodeContext * pCtx , QCBORError uError )
```

Manually set error condition, or set user-defined error.

QCBOR_ERR_LAST_USER_DEFINED, but it is OK to set QCBOR-defined
error codes too.

**Native result:** `void`.

**Call shape [`QCBORDecode_SetError`](../document.lm2#L8929):**

```lm2
document\binary\qcbor\QCBORDecode_SetError(input_pCtx input_uError)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1693)

Source: [qcbor_decode.h:1350](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1350) · [qcbor_decode.h:1371](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1371)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_d264ed79f438c7c1"></a>
## `QCBORDecode_SetMemPool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `MemPool` | `UsefulBuf` | [in] The pointer and length of the memory pool. |
| `bAllStrings` | `native_bool` | [in] If true, all strings, even of definite length, will be allocated with the string allocator. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_SetMemPool ( QCBORDecodeContext * pCtx , UsefulBuf MemPool , bool bAllStrings )
```

Set up the MemPool string allocator for indefinite-length strings.

Public function, see header qcbor/qcbor_decode.h file

**Result:** Error if the MemPool was greater than `UINT32_MAX`
or less than `QCBOR_DECODE_MIN_MEM_POOL_SIZE`.

Indefinite-length strings (text and byte) cannot be decoded unless
there is a string allocator configured. MemPool is a simple
built-in string allocator that allocates bytes from a memory pool
handed to it by calling this function.  The memory pool is just a
pointer and length for some block of memory that is to be used for
string allocation. It can come from the stack, heap or other.

The memory pool must be `QCBOR_DECODE_MIN_MEM_POOL_SIZE` plus
space for all the strings allocated.  There is no overhead per
string allocated. A conservative way to size this buffer is to make
it the same size as the CBOR being decoded plus @ref
QCBOR_DECODE_MIN_MEM_POOL_SIZE.

This memory pool is used for all indefinite-length strings that are
text strings or byte strings, including strings used as labels.

The pointers to strings in `QCBORItem` will point into the
memory pool set here. They do not need to be individually
freed. Just discard the buffer when they are no longer needed.

If `bAllStrings` is set, then the size will be the overhead plus
the space to hold **all** strings, definite and indefinite-length,
value or label. The advantage of this is that after the decode is
complete, the original memory holding the encoded CBOR does not
need to remain valid.

This simple allocator is not hard linked to the QCBOR decoder.
Assuming dead-stripping of unused symbols is being performed, this
simple allocator will not be linked in unless
QCBORDecode_SetMemPool() is called.

See also QCBORDecode_SetUpAllocator() to set up a custom allocator
if this one isn't sufficient.

**Call shape [`QCBORDecode_SetMemPool`](../document.lm2#L9024):**

```lm2
document\binary\qcbor\QCBORDecode_SetMemPool(input_pCtx input_MemPool input_bAllStrings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3105)

Source: [qcbor_decode.c:3101](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3101) · [qcbor_decode.h:707](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L707) · [qcbor_decode.h:754](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L754)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_825025ca7b5c0f11"></a>
## `QCBORDecode_SetUpAllocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context to set up an allocator for. |
| `pfAllocateFunction` | `QCBORStringAllocate` | [in] Pointer to function that will be called by QCBOR for allocations and frees. |
| `pAllocateContext` | `@` | [in] Context passed to @c pfAllocateFunction. |
| `bAllStrings` | `native_bool` | [in] If true, all strings, even of definite length, will be allocated with the string allocator.  Indefinite-length strings (text and byte) cannot be decoded unless a string allocator is configured. QCBORDecode_SetUpAllocator() allows the caller to configure an external string allocator implementation if the internal string allocator is unsuitable. See QCBORDecode_SetMemPool() to configure the internal allocator.  The string allocator configured here is a custom one designed and implemented by the caller.  See `QCBORStringAllocate` for the requirements for a string allocator implementation.  A malloc-based string external allocator can be obtained by calling |

```c
void QCBORDecode_SetUpAllocator ( QCBORDecodeContext * pCtx , QCBORStringAllocate pfAllocateFunction , void * pAllocateContext , bool bAllStrings )
```

Sets up a custom string allocator for indefinite-length strings

QCBORDecode_MakeMallocStringAllocator(). It will return a
function and pointer that can be given here as `pAllocatorFunction`
and `pAllocatorContext.` It uses standard `malloc`() so `free`()
must be called on all strings marked by `uDataAlloc` @c == `1` or
uLabelAlloc @c == `1` in `QCBORItem`. Note this is in a
separate GitHub repository.

Public function, see header file

**Native result:** `void`.

**Call shape [`QCBORDecode_SetUpAllocator`](../document.lm2#L8952):**

```lm2
document\binary\qcbor\QCBORDecode_SetUpAllocator(input_pCtx input_pfAllocateFunction input_pAllocateContext input_bAllStrings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-680)

Source: [qcbor_decode.c:676](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L676) · [qcbor_decode.h:759](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L759) · [qcbor_decode.h:793](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L793)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_41e3bf8a693424ba"></a>
## `QCBORDecode_Tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |

**LMX result type:** `uint32_t`.

```c
static uint32_t QCBORDecode_Tell ( QCBORDecodeContext * pCtx )
```

Get the current traversal cursort offset in the input CBOR.

UINT32_MAX is returned.

When decoding map items, the position returned is always of the
label, never the value.

For indefinite-length arrays and maps, the break byte is consumed
when the last item in the array or map is consumed so the cursor is
at the next item to be decoded as expected.

There are some special rules for the traversal cursor when fetching
map items by label. See the description of `SpiffyDecode`.

When traversal is bounded because an array or map has been entered
(e.g., QCBORDecode_EnterMap()) and all items in the array or map
have been consumed, the position returned will be of the item
outside of the array or map. The array or map must be exited before
QCBORDecode_VGetNext() will decode it.

In many cases the position returned will be in the middle of
an array or map. It will not be possible to start decoding at
that location with another instance of the decoder and go to
the end. It is not valid CBOR. If the input is a CBOR sequence
and the position is not in the moddle of an array or map
then it is possible to decode to the end.

There is no corresponding seek method because it is too complicated
to restore the internal decoder state that tracks nesting.

**Result:** The traversal cursor offset or `UINT32_MAX.`

The position returned is always the start of the next item that
would be next decoded with QCBORDecode_VGetNext(). The cursor
returned may be at the end of the input in which case the next call
to QCBORDecode_VGetNext() will result in the @ref
QCBOR_ERR_NO_MORE_ITEMS. See also QCBORDecode_AtEnd().

If the decoder is in error state from previous decoding,

**Call shape [`QCBORDecode_Tell`](../document.lm2#L13791):**

```lm2
document\binary\qcbor\QCBORDecode_Tell(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1639)

Source: [qcbor_decode.h:1067](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1067) · [qcbor_decode.h:1110](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_0abfc7e49af93ae4"></a>
## `QCBORDecode_VGetNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item. |

```c
void QCBORDecode_VGetNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

Get the next item (integer, byte string, array...) in the preorder traversal of the CBOR tree.

pDecodedItem is filled from the decoded item. Generally, the
following data is returned in the structure:

- `uDataType` which indicates which member of the `val` union the
data is in. This decoder figures out the type based on the CBOR
major type, the CBOR "additionalInfo", the CBOR optional tags and
the value of the integer.

- The value of the item, which might be an integer, a pointer and a
length, the count of items in an array, a floating-point number or
other.

- The nesting level for maps and arrays.

- The label for an item in a map, which may be a text or byte string
or an integer.

- The unprocessed tag numbers for which the item is the tag content.

See `QCBORItem` for all the details about what is returned.

This function handles arrays and maps. When an array or map is
first encountered a `QCBORItem` will be returned with major type
QCBOR_TYPE_ARRAY or `QCBOR_TYPE_MAP`.  @c
QCBORItem.val.uNestLevel gives the nesting level of the opening of
the array or map. When the next item is fetched, it will be the
first one in the array or map and its `QCBORItem.val.uNestLevel`
will be one more than that of the opening of the array or map.

Nesting level 0 is the top-most nesting level. The first item
decoded always has nesting level 0. A map or array at the top level
has nesting level 0 and the members of the array or map have
nesting level 1.

Here is an example of how the nesting level is reported for a CBOR
sequence with no arrays or maps at all.

Here is an example of how the nesting level is reported for a CBOR
sequence with a simple array and some top-level items.

Here's a more complex example that is not a CBOR sequence

In `QCBORItem`, `uNextNestLevel` is the nesting level for the
next call to QCBORDecode_VGetNext(). It indicates if any maps or
arrays were closed out during the processing of the just-fetched
QCBORItem. This processing includes a look-ahead for any
breaks that close out indefinite-length arrays or maps. This value
is needed to be able to understand the hierarchical structure. If
uNextNestLevel is not equal to `uNestLevel` the end of the
current map or array has been encountered. This works for both
definite and indefinite-length arrays so it is the best way to find the
end of a map or array. Alternatively, for definite-length arrays,
QCBORItem.val.uCount contains the number of items in the
array. For indefinite-length arrays, `QCBORItem.val.uCount`
is `UINT16_MAX.`

All tags defined in RFC 8949 are automatically fully decoded. There
are QCBOR_TYPES and members in `QCBORItem` for them. For
example, the tag 9 will show up in the `QCBORItem` as type
QCBOR_TYPE_POSBIGNUM with the value in
QCBORItem.val.bignum. There is also support for
some of the tags in the IANA tag registry.

Most tags with a CBOR_TAG_XXX define in qcbor_common.h like @ref
CBOR_TAG_DATE_STRING are automaticlly decoded by QCBOR. Those that
are defined but not decoded are so noted.

Tags that are not decoded by QCBOR will be identified and recorded
in `QCBORItem`. Use QCBORDecode_GetNthTag() to get them. Only
QCBOR_MAX_TAGS_PER_ITEM tags are recorded per item and an
error is returned if there are more than that.

Previous versions of QCBOR handled tags in a more complex way using
QCBORDecode_SetCallerConfiguredTagList() and
QCBORDecode_GetNextWithTags().  This version is largely compatible, but
imposes the limit of `QCBOR_MAX_TAGS_PER_ITEM` tags per item.

See `Tags`-Overview for a description of how to go about
creating custom tags.

This tag decoding design is to be open-ended and flexible to be
able to handle newly defined tags, while using very little memory,
in particular keeping `QCBORItem` as small as possible.

See [Decode Error Overview](#Decode-Errors-Overview).

If a decoding error occurs or previously occured, `uDataType` and
uLabelType will be set to `QCBOR_TYPE_NONE`. If there is no
need to know the specific error, it is sufficient to check for @ref
QCBOR_TYPE_NONE.

Errors fall in several categories:

- Not well-formed errors are those where there is something
syntactically and fundamentally wrong with the CBOR being
decoded. Decoding should stop completely.

- Invalid CBOR is well-formed, but still not correct. It is
probably best to stop decoding, but not necessary.

- This implementation has some size limits. They should rarely be
encountered. If they are it may because something is wrong with
the CBOR, for example an array size is incorrect.

- There are a few CBOR constructs that are not handled without some
extra configuration. These are indefinite length strings and maps
with labels that are not strings or integers. See
QCBORDecode_Init().  Also, the QCBOR library may have been
compiled with some features disabled to reduce code size and this
can result in some errors.

- Resource exhaustion. This only occurs when a string allocator is
configured to handle indefinite-length strings as other than
that, this implementation does no dynamic memory allocation.

| Error | Description |
| ---- | ---- |
| __Not well-formed errors__  ||
| `QCBOR_ERR_HIT_END`                 | Partial data item; need more input bytes to complete decoding |
| `QCBOR_ERR_UNSUPPORTED`             | Input contains CBOR with reserved additional info values |
| `QCBOR_ERR_BAD_TYPE_7`              | Simple value encoded as two-byte integer rather than one |
| `QCBOR_ERR_BAD_BREAK`               | Break occured outside an indefinite-length map or such |
| `QCBOR_ERR_BAD_INT`                 | Length of integer is bad |
| `QCBOR_ERR_INDEFINITE_STRING_CHUNK` | One of the chunks in indefinite-length string is the wrong type |
| __Invalid CBOR__  ||
| `QCBOR_ERR_NO_MORE_ITEMS`        | Need more input data items to decode |
| `QCBOR_ERR_BAD_EXP_AND_MANTISSA` | The structure of a big float or big number is invalid |
| `QCBOR_ERR_UNRECOVERABLE_TAG_CONTENT` | The content of a tag is of the wrong type |
| __Implementation Limits__  ||
| `QCBOR_ERR_INT_OVERFLOW`                  | Input integer smaller than INT64_MIN |
| `QCBOR_ERR_ARRAY_DECODE_TOO_LONG`         | Array or map has more elements than can be handled |
| `QCBOR_ERR_DATE_OVERFLOW`                 | Date larger than can be handled |
| `QCBOR_ERR_ARRAY_DECODE_NESTING_TOO_DEEP` | Nesting deeper than can be handled |
| `QCBOR_ERR_STRING_TOO_LONG`               | Encountered a string longer than size_t can hold less 4 bytes |
| `QCBOR_ERR_TOO_MANY_TAGS`                 | Tag nesting deeper than limit, typically 4 |
| __Configuration errors__  ||
| `QCBOR_ERR_NO_STRING_ALLOCATOR`        | Encountered indefinite-length string with no allocator configured |
| `QCBOR_ERR_MAP_LABEL_TYPE`             | A map label that is not a string on an integer |
| `QCBOR_ERR_HALF_PRECISION_DISABLED`    | Half-precision input, but disabled in QCBOR library |
| `QCBOR_ERR_INDEF_LEN_ARRAYS_DISABLED`  | Indefinite-length input, but disabled in QCBOR library |
| `QCBOR_ERR_INDEF_LEN_STRINGS_DISABLED` | Indefinite-length input, but disabled in QCBOR library |
| `QCBOR_ERR_ALL_FLOAT_DISABLED`             | Library compiled with floating-point support turned off. |
| __Resource exhaustion errors__  ||
| `QCBOR_ERR_STRING_ALLOCATE` | The string allocator is unable to allocate more memory |

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Upstream example:**

```c
Data Item           Nesting Level
integer                     0
byte string                 0
```

Example included in the pinned source documentation; not executed here.

**Upstream example:**

```c
Data Item           Nesting Level
integer                     0
array with 2 items          0
   byte string              1
   byte string              1
integer                     0
```

Example included in the pinned source documentation; not executed here.

**Call shape [`QCBORDecode_VGetNext`](../document.lm2#L10132):**

```lm2
document\binary\qcbor\QCBORDecode_VGetNext(input_pCtx input_pDecodedItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2766)

Source: [qcbor_decode.c:2762](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2762) · [qcbor_decode.h:799](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L799) · [qcbor_decode.h:979](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_d45699224b6002f6"></a>
## `QCBORDecode_VGetNextConsume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item. |

```c
void QCBORDecode_VGetNextConsume ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

Get the next item, fully consuming it if it is a map or array.

pItem returned is the same as QCBORDecode_VGetNext(). If the
item is an array or map, the entire contents of the array or map
will be consumed leaving the cursor after the array or map.

If an array or map is being consumed by this, an error will occur
if any of the items in the array or map are in error.

If the item is a tag the contents of which is an array or map, like
a big float, `pItem` will identify it as such and the contents
will be consumed, but the validity of the tag won't be checked
other than for being well-formed.

In order to go back to decode the contents of an array or map
consumed by this, the decoder must be rewound using
QCBORDecode_Rewind().

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_VGetNextConsume`](../document.lm2#L10139):**

```lm2
document\binary\qcbor\QCBORDecode_VGetNextConsume(input_pCtx input_pDecodedItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:3203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3203)

Source: [qcbor_decode.c:3199](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3199) · [qcbor_decode.h:999](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L999) · [qcbor_decode.h:1022](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1022)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_a3fcb4a007d8fc69"></a>
## `QCBORDecode_VPeekNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item.  This is the same as QCBORDecode_VGetNext() but does not consume the data item. This only looks ahead one item. Calling it repeatedly will just return the same item over and over.  This uses about 200 bytes of stack, far more than anything else here in qcbor_decode.h because it saves a copy of most of the decode context temporarily.  This is useful for looking ahead to determine the type of a data item to know which type-specific spiffy decode function to call or decoding protocols where the types of later data items depending on type of earlier ones.  The error must be retrieved with QCBORDecode_GetError() and checked to know the peek was successful before referencing the contents of |

```c
void QCBORDecode_VPeekNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

Get the next data item without consuming it.

pDecodedItem.

Public function, see header qcbor/qcbor_decode.h file

**Native result:** `void`.

**Call shape [`QCBORDecode_VPeekNext`](../document.lm2#L10152):**

```lm2
document\binary\qcbor\QCBORDecode_VPeekNext(input_pCtx input_pDecodedItem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_decode.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2739)

Source: [qcbor_decode.c:2735](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2735) · [qcbor_decode.h:1025](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1025) · [qcbor_decode.h:1049](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1049)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_a616d2201b55f6ca"></a>
## `QCBOREncode_AddB64Text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64Text ( QCBOREncodeContext * pCtx , UsefulBufC B64Text )
```

Use QCBOREncode_AddTB64Text() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64Text`](../document.lm2#L10968):**

```lm2
document\binary\qcbor\QCBOREncode_AddB64Text(input_pCtx input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3750)

Source: [qcbor_encode.h:2422](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2422) · [qcbor_encode.h:2424](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2424)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddB64Text](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2424)


<a id="method-capi_7ba1112261d1cc6d"></a>
## `QCBOREncode_AddB64TextToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64TextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC B64Text )
```

Use QCBOREncode_AddTB64TextToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64TextToMap`](../document.lm2#L11263):**

```lm2
document\binary\qcbor\QCBOREncode_AddB64TextToMap(input_pCtx input_szLabel input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3756)

Source: [qcbor_encode.h:2426](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2426) · [qcbor_encode.h:2428](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2428)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddB64TextToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2428)


<a id="method-capi_3b823661a0dadfe3"></a>
## `QCBOREncode_AddB64TextToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64TextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC B64Text )
```

Use QCBOREncode_AddTB64TextToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64TextToMapN`](../document.lm2#L12172):**

```lm2
document\binary\qcbor\QCBOREncode_AddB64TextToMapN(input_pCtx input_nLabel input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3764)

Source: [qcbor_encode.h:2430](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2430) · [qcbor_encode.h:2432](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddB64TextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2432)


<a id="method-capi_64240c88dd3bdd07"></a>
## `QCBOREncode_AddB64URLText`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64URLText ( QCBOREncodeContext * pCtx , UsefulBufC B64Text )
```

Use QCBOREncode_AddTB64URLText() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64URLText`](../document.lm2#L10975):**

```lm2
document\binary\qcbor\QCBOREncode_AddB64URLText(input_pCtx input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3805)

Source: [qcbor_encode.h:2434](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2434) · [qcbor_encode.h:2436](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2436)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddB64URLText](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2436)


<a id="method-capi_121a34921b0888d9"></a>
## `QCBOREncode_AddB64URLTextToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64URLTextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC B64Text )
```

Use QCBOREncode_AddTB64URLTextToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64URLTextToMap`](../document.lm2#L11271):**

```lm2
document\binary\qcbor\QCBOREncode_AddB64URLTextToMap(input_pCtx input_szLabel input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3811)

Source: [qcbor_encode.h:2438](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2438) · [qcbor_encode.h:2440](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2440)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddB64URLTextToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2440)


<a id="method-capi_1c1b9df43a2c9bf8"></a>
## `QCBOREncode_AddB64URLTextToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64URLTextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC B64Text )
```

Use QCBOREncode_AddTB64URLTextToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64URLTextToMapN`](../document.lm2#L12180):**

```lm2
document\binary\qcbor\QCBOREncode_AddB64URLTextToMapN(input_pCtx input_nLabel input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3822)

Source: [qcbor_encode.h:2444](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2444) · [qcbor_encode.h:2446](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddB64URLTextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2446)


<a id="method-capi_8c3310b3d1c98fb6"></a>
## `QCBOREncode_AddBigFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloat ( QCBOREncodeContext * pCtx , int64_t nMantissa , int64_t nBase2Exponent )
```

Use QCBOREncode_AddTBigFloat() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloat`](../document.lm2#L12449):**

```lm2
document\binary\qcbor\QCBOREncode_AddBigFloat(input_pCtx input_nMantissa input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3527)

Source: [qcbor_encode.h:2366](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2366) · [qcbor_encode.h:2368](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2368)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBigFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2368)


<a id="method-capi_8db36298ed9b31f1"></a>
## `QCBOREncode_AddBigFloatBigNum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloatBigNum ( QCBOREncodeContext * pCtx , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

Use QCBOREncode_AddTBigFloatBigNum() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatBigNum`](../document.lm2#L11131):**

```lm2
document\binary\qcbor\QCBOREncode_AddBigFloatBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3620)

Source: [qcbor_encode.h:2386](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2386) · [qcbor_encode.h:2388](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2388)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBigFloatBigNum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2388)


<a id="method-capi_37ca9dadc56ab263"></a>
## `QCBOREncode_AddBigFloatBigNumToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloatBigNumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

Use QCBOREncode_AddTBigFloatBigNumToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatBigNumToMap`](../document.lm2#L11441):**

```lm2
document\binary\qcbor\QCBOREncode_AddBigFloatBigNumToMap(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3632)

Source: [qcbor_encode.h:2393](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2393) · [qcbor_encode.h:2395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2395)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBigFloatBigNumToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2395)


<a id="method-capi_8cc94a0cb03f6ac6"></a>
## `QCBOREncode_AddBigFloatBigNumToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloatBigNumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

Use QCBOREncode_AddTBigFloatBigNumToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatBigNumToMapN`](../document.lm2#L12326):**

```lm2
document\binary\qcbor\QCBOREncode_AddBigFloatBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3647)

Source: [qcbor_encode.h:2401](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2401) · [qcbor_encode.h:2403](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBigFloatBigNumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2403)


<a id="method-capi_27d3ed680c38701d"></a>
## `QCBOREncode_AddBigFloatToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloatToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nMantissa , int64_t nBase2Exponent )
```

Use QCBOREncode_AddTBigFloatToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatToMap`](../document.lm2#L11633):**

```lm2
document\binary\qcbor\QCBOREncode_AddBigFloatToMap(input_pCtx input_szLabel input_nMantissa input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3538)

Source: [qcbor_encode.h:2372](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2372) · [qcbor_encode.h:2374](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2374)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBigFloatToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2374)


<a id="method-capi_2ddc351002304c94"></a>
## `QCBOREncode_AddBigFloatToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloatToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nMantissa , int64_t nBase2Exponent )
```

Use QCBOREncode_AddTBigFloatToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatToMapN`](../document.lm2#L12480):**

```lm2
document\binary\qcbor\QCBOREncode_AddBigFloatToMapN(input_pCtx input_nLabel input_nMantissa input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3551)

Source: [qcbor_encode.h:2379](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2379) · [qcbor_encode.h:2381](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBigFloatToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2381)


<a id="method-capi_b3c4a47ced47db59"></a>
## `QCBOREncode_AddBinaryUUID`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBinaryUUID ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

Use QCBOREncode_AddTBinaryUUID() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBinaryUUID`](../document.lm2#L11004):**

```lm2
document\binary\qcbor\QCBOREncode_AddBinaryUUID(input_pCtx input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3149)

Source: [qcbor_encode.h:2280](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2280) · [qcbor_encode.h:2282](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2282)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBinaryUUID](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2282)


<a id="method-capi_f96b159b6b25f8b2"></a>
## `QCBOREncode_AddBinaryUUIDToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBinaryUUIDToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

Use QCBOREncode_AddTBinaryUUIDToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBinaryUUIDToMap`](../document.lm2#L11305):**

```lm2
document\binary\qcbor\QCBOREncode_AddBinaryUUIDToMap(input_pCtx input_szLabel input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3155)

Source: [qcbor_encode.h:2284](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2284) · [qcbor_encode.h:2286](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2286)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBinaryUUIDToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2286)


<a id="method-capi_fdfa761053be03b3"></a>
## `QCBOREncode_AddBinaryUUIDToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBinaryUUIDToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Bytes )
```

Use QCBOREncode_AddTBinaryUUIDToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBinaryUUIDToMapN`](../document.lm2#L12214):**

```lm2
document\binary\qcbor\QCBOREncode_AddBinaryUUIDToMapN(input_pCtx input_nLabel input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3163)

Source: [qcbor_encode.h:2288](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2288) · [qcbor_encode.h:2290](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2290)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBinaryUUIDToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2290)


<a id="method-capi_8163573b9a7410f4"></a>
## `QCBOREncode_AddBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the Boolean to. |
| `b` | `native_bool` | [in] true or false from @c <stdbool.h>.  Adds a Boolean value as CBOR major type 7.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddBool ( QCBOREncodeContext * pCtx , bool b )
```

Add a standard Boolean.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBool`](../document.lm2#L12755):**

```lm2
document\binary\qcbor\QCBOREncode_AddBool(input_pCtx input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4068)

Source: [qcbor_encode.h:1540](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1540) · [qcbor_encode.h:1551](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1551)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBool](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1551)


<a id="method-capi_0ed7036221e72333"></a>
## `QCBOREncode_AddBoolToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `b` | `native_bool` | Boolean value to add to the CBOR encoding. † |

```c
static void QCBOREncode_AddBoolToMap ( QCBOREncodeContext * pCtx , const char * szLabel , bool b )
```

Use QCBOREncode_AddBoolToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBoolToMap`](../document.lm2#L11647):**

```lm2
document\binary\qcbor\QCBOREncode_AddBoolToMap(input_pCtx input_szLabel input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4085)

Source: [qcbor_encode.h:2498](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2498) · [qcbor_encode.h:2500](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2500)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBoolToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2500)


<a id="method-capi_5a9877ad6416b160"></a>
## `QCBOREncode_AddBoolToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `b` | `native_bool` | Boolean value to add to the CBOR encoding. † |

```c
static void QCBOREncode_AddBoolToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , bool b )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBoolToMapN`](../document.lm2#L12493):**

```lm2
document\binary\qcbor\QCBOREncode_AddBoolToMapN(input_pCtx input_nLabel input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4091)

Source: [qcbor_encode.h:1557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1557)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBoolToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1557)


<a id="method-capi_0053932039d23dda"></a>
## `QCBOREncode_AddBoolToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `b` | `native_bool` | Boolean value to add to the CBOR encoding. † |

```c
static void QCBOREncode_AddBoolToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , bool b )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBoolToMapSZ`](../document.lm2#L11654):**

```lm2
document\binary\qcbor\QCBOREncode_AddBoolToMapSZ(input_pCtx input_szLabel input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4078)

Source: [qcbor_encode.h:1554](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1554)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBoolToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1554)


<a id="method-capi_123eb2a2fe9749e8"></a>
## `QCBOREncode_AddBytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the bytes to. |
| `Bytes` | `UsefulBufC` | [in] Pointer and length of the input data.  Simply adds the bytes to the encoded output as CBOR major type 2.  If called with `Bytes.len` equal to 0, an empty string will be added. When `Bytes.len` is 0, `Bytes.ptr` may be `NULL.`  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddBytes ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

Add a byte string to the encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytes`](../document.lm2#L11013):**

```lm2
document\binary\qcbor\QCBOREncode_AddBytes(input_pCtx input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3042)

Source: [qcbor_encode.h:868](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L868) · [qcbor_encode.h:882](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L882)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L882)


<a id="method-capi_da18987150e50bfc"></a>
## `QCBOREncode_AddBytesLenOnly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The context to initialize. |
| `Bytes` | `UsefulBufC` | [in] Pointer and length of the input data.  This will be removed in QCBOR 2.0. It was never a public function.  This is the same as QCBOREncode_AddBytes() except it only adds the CBOR encoding for the type and the length. It doesn't actually add the bytes. You can't actually produce correct CBOR with this and the rest of this API. It is only used for a special case where the valid CBOR is created manually by putting this type and length in and then adding the actual bytes. In particular, when only a hash of the encoded CBOR is needed, where the type and header are hashed separately and then the bytes is hashed. This makes it possible to implement COSE Sign1 with only one copy of the payload in the output buffer, rather than two, roughly cutting memory use in half.  This is only used for this odd case, but this is a supported tested function for QCBOR 1.0.  See also QCBOREncode_EncodeHead(). |

```c
static void QCBOREncode_AddBytesLenOnly ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

Semi-private method to add only the type and length of a byte string.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesLenOnly`](../document.lm2#L11028):**

```lm2
document\binary\qcbor\QCBOREncode_AddBytesLenOnly(input_pCtx input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3092)

Source: [qcbor_encode.h:2637](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2637) · [qcbor_encode.h:2662](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2662)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBytesLenOnly](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2662)


<a id="method-capi_8da220cfb562480a"></a>
## `QCBOREncode_AddBytesLenOnlyToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBytesLenOnlyToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesLenOnlyToMap`](../document.lm2#L11312):**

```lm2
document\binary\qcbor\QCBOREncode_AddBytesLenOnlyToMap(input_pCtx input_szLabel input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3099)

Source: [qcbor_encode.h:2666](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2666)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBytesLenOnlyToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2666)


<a id="method-capi_b2b48ccfc2b1282e"></a>
## `QCBOREncode_AddBytesLenOnlyToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBytesLenOnlyToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesLenOnlyToMapN`](../document.lm2#L12221):**

```lm2
document\binary\qcbor\QCBOREncode_AddBytesLenOnlyToMapN(input_pCtx input_nLabel input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3108)

Source: [qcbor_encode.h:2671](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2671)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBytesLenOnlyToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2671)


<a id="method-capi_b183e9e1084f0b3a"></a>
## `QCBOREncode_AddBytesToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBytesToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

Use QCBOREncode_AddBytesToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesToMap`](../document.lm2#L11320):**

```lm2
document\binary\qcbor\QCBOREncode_AddBytesToMap(input_pCtx input_szLabel input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3058)

Source: [qcbor_encode.h:2276](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2276) · [qcbor_encode.h:2278](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2278)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBytesToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2278)


<a id="method-capi_719be8c075a64963"></a>
## `QCBOREncode_AddBytesToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBytesToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesToMapN`](../document.lm2#L12228):**

```lm2
document\binary\qcbor\QCBOREncode_AddBytesToMapN(input_pCtx input_nLabel input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3064)

Source: [qcbor_encode.h:888](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L888)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBytesToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L888)


<a id="method-capi_f436095f1c2aca57"></a>
## `QCBOREncode_AddBytesToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBytesToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesToMapSZ`](../document.lm2#L11327):**

```lm2
document\binary\qcbor\QCBOREncode_AddBytesToMapSZ(input_pCtx input_szLabel input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3049)

Source: [qcbor_encode.h:885](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L885)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddBytesToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L885)


<a id="method-capi_e7c7fa8af9fc6ed3"></a>
## `QCBOREncode_AddDateEpoch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpoch ( QCBOREncodeContext * pCtx , int64_t nDate )
```

Use QCBOREncode_AddTDateEpoch() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateEpoch`](../document.lm2#L12085):**

```lm2
document\binary\qcbor\QCBOREncode_AddDateEpoch(input_pCtx input_nDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2984)

Source: [qcbor_encode.h:2264](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2264) · [qcbor_encode.h:2266](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2266) · [qcbor_encode.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDateEpoch](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2266)


<a id="method-capi_16382eae73da181b"></a>
## `QCBOREncode_AddDateEpochToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpochToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nDate )
```

Use QCBOREncode_AddTDateEpochToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateEpochToMap`](../document.lm2#L11582):**

```lm2
document\binary\qcbor\QCBOREncode_AddDateEpochToMap(input_pCtx input_szLabel input_nDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2991)

Source: [qcbor_encode.h:2268](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2268) · [qcbor_encode.h:2270](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2270) · [qcbor_encode.h:2268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2268)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDateEpochToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2270)


<a id="method-capi_035901e701535699"></a>
## `QCBOREncode_AddDateEpochToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpochToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nDate )
```

Use QCBOREncode_AddTDateEpochToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateEpochToMapN`](../document.lm2#L12411):**

```lm2
document\binary\qcbor\QCBOREncode_AddDateEpochToMapN(input_pCtx input_nLabel input_nDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3000)

Source: [qcbor_encode.h:2272](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2272) · [qcbor_encode.h:2274](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2274) · [qcbor_encode.h:2272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2272)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDateEpochToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2274)


<a id="method-capi_552b731ae8681f2c"></a>
## `QCBOREncode_AddDateString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szDate` | `const_char_ptr` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddDateString ( QCBOREncodeContext * pCtx , const char * szDate )
```

Use QCBOREncode_AddTDateString() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateString`](../document.lm2#L11143):**

```lm2
document\binary\qcbor\QCBOREncode_AddDateString(input_pCtx input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3972)

Source: [qcbor_encode.h:2482](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2482) · [qcbor_encode.h:2484](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2484)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDateString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2484)


<a id="method-capi_3fc331892ef1abe2"></a>
## `QCBOREncode_AddDateStringToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `szDate` | `const_char_ptr` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddDateStringToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szDate )
```

Use QCBOREncode_AddTDateStringToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateStringToMap`](../document.lm2#L11455):**

```lm2
document\binary\qcbor\QCBOREncode_AddDateStringToMap(input_pCtx input_szLabel input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3978)

Source: [qcbor_encode.h:2486](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2486) · [qcbor_encode.h:2488](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2488)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDateStringToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2488)


<a id="method-capi_0344642129de2da8"></a>
## `QCBOREncode_AddDateStringToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `szDate` | `const_char_ptr` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddDateStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , const char * szDate )
```

Use QCBOREncode_AddTDateStringToMapN instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateStringToMapN`](../document.lm2#L12340):**

```lm2
document\binary\qcbor\QCBOREncode_AddDateStringToMapN(input_pCtx input_nLabel input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3986)

Source: [qcbor_encode.h:2492](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2492) · [qcbor_encode.h:2494](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDateStringToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2494)


<a id="method-capi_de03b68b2e90f32d"></a>
## `QCBOREncode_AddDecimalFraction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFraction ( QCBOREncodeContext * pCtx , int64_t nMantissa , int64_t nBase10Exponent )
```

Use QCBOREncode_AddTDecimalFraction() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFraction`](../document.lm2#L12436):**

```lm2
document\binary\qcbor\QCBOREncode_AddDecimalFraction(input_pCtx input_nMantissa input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3346)

Source: [qcbor_encode.h:2323](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2323) · [qcbor_encode.h:2325](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2325)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDecimalFraction](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2325)


<a id="method-capi_67abd936248ab31a"></a>
## `QCBOREncode_AddDecimalFractionBigNum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFractionBigNum ( QCBOREncodeContext * pCtx , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

Use QCBOREncode_AddTDecimalFractionBigNum() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionBigNum`](../document.lm2#L11116):**

```lm2
document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3438)

Source: [qcbor_encode.h:2343](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2343) · [qcbor_encode.h:2345](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2345)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDecimalFractionBigNum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2345)


<a id="method-capi_3ce5209b9d31312a"></a>
## `QCBOREncode_AddDecimalFractionBigNumToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFractionBigNumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

Use QCBOREncode_AddTDecimalFractionBigNumToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionBigNumToMapN`](../document.lm2#L12309):**

```lm2
document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3466)

Source: [qcbor_encode.h:2358](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2358) · [qcbor_encode.h:2360](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDecimalFractionBigNumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2360)


<a id="method-capi_44f8bfbd2287a318"></a>
## `QCBOREncode_AddDecimalFractionBigNumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFractionBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

Use QCBOREncode_AddTDecimalFractionBigNumToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../document.lm2#L11424):**

```lm2
document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3451)

Source: [qcbor_encode.h:2350](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2350) · [qcbor_encode.h:2352](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2352)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDecimalFractionBigNumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2352)


<a id="method-capi_7a7cb70cfd82e704"></a>
## `QCBOREncode_AddDecimalFractionToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFractionToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nMantissa , int64_t nBase10Exponent )
```

Use QCBOREncode_AddTDecimalFractionToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionToMap`](../document.lm2#L11618):**

```lm2
document\binary\qcbor\QCBOREncode_AddDecimalFractionToMap(input_pCtx input_szLabel input_nMantissa input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3357)

Source: [qcbor_encode.h:2329](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2329) · [qcbor_encode.h:2331](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2331)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDecimalFractionToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2331)


<a id="method-capi_b0ed83355d8a7fbf"></a>
## `QCBOREncode_AddDecimalFractionToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFractionToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nMantissa , int64_t nBase10Exponent )
```

Use QCBOREncode_AddTDecimalFractionToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionToMapN`](../document.lm2#L12465):**

```lm2
document\binary\qcbor\QCBOREncode_AddDecimalFractionToMapN(input_pCtx input_nLabel input_nMantissa input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3370)

Source: [qcbor_encode.h:2336](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2336) · [qcbor_encode.h:2338](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2338)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDecimalFractionToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2338)


<a id="method-capi_22e9f0f1c56f8760"></a>
## `QCBOREncode_AddDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the double to. |
| `dNum` | `double` | [in] The double-precision number to add.  This encodes and outputs a double-precision floating-point number. CBOR major type 7 is used.  This implements preferred serialization, selectively encoding the double-precision floating-point number as either double-precision, single-precision or half-precision. Infinity, NaN and zero are always encoded as half-precision. If no precision will be lost in the conversion to half-precision, then it will be converted and encoded. If not and no precision will be lost in conversion to single-precision, then it will be converted and encoded. If not, then no conversion is performed, and it encoded as a double-precision.  Half-precision floating-point numbers take up two bytes, half that of single-precision, one quarter of double-precision. Preferred serialization can therefore reduce message size down to one quarter of the original if most of the values are zero, infinity or NaN.  When decoded, QCBOR returns these values as double-precision even if they were encoded as single or half-precision.  It is possible to disable preferred serialization when compiling QCBOR. In that case, this operates the same as QCBOREncode_AddDoubleNoPreferred().  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddDoubleNoPreferred(), QCBOREncode_AddFloat() and QCBOREncode_AddFloatNoPreferred() and `Floating`-Point. |

```c
static void QCBOREncode_AddDouble ( QCBOREncodeContext * pCtx , double dNum )
```

Add a double-precision floating-point number to the encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDouble`](../document.lm2#L12040):**

```lm2
document\binary\qcbor\QCBOREncode_AddDouble(input_pCtx input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2831)

Source: [qcbor_encode.h:630](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L630) · [qcbor_encode.h:667](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L667)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L667)


<a id="method-capi_44f541a9cdb257ab"></a>
## `QCBOREncode_AddDoubleNoPreferred`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the double to. |
| `dNum` | `double` | [in] The double-precision number to add.  This always outputs the number as a 64-bit double-precision. Preferred serialization is not used.  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddDouble(), QCBOREncode_AddFloat(), and QCBOREncode_AddFloatNoPreferred() and `Floating`-Point. |

```c
static void QCBOREncode_AddDoubleNoPreferred ( QCBOREncodeContext * pCtx , double dNum )
```

Add a double-precision floating-point number without preferred encoding.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleNoPreferred`](../document.lm2#L12049):**

```lm2
document\binary\qcbor\QCBOREncode_AddDoubleNoPreferred(input_pCtx input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2814)

Source: [qcbor_encode.h:699](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L699) · [qcbor_encode.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L714)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDoubleNoPreferred](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L714)


<a id="method-capi_a50fb9c72b6b14b7"></a>
## `QCBOREncode_AddDoubleNoPreferredToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleNoPreferredToMap ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

Use QCBOREncode_AddDoubleNoPreferredToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleNoPreferredToMap`](../document.lm2#L11510):**

```lm2
document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMap(input_pCtx input_szLabel input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2909)

Source: [qcbor_encode.h:2255](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2255) · [qcbor_encode.h:2257](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2257) · [qcbor_encode.h:2255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2255)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDoubleNoPreferredToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2257)


<a id="method-capi_e7c6824ddc443109"></a>
## `QCBOREncode_AddDoubleNoPreferredToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleNoPreferredToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleNoPreferredToMapN`](../document.lm2#L12365):**

```lm2
document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapN(input_pCtx input_nLabel input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2915)

Source: [qcbor_encode.h:720](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L720)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDoubleNoPreferredToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L720)


<a id="method-capi_01747b87feefaf81"></a>
## `QCBOREncode_AddDoubleNoPreferredToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleNoPreferredToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleNoPreferredToMapSZ`](../document.lm2#L11517):**

```lm2
document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapSZ(input_pCtx input_szLabel input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2900)

Source: [qcbor_encode.h:717](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L717)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDoubleNoPreferredToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L717)


<a id="method-capi_ad97eb14f1dd8dfc"></a>
## `QCBOREncode_AddDoubleToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleToMap ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

Use QCBOREncode_AddDoubleToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleToMap`](../document.lm2#L11525):**

```lm2
document\binary\qcbor\QCBOREncode_AddDoubleToMap(input_pCtx input_szLabel input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2850)

Source: [qcbor_encode.h:2247](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2247) · [qcbor_encode.h:2249](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2249) · [qcbor_encode.h:2247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2247)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDoubleToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2249)


<a id="method-capi_df866b18f70bbfd8"></a>
## `QCBOREncode_AddDoubleToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleToMapN`](../document.lm2#L12372):**

```lm2
document\binary\qcbor\QCBOREncode_AddDoubleToMapN(input_pCtx input_nLabel input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2856)

Source: [qcbor_encode.h:673](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L673)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDoubleToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L673)


<a id="method-capi_de62b74a3fea9251"></a>
## `QCBOREncode_AddDoubleToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleToMapSZ`](../document.lm2#L11532):**

```lm2
document\binary\qcbor\QCBOREncode_AddDoubleToMapSZ(input_pCtx input_szLabel input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2841)

Source: [qcbor_encode.h:670](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L670)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddDoubleToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L670)


<a id="method-capi_975fb575b95f18af"></a>
## `QCBOREncode_AddEncoded`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the already-encode CBOR to. |
| `Encoded` | `UsefulBufC` | [in] The already-encoded CBOR to add to the context.  The encoded CBOR being added must be fully conforming CBOR. It must be complete with no arrays or maps that are incomplete. it is OK for the raw CBOR added here to have indefinite lengths.  The raw CBOR added here is not checked in anyway. If it is not conforming or has open arrays or such, the final encoded CBOR will probably be wrong or not what was intended.  If the encoded CBOR being added here contains multiple items, they must be enclosed in a map or array. At the top level the raw CBOR must be a single data item. |

```c
void QCBOREncode_AddEncoded ( QCBOREncodeContext * pCtx , UsefulBufC Encoded )
```

Add some already-encoded CBOR bytes.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddEncoded`](../document.lm2#L11044):**

```lm2
document\binary\qcbor\QCBOREncode_AddEncoded(input_pCtx input_Encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-635)

Source: [qcbor_encode.h:1948](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1948) · [qcbor_encode.h:1967](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1967)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddEncoded](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1967)


<a id="method-capi_2a8f5b6a50d16cbb"></a>
## `QCBOREncode_AddEncodedToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Encoded` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddEncodedToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Encoded )
```

Use QCBOREncode_AddEncodedToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddEncodedToMap`](../document.lm2#L11340):**

```lm2
document\binary\qcbor\QCBOREncode_AddEncodedToMap(input_pCtx input_szLabel input_Encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4334)

Source: [qcbor_encode.h:2538](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2538) · [qcbor_encode.h:2540](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2540)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddEncodedToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2540)


<a id="method-capi_90cfce567cc18a69"></a>
## `QCBOREncode_AddEncodedToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Encoded` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddEncodedToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Encoded )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddEncodedToMapN`](../document.lm2#L12240):**

```lm2
document\binary\qcbor\QCBOREncode_AddEncodedToMapN(input_pCtx input_nLabel input_Encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4340)

Source: [qcbor_encode.h:1973](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1973)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddEncodedToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1973)


<a id="method-capi_164ad9d8effa5cb0"></a>
## `QCBOREncode_AddEncodedToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Encoded` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddEncodedToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Encoded )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddEncodedToMapSZ`](../document.lm2#L11347):**

```lm2
document\binary\qcbor\QCBOREncode_AddEncodedToMapSZ(input_pCtx input_szLabel input_Encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4325)

Source: [qcbor_encode.h:1970](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1970)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddEncodedToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1970)


<a id="method-capi_599b14a0d22fed9c"></a>
## `QCBOREncode_AddFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the single to. |
| `fNum` | `float` | [in] The single-precision number to add.  This is identical to QCBOREncode_AddDouble() except the input is single-precision. The preferred serialization output will be either single-precision or half-precision.  See also QCBOREncode_AddDouble(), QCBOREncode_AddDoubleNoPreferred(), and QCBOREncode_AddFloatNoPreferred() and `Floating`-Point. |

```c
static void QCBOREncode_AddFloat ( QCBOREncodeContext * pCtx , float fNum )
```

Add a single-precision floating-point number to the encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloat`](../document.lm2#L12064):**

```lm2
document\binary\qcbor\QCBOREncode_AddFloat(input_pCtx input_fNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2866)

Source: [qcbor_encode.h:676](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L676) · [qcbor_encode.h:690](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L690)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L690)


<a id="method-capi_f8379f8076741be0"></a>
## `QCBOREncode_AddFloatNoPreferred`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the double to. |
| `fNum` | `float` | [in] The single-precision number to add.  This always outputs the number as a 32-bit single-precision. Preferred serialization is not used.  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddDouble(), QCBOREncode_AddFloat(), and QCBOREncode_AddDoubleNoPreferred() and `Floating`-Point. |

```c
static void QCBOREncode_AddFloatNoPreferred ( QCBOREncodeContext * pCtx , float fNum )
```

Add a single-precision floating-point number without preferred encoding.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatNoPreferred`](../document.lm2#L12073):**

```lm2
document\binary\qcbor\QCBOREncode_AddFloatNoPreferred(input_pCtx input_fNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2822)

Source: [qcbor_encode.h:723](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L723) · [qcbor_encode.h:738](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L738)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddFloatNoPreferred](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L738)


<a id="method-capi_93aa7cc12143f2de"></a>
## `QCBOREncode_AddFloatNoPreferredToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatNoPreferredToMap ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

Use QCBOREncode_AddFloatNoPreferredToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatNoPreferredToMap`](../document.lm2#L11546):**

```lm2
document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMap(input_pCtx input_szLabel input_fNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2933)

Source: [qcbor_encode.h:2259](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2259) · [qcbor_encode.h:2261](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2261) · [qcbor_encode.h:2259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2259)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddFloatNoPreferredToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2261)


<a id="method-capi_51e6c154aa3ab369"></a>
## `QCBOREncode_AddFloatNoPreferredToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatNoPreferredToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatNoPreferredToMapN`](../document.lm2#L12397):**

```lm2
document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapN(input_pCtx input_nLabel input_fNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2939)

Source: [qcbor_encode.h:744](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L744)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddFloatNoPreferredToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L744)


<a id="method-capi_a95d01768ccc2e78"></a>
## `QCBOREncode_AddFloatNoPreferredToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatNoPreferredToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatNoPreferredToMapSZ`](../document.lm2#L11553):**

```lm2
document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapSZ(input_pCtx input_szLabel input_fNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2924)

Source: [qcbor_encode.h:741](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L741)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddFloatNoPreferredToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L741)


<a id="method-capi_19607bfd5af0e6f4"></a>
## `QCBOREncode_AddFloatToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatToMap ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

Use QCBOREncode_AddFloatToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatToMap`](../document.lm2#L11561):**

```lm2
document\binary\qcbor\QCBOREncode_AddFloatToMap(input_pCtx input_szLabel input_fNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2885)

Source: [qcbor_encode.h:2251](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2251) · [qcbor_encode.h:2253](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2253) · [qcbor_encode.h:2251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddFloatToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2253)


<a id="method-capi_3502ecff52828ed9"></a>
## `QCBOREncode_AddFloatToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `dNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , float dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatToMapN`](../document.lm2#L12385):**

```lm2
document\binary\qcbor\QCBOREncode_AddFloatToMapN(input_pCtx input_nLabel input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2891)

Source: [qcbor_encode.h:696](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L696)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddFloatToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L696)


<a id="method-capi_344730ac5fbda747"></a>
## `QCBOREncode_AddFloatToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatToMapSZ`](../document.lm2#L11568):**

```lm2
document\binary\qcbor\QCBOREncode_AddFloatToMapSZ(input_pCtx input_szLabel input_fNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2876)

Source: [qcbor_encode.h:693](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L693)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddFloatToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L693)


<a id="method-capi_7d4a38de93f55aba"></a>
## `QCBOREncode_AddInt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the integer to. |
| `nNum` | `int64_t` | [in] The integer to add.  The integer will be encoded and added to the CBOR output.  This function figures out the size and the sign and encodes in the correct minimal CBOR. Specifically, it will select CBOR major type 0 or 1 based on sign and will encode to 1, 2, 4 or 8 bytes depending on the value of the integer. Values less than 24 effectively encode to one byte because they are encoded in with the CBOR major type.  This is a neat and efficient characteristic of CBOR that can be taken advantage of when designing CBOR-based protocols. If integers like tags can be kept between -23 and 23 they will be encoded in one byte including the major type.  If you pass a smaller integer, like `int16_t` or a small value, like 100, the encoding will still be CBOR's most compact that can represent the value.  For example, CBOR always encodes the value 0 as one byte, 0x00. The representation as 0x00 includes identification of the type as an integer too as the major type for an integer is 0. See [RFC 8949 Appendix A] (https://www.rfc-editor.org/rfc/rfc8949.html#section-appendix.a) for more examples of CBOR encoding. This compact encoding is preferred serialization CBOR as per [RFC 8949 section 4.1] (https://www.rfc-editor.org/rfc/rfc8949.html#section-4.1)  There are no functions to add `int16_t` or `int32_t` because they are not necessary because this always encodes to the smallest number of bytes based on the value.  If the encoding context is in an error state, this will do nothing. If an error occurs when adding this integer, the internal error flag will be set, and the error will be returned when QCBOREncode_Finish() is called.  See also QCBOREncode_AddUInt64(). |

```c
void QCBOREncode_AddInt64 ( QCBOREncodeContext * pCtx , int64_t nNum )
```

Add a signed 64-bit integer to the encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddInt64`](../document.lm2#L12158):**

```lm2
document\binary\qcbor\QCBOREncode_AddInt64(input_pCtx input_nNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-585)

Source: [qcbor_encode.h:489](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L489) · [qcbor_encode.h:530](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddInt64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L530)


<a id="method-capi_780cfb63070e7bf0"></a>
## `QCBOREncode_AddInt64ToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `nNum` | `int64_t` | Signed integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddInt64ToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nNum )
```

Use QCBOREncode_AddInt64ToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddInt64ToMap`](../document.lm2#L11595):**

```lm2
document\binary\qcbor\QCBOREncode_AddInt64ToMap(input_pCtx input_szLabel input_nNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2693)

Source: [qcbor_encode.h:2230](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2230) · [qcbor_encode.h:2232](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2232) · [qcbor_encode.h:2230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2230)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddInt64ToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2232)


<a id="method-capi_13ef46b2b70f4cf4"></a>
## `QCBOREncode_AddInt64ToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `nNum` | `int64_t` | Signed integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddInt64ToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddInt64ToMapN`](../document.lm2#L12423):**

```lm2
document\binary\qcbor\QCBOREncode_AddInt64ToMapN(input_pCtx input_nLabel input_nNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2699)

Source: [qcbor_encode.h:536](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L536)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddInt64ToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L536)


<a id="method-capi_1557746cbd4a3ba4"></a>
## `QCBOREncode_AddInt64ToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `nNum` | `int64_t` | Signed integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddInt64ToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddInt64ToMapSZ`](../document.lm2#L11602):**

```lm2
document\binary\qcbor\QCBOREncode_AddInt64ToMapSZ(input_pCtx input_szLabel input_nNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2684)

Source: [qcbor_encode.h:533](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L533)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddInt64ToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L533)


<a id="method-capi_2825120695121111"></a>
## `QCBOREncode_AddMIMEData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddMIMEData ( QCBOREncodeContext * pCtx , UsefulBufC MIMEData )
```

Use QCBOREncode_AddTMIMEData() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddMIMEData`](../document.lm2#L11055):**

```lm2
document\binary\qcbor\QCBOREncode_AddMIMEData(input_pCtx input_MIMEData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3918)

Source: [qcbor_encode.h:2466](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2466) · [qcbor_encode.h:2468](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2468)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddMIMEData](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2468)


<a id="method-capi_6f8cc28fcd3defb0"></a>
## `QCBOREncode_AddMIMEDataToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddMIMEDataToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC MIMEData )
```

Use QCBOREncode_AddTMIMEDataToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddMIMEDataToMap`](../document.lm2#L11360):**

```lm2
document\binary\qcbor\QCBOREncode_AddMIMEDataToMap(input_pCtx input_szLabel input_MIMEData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3924)

Source: [qcbor_encode.h:2470](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2470) · [qcbor_encode.h:2472](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddMIMEDataToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2472)


<a id="method-capi_fb5a5f99edd33a09"></a>
## `QCBOREncode_AddMIMEDataToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddMIMEDataToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC MIMEData )
```

Use QCBOREncode_AddTMIMEDataToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddMIMEDataToMapN`](../document.lm2#L12253):**

```lm2
document\binary\qcbor\QCBOREncode_AddMIMEDataToMapN(input_pCtx input_nLabel input_MIMEData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3932)

Source: [qcbor_encode.h:2476](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2476) · [qcbor_encode.h:2478](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2478)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddMIMEDataToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2478)


<a id="method-capi_50773885ba193c4d"></a>
## `QCBOREncode_AddNULL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the NULL to.  Adds the NULL value as CBOR major type 7.  This NULL doesn't have any special meaning in CBOR such as a terminating value for a string or an empty value.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddNULL ( QCBOREncodeContext * pCtx )
```

Add a NULL to the encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNULL`](../document.lm2#L13917):**

```lm2
document\binary\qcbor\QCBOREncode_AddNULL(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4099)

Source: [qcbor_encode.h:1560](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1560) · [qcbor_encode.h:1573](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1573)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddNULL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1573)


<a id="method-capi_7b0023d2366f2dfa"></a>
## `QCBOREncode_AddNULLToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddNULLToMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

Use QCBOREncode_AddNULLToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNULLToMap`](../document.lm2#L11154):**

```lm2
document\binary\qcbor\QCBOREncode_AddNULLToMap(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4112)

Source: [qcbor_encode.h:2502](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2502) · [qcbor_encode.h:2504](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2504)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddNULLToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2504)


<a id="method-capi_c981bce2b549e8e1"></a>
## `QCBOREncode_AddNULLToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddNULLToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNULLToMapN`](../document.lm2#L12095):**

```lm2
document\binary\qcbor\QCBOREncode_AddNULLToMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4118)

Source: [qcbor_encode.h:1579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1579)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddNULLToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1579)


<a id="method-capi_2899ce3d63222ee0"></a>
## `QCBOREncode_AddNULLToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddNULLToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNULLToMapSZ`](../document.lm2#L11160):**

```lm2
document\binary\qcbor\QCBOREncode_AddNULLToMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4105)

Source: [qcbor_encode.h:1576](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1576)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddNULLToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1576)


<a id="method-capi_3ae51b14838e83af"></a>
## `QCBOREncode_AddNegativeBignum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddNegativeBignum ( QCBOREncodeContext * pCtx , UsefulBufC BigNumber )
```

Use QCBOREncode_AddTNegativeBignum() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNegativeBignum`](../document.lm2#L10986):**

```lm2
document\binary\qcbor\QCBOREncode_AddNegativeBignum(input_pCtx input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3266)

Source: [qcbor_encode.h:2308](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2308) · [qcbor_encode.h:2310](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddNegativeBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2310)


<a id="method-capi_4b2b1b01655d335a"></a>
## `QCBOREncode_AddNegativeBignumToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddNegativeBignumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC BigNumber )
```

Use QCBOREncode_AddTNegativeBignumToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNegativeBignumToMap`](../document.lm2#L11284):**

```lm2
document\binary\qcbor\QCBOREncode_AddNegativeBignumToMap(input_pCtx input_szLabel input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3272)

Source: [qcbor_encode.h:2312](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2312) · [qcbor_encode.h:2314](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2314)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddNegativeBignumToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2314)


<a id="method-capi_e11bb083eaaca0cf"></a>
## `QCBOREncode_AddNegativeBignumToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddNegativeBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC BigNumber )
```

Use QCBOREncode_AddTNegativeBignumToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNegativeBignumToMapN`](../document.lm2#L12193):**

```lm2
document\binary\qcbor\QCBOREncode_AddNegativeBignumToMapN(input_pCtx input_nLabel input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3283)

Source: [qcbor_encode.h:2316](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2316) · [qcbor_encode.h:2318](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2318)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddNegativeBignumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2318)


<a id="method-capi_e9d11a8d13690ba7"></a>
## `QCBOREncode_AddPositiveBignum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddPositiveBignum ( QCBOREncodeContext * pCtx , UsefulBufC BigNumber )
```

Use QCBOREncode_AddTPositiveBignum() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddPositiveBignum`](../document.lm2#L10993):**

```lm2
document\binary\qcbor\QCBOREncode_AddPositiveBignum(input_pCtx input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3206)

Source: [qcbor_encode.h:2292](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2292) · [qcbor_encode.h:2294](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2294)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddPositiveBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2294)


<a id="method-capi_56f5c3d79d6014ae"></a>
## `QCBOREncode_AddPositiveBignumToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddPositiveBignumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC BigNumber )
```

QCBOREncode_AddTPositiveBignumToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddPositiveBignumToMap`](../document.lm2#L11292):**

```lm2
document\binary\qcbor\QCBOREncode_AddPositiveBignumToMap(input_pCtx input_szLabel input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3212)

Source: [qcbor_encode.h:2296](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2296) · [qcbor_encode.h:2298](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2298)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddPositiveBignumToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2298)


<a id="method-capi_ec2badffec5df847"></a>
## `QCBOREncode_AddPositiveBignumToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddPositiveBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC BigNumber )
```

Use QCBOREncode_AddTPositiveBignumToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddPositiveBignumToMapN`](../document.lm2#L12201):**

```lm2
document\binary\qcbor\QCBOREncode_AddPositiveBignumToMapN(input_pCtx input_nLabel input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3223)

Source: [qcbor_encode.h:2302](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2302) · [qcbor_encode.h:2304](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2304)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddPositiveBignumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2304)


<a id="method-capi_2f82fea169b5d45a"></a>
## `QCBOREncode_AddRegex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddRegex ( QCBOREncodeContext * pCtx , UsefulBufC Regex )
```

Use QCBOREncode_AddTRegex() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddRegex`](../document.lm2#L11066):**

```lm2
document\binary\qcbor\QCBOREncode_AddRegex(input_pCtx input_Regex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3863)

Source: [qcbor_encode.h:2450](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2450) · [qcbor_encode.h:2452](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2452)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddRegex](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2452)


<a id="method-capi_327e3989f317dfc0"></a>
## `QCBOREncode_AddRegexToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddRegexToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Regex )
```

Use QCBOREncode_AddTRegexToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddRegexToMap`](../document.lm2#L11373):**

```lm2
document\binary\qcbor\QCBOREncode_AddRegexToMap(input_pCtx input_szLabel input_Regex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3869)

Source: [qcbor_encode.h:2454](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2454) · [qcbor_encode.h:2456](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2456)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddRegexToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2456)


<a id="method-capi_a71ba1905f96956f"></a>
## `QCBOREncode_AddRegexToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddRegexToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Regex )
```

Use QCBOREncode_AddTRegexToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddRegexToMapN`](../document.lm2#L12266):**

```lm2
document\binary\qcbor\QCBOREncode_AddRegexToMapN(input_pCtx input_nLabel input_Regex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3877)

Source: [qcbor_encode.h:2460](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2460) · [qcbor_encode.h:2462](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2462)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddRegexToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2462)


<a id="method-capi_ae049ff88c80597f"></a>
## `QCBOREncode_AddSZString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the text to. |
| `szString` | `const_char_ptr` | [in] Null-terminated text to add.  This works the same as QCBOREncode_AddText(). |

```c
static void QCBOREncode_AddSZString ( QCBOREncodeContext * pCtx , const char * szString )
```

Add a UTF-8 text string to the encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSZString`](../document.lm2#L11249):**

```lm2
document\binary\qcbor\QCBOREncode_AddSZString(input_pCtx input_szString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2772)

Source: [qcbor_encode.h:611](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L611) · [qcbor_encode.h:620](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L620)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddSZString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L620)


<a id="method-capi_054857e7d082c95e"></a>
## `QCBOREncode_AddSZStringToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `szString` | `const_char_ptr` | NUL-terminated UTF-8 text to encode as the CBOR string value. † |

```c
static void QCBOREncode_AddSZStringToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szString )
```

Use QCBOREncode_AddSZStringToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSZStringToMap`](../document.lm2#L11468):**

```lm2
document\binary\qcbor\QCBOREncode_AddSZStringToMap(input_pCtx input_szLabel input_szString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2787)

Source: [qcbor_encode.h:2242](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2242) · [qcbor_encode.h:2244](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2244) · [qcbor_encode.h:2242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2242)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddSZStringToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2244)


<a id="method-capi_2e8210011507e0c3"></a>
## `QCBOREncode_AddSZStringToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `szString` | `const_char_ptr` | NUL-terminated UTF-8 text to encode as the CBOR string value. † |

```c
static void QCBOREncode_AddSZStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , const char * szString )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSZStringToMapN`](../document.lm2#L12352):**

```lm2
document\binary\qcbor\QCBOREncode_AddSZStringToMapN(input_pCtx input_nLabel input_szString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2793)

Source: [qcbor_encode.h:626](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddSZStringToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L626)


<a id="method-capi_65fc61bb01abb08c"></a>
## `QCBOREncode_AddSZStringToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `szString` | `const_char_ptr` | NUL-terminated UTF-8 text to encode as the CBOR string value. † |

```c
static void QCBOREncode_AddSZStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szString )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSZStringToMapSZ`](../document.lm2#L11475):**

```lm2
document\binary\qcbor\QCBOREncode_AddSZStringToMapSZ(input_pCtx input_szLabel input_szString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2778)

Source: [qcbor_encode.h:623](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L623)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddSZStringToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L623)


<a id="method-capi_11786bd6aa0f684a"></a>
## `QCBOREncode_AddSimple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encode context. |
| `uNum` | `const_uint8_t` | [in] The simple value.  QCBOREncode_AddBool(), QCBOREncode_AddUndef() and QCBOREncode_AddNull() are preferred to this for the simple values defined in RFC 8949, but this can be used for them too.  The main purpose of this is to add simple values beyond those in defined RFC 8949. Note that simple values must be registered with IANA. Those in the range of 0 to 19 must be standardized.  Those in the range of 32 to 255 do not require a standard, but must be publically specified. There is no range of values for proprietary use. See https://www.iana.org/assignments/cbor-simple-values/cbor-simple-values.xhtml |

```c
static void QCBOREncode_AddSimple ( QCBOREncodeContext * pCtx , const uint8_t uNum )
```

Add a simple value.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSimple`](../document.lm2#L11981):**

```lm2
document\binary\qcbor\QCBOREncode_AddSimple(input_pCtx input_uNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4027)

Source: [qcbor_encode.h:1606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1606) · [qcbor_encode.h:1625](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1625)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddSimple](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1625)


<a id="method-capi_32bcf6e5b214ea13"></a>
## `QCBOREncode_AddSimpleToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uSimple` | `const_uint8_t` | CBOR simple-value code to encode. † |

```c
static void QCBOREncode_AddSimpleToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const uint8_t uSimple )
```

Use QCBOREncode_AddSimpleToMapSZ instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSimpleToMap`](../document.lm2#L11489):**

```lm2
document\binary\qcbor\QCBOREncode_AddSimpleToMap(input_pCtx input_szLabel input_uSimple)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4050)

Source: [qcbor_encode.h:2510](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2510) · [qcbor_encode.h:2512](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2512) · [qcbor_encode.h:2510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddSimpleToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2512)


<a id="method-capi_bc99b056ae0b42f2"></a>
## `QCBOREncode_AddSimpleToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `const_int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uSimple` | `const_uint8_t` | CBOR simple-value code to encode. † |

```c
static void QCBOREncode_AddSimpleToMapN ( QCBOREncodeContext * pCtx , const int64_t nLabel , const uint8_t uSimple )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSimpleToMapN`](../document.lm2#L11950):**

```lm2
document\binary\qcbor\QCBOREncode_AddSimpleToMapN(input_pCtx input_nLabel input_uSimple)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4058)

Source: [qcbor_encode.h:1633](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1633)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddSimpleToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1633)


<a id="method-capi_251619d97d4d44b1"></a>
## `QCBOREncode_AddSimpleToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uSimple` | `const_uint8_t` | CBOR simple-value code to encode. † |

```c
static void QCBOREncode_AddSimpleToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , const uint8_t uSimple )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSimpleToMapSZ`](../document.lm2#L11496):**

```lm2
document\binary\qcbor\QCBOREncode_AddSimpleToMapSZ(input_pCtx input_szLabel input_uSimple)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4041)

Source: [qcbor_encode.h:1628](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1628)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddSimpleToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1628)


<a id="method-capi_9c53e670c0032226"></a>
## `QCBOREncode_AddTB64Text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the base-64 text to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `B64Text` | `UsefulBufC` | [in] Pointer and length of the base-64 encoded text.  The text content is Base64 encoded data per [RFC 4648] (https://www.rfc-editor.org/rfc/rfc4648.html).  It is output as CBOR major type 3, a text string, with tag @ref CBOR_TAG_B64 indicating the text string is Base64 encoded. |

```c
static void QCBOREncode_AddTB64Text ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC B64Text )
```

Add Base64-encoded text to encoded output.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64Text`](../document.lm2#L12985):**

```lm2
document\binary\qcbor\QCBOREncode_AddTB64Text(input_pCtx input_uTagRequirement input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3719)

Source: [qcbor_encode.h:1313](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1313) · [qcbor_encode.h:1328](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1328)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTB64Text](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1328)


<a id="method-capi_12c5ac79b6ced970"></a>
## `QCBOREncode_AddTB64TextToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddTB64TextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64TextToMapN`](../document.lm2#L12534):**

```lm2
document\binary\qcbor\QCBOREncode_AddTB64TextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3740)

Source: [qcbor_encode.h:1339](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1339)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTB64TextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1339)


<a id="method-capi_04a385c5d41c0474"></a>
## `QCBOREncode_AddTB64TextToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddTB64TextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64TextToMapSZ`](../document.lm2#L11703):**

```lm2
document\binary\qcbor\QCBOREncode_AddTB64TextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3730)

Source: [qcbor_encode.h:1333](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1333)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTB64TextToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1333)


<a id="method-capi_b4d69e1d64986e22"></a>
## `QCBOREncode_AddTB64URLText`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the base64url to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `B64Text` | `UsefulBufC` | [in] Pointer and length of the base64url encoded text.  The text content is base64URL encoded text as per [RFC 4648] (https://www.rfc-editor.org/rfc/rfc4648.html).  It is output as CBOR major type 3, a text string, with tag |

```c
static void QCBOREncode_AddTB64URLText ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC B64Text )
```

Add base64url encoded data to encoded output.

QCBOR_ENCODE_AS_BORROWED.
CBOR_TAG_B64URL indicating the text string is a Base64url
encoded.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64URLText`](../document.lm2#L12995):**

```lm2
document\binary\qcbor\QCBOREncode_AddTB64URLText(input_pCtx input_uTagRequirement input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3774)

Source: [qcbor_encode.h:1345](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1345) · [qcbor_encode.h:1361](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1361)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTB64URLText](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1361)


<a id="method-capi_f688b0cdb69025f0"></a>
## `QCBOREncode_AddTB64URLTextToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddTB64URLTextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64URLTextToMapN`](../document.lm2#L12542):**

```lm2
document\binary\qcbor\QCBOREncode_AddTB64URLTextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3795)

Source: [qcbor_encode.h:1372](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1372)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTB64URLTextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1372)


<a id="method-capi_4a268222c72eb58e"></a>
## `QCBOREncode_AddTB64URLTextToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddTB64URLTextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64URLTextToMapSZ`](../document.lm2#L11711):**

```lm2
document\binary\qcbor\QCBOREncode_AddTB64URLTextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3785)

Source: [qcbor_encode.h:1366](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1366)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTB64URLTextToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1366)


<a id="method-capi_b7ba66835d6933f7"></a>
## `QCBOREncode_AddTBigFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the bigfloat to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `nMantissa` | `int64_t` | [in] The mantissa. |
| `nBase2Exponent` | `int64_t` | [in] The exponent.  The value is `nMantissa` * 2 ^ `nBase2Exponent.`  "Bigfloats", as CBOR terms them, are similar to IEEE floating-point numbers in having a mantissa and base-2 exponent, but they are not supported by hardware or encoded the same. They explicitly use two CBOR-encoded integers to convey the mantissa and exponent, each of which can be 8, 16, 32 or 64 bits. With both the mantissa and exponent 64 bits they can express more precision and a larger range than an IEEE double floating-point number. See QCBOREncode_AddTBigFloatBigNum() for even more precision.  For example, 1.5 would be represented by a mantissa of 3 and an exponent of -1.  The exponent and mantissa have the range from `INT64_MIN` to |

```c
static void QCBOREncode_AddTBigFloat ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase2Exponent )
```

Add a big floating-point number to the encoded output.

QCBOR_ENCODE_AS_BORROWED.
INT64_MAX for both encoding and decoding (CBOR allows @c
-UINT64_MAX to `UINT64_MAX`, but this implementation doesn't
support this range to reduce code size and interface complexity a
little).

Preferred serialization is used when the mantissa or exponent are
integers, thus they will be encoded in the smallest number of bytes.

This can also be used to represent floating-point numbers in
environments that don't support IEEE 754.

See `expAndMantissa` for decoded representation.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloat`](../document.lm2#L13236):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBigFloat(input_pCtx input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3485)

Source: [qcbor_encode.h:1171](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1171) · [qcbor_encode.h:1209](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1209)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBigFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1209)


<a id="method-capi_6ed93b9ce87ba9bb"></a>
## `QCBOREncode_AddTBigFloatBigNum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the bigfloat to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `Mantissa` | `UsefulBufC` | [in] The mantissa. |
| `bIsNegative` | `native_bool` | [in] false if mantissa is positive, true if negative. |
| `nBase2Exponent` | `int64_t` | [in] The exponent.  This is the same as QCBOREncode_AddTBigFloat() except the mantissa is a big number (See QCBOREncode_AddTPositiveBignum()) allowing for arbitrary precision.  RFC 8949 preferred serialization requires reduction of big numbers that can fit into integers be encoded as integers, not big numbers. This implementation does NOT do that.  See `expAndMantissa` for decoded representation. |

```c
static void QCBOREncode_AddTBigFloatBigNum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

Add a big floating-point number with a big number mantissa to the encoded output.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloatBigNum`](../document.lm2#L13119):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBigFloatBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3566)

Source: [qcbor_encode.h:1229](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1229) · [qcbor_encode.h:1251](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBigFloatBigNum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1251)


<a id="method-capi_9a72ba79a2b5f37e"></a>
## `QCBOREncode_AddTBigFloatBigNumToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddTBigFloatBigNumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloatBigNumToMapN`](../document.lm2#L12657):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3603)

Source: [qcbor_encode.h:1266](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1266)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBigFloatBigNumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1266)


<a id="method-capi_eb006b3997d8ea59"></a>
## `QCBOREncode_AddTBigFloatBigNumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddTBigFloatBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloatBigNumToMapSZ`](../document.lm2#L11826):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3587)

Source: [qcbor_encode.h:1258](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1258)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBigFloatBigNumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1258)


<a id="method-capi_5e8829f96465394a"></a>
## `QCBOREncode_AddTBigFloatToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddTBigFloatToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloatToMapN`](../document.lm2#L12742):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBigFloatToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3516)

Source: [qcbor_encode.h:1222](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1222)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBigFloatToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1222)


<a id="method-capi_631048c2ebae9c9b"></a>
## `QCBOREncode_AddTBigFloatToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddTBigFloatToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloatToMapSZ`](../document.lm2#L11911):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBigFloatToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3505)

Source: [qcbor_encode.h:1215](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBigFloatToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1215)


<a id="method-capi_3553f495834444ec"></a>
## `QCBOREncode_AddTBinaryUUID`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the UUID to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `Bytes` | `UsefulBufC` | [in] Pointer and length of the binary UUID.  A binary UUID as defined in [RFC 4122] (https://www.rfc-editor.org/rfc/rfc4122.html) is added to the output.  It is output as CBOR major type 2, a binary string, with tag @ref CBOR_TAG_BIN_UUID indicating the binary string is a UUID. |

```c
static void QCBOREncode_AddTBinaryUUID ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Bytes )
```

Add a binary UUID to the encoded output.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBinaryUUID`](../document.lm2#L13031):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBinaryUUID(input_pCtx input_uTagRequirement input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3118)

Source: [qcbor_encode.h:954](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L954) · [qcbor_encode.h:970](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L970)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBinaryUUID](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L970)


<a id="method-capi_aa0be28e832b35a3"></a>
## `QCBOREncode_AddTBinaryUUIDToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTBinaryUUIDToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBinaryUUIDToMapN`](../document.lm2#L12578):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapN(input_pCtx input_nLabel input_uTagRequirement input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3139)

Source: [qcbor_encode.h:981](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L981)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBinaryUUIDToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L981)


<a id="method-capi_0fd299e8e665ce3e"></a>
## `QCBOREncode_AddTBinaryUUIDToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTBinaryUUIDToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBinaryUUIDToMapSZ`](../document.lm2#L11747):**

```lm2
document\binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3129)

Source: [qcbor_encode.h:975](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L975)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTBinaryUUIDToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L975)


<a id="method-capi_65e617a5631f727e"></a>
## `QCBOREncode_AddTDateEpoch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the date to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `nDate` | `int64_t` | [in] Number of seconds since 1970-01-01T00:00Z in UTC time.  As per RFC 8949 this is similar to UNIX/Linux/POSIX dates. This is the most compact way to specify a date and time in CBOR. Note that this is always UTC and does not include the time zone.  Use QCBOREncode_AddDateString() if you want to include the time zone.  The preferred integer serialization rules apply here so the date will be encoded in a minimal number of bytes. Until about the year 2106 these dates will encode in 6 bytes -- one byte for the tag, one byte for the type and 4 bytes for the integer. After that it will encode to 10 bytes.  Negative values are supported for dates before 1970.  If you care about leap-seconds and that level of accuracy, make sure the system you are running this code on does it correctly. This code just takes the value passed in.  This implementation cannot encode fractional seconds using float or double even though that is allowed by CBOR, but you can encode them if you want to by calling QCBOREncode_AddTag() and QCBOREncode_AddDouble().  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddTDaysEpoch(). |

```c
static void QCBOREncode_AddTDateEpoch ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nDate )
```

Add an epoch-based date.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateEpoch`](../document.lm2#L13177):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDateEpoch(input_pCtx input_uTagRequirement input_nDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2953)

Source: [qcbor_encode.h:775](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L775) · [qcbor_encode.h:810](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L810)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDateEpoch](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L810)


<a id="method-capi_fc5cf2b1b9973869"></a>
## `QCBOREncode_AddTDateEpochToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddTDateEpochToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t nDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateEpochToMapN`](../document.lm2#L12695):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDateEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2974)

Source: [qcbor_encode.h:821](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L821)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDateEpochToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L821)


<a id="method-capi_8e2d4a933906cc86"></a>
## `QCBOREncode_AddTDateEpochToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddTDateEpochToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateEpochToMapSZ`](../document.lm2#L11864):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDateEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2964)

Source: [qcbor_encode.h:815](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L815)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDateEpochToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L815)


<a id="method-capi_ee6cb086fff05157"></a>
## `QCBOREncode_AddTDateString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the date to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `szDate` | `const_char_ptr` | [in] Null-terminated string with date to add.  The string szDate should be in the form of [RFC 3339] (https://www.rfc-editor.org/rfc/rfc3339.html) as defined by section 3.3 in [RFC 4287] (https://www.rfc-editor.org/rfc/rfc4287.html). This is as described in section 3.4.1 in [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html#section3.1.4).  Note that this function doesn't validate the format of the date string at all. If you add an incorrect format date string, the generated CBOR will be incorrect and the receiver may not be able to handle it.  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddTDayString(). |

```c
static void QCBOREncode_AddTDateString ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , const char * szDate )
```

Add an RFC 3339 date string

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateString`](../document.lm2#L13139):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDateString(input_pCtx input_uTagRequirement input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3941)

Source: [qcbor_encode.h:1456](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1456) · [qcbor_encode.h:1480](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1480)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDateString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1480)


<a id="method-capi_53f42ccb6e963166"></a>
## `QCBOREncode_AddTDateStringToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `szDate` | `const_char_ptr` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddTDateStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateStringToMapN`](../document.lm2#L12672):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDateStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3962)

Source: [qcbor_encode.h:1491](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1491)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDateStringToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1491)


<a id="method-capi_6f25c1a7900b4275"></a>
## `QCBOREncode_AddTDateStringToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `szDate` | `const_char_ptr` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddTDateStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateStringToMapSZ`](../document.lm2#L11841):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDateStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3952)

Source: [qcbor_encode.h:1485](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1485)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDateStringToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1485)


<a id="method-capi_ebd59f7fcb0761ea"></a>
## `QCBOREncode_AddTDaysEpoch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the date to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `nDays` | `int64_t` | [in] Number of days before or after 1970-01-0.  This date format is described in [RFC 8943] (https://www.rfc-editor.org/rfc/rfc8943.html).  The preferred integer serialization rules apply here so the date will be encoded in a minimal number of bytes. Until about the year 2149 these dates will encode in 4 bytes -- one byte for the tag, one byte for the type and 2 bytes for the integer.  See also QCBOREncode_AddTDateEpoch(). |

```c
static void QCBOREncode_AddTDaysEpoch ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nDays )
```

Add an epoch-based day-count date.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysEpoch`](../document.lm2#L13194):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDaysEpoch(input_pCtx input_uTagRequirement input_nDays)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3010)

Source: [qcbor_encode.h:830](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L830) · [qcbor_encode.h:849](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L849)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDaysEpoch](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L849)


<a id="method-capi_ba5fa92b55736a95"></a>
## `QCBOREncode_AddTDaysEpochToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nDays` | `int64_t` | Epoch date to encode, measured in days relative to 1970-01-01. † |

```c
static void QCBOREncode_AddTDaysEpochToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t nDays )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysEpochToMapN`](../document.lm2#L12709):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDaysEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDays)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3031)

Source: [qcbor_encode.h:860](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L860)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDaysEpochToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L860)


<a id="method-capi_9e8a656d658d3f65"></a>
## `QCBOREncode_AddTDaysEpochToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nDays` | `int64_t` | Epoch date to encode, measured in days relative to 1970-01-01. † |

```c
static void QCBOREncode_AddTDaysEpochToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nDays )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysEpochToMapSZ`](../document.lm2#L11878):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDaysEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDays)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3021)

Source: [qcbor_encode.h:854](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L854)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDaysEpochToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L854)


<a id="method-capi_f0a3b53923ac2f85"></a>
## `QCBOREncode_AddTDaysString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the date to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `szDate` | `const_char_ptr` | [in] Null-terminated string with date to add.  This date format is described in [RFC 8943] (https://www.rfc-editor.org/rfc/rfc8943.html), but that mainly references RFC 3339.  The string szDate must be in the forrm specified the ABNF for a full-date in [RFC 3339] (https://www.rfc-editor.org/rfc/rfc3339.html). Examples of this are "1985-04-12" and "1937-01-01".  The time and the time zone are never included.  Note that this function doesn't validate the format of the date string at all. If you add an incorrect format date string, the generated CBOR will be incorrect and the receiver may not be able to handle it.  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddTDateString(). |

```c
static void QCBOREncode_AddTDaysString ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , const char * szDate )
```

Add a date-only string.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysString`](../document.lm2#L13153):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDaysString(input_pCtx input_uTagRequirement input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3995)

Source: [qcbor_encode.h:1497](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1497) · [qcbor_encode.h:1523](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1523)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDaysString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1523)


<a id="method-capi_2c5c1eb91c14e6ba"></a>
## `QCBOREncode_AddTDaysStringToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `szDate` | `const_char_ptr` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddTDaysStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysStringToMapN`](../document.lm2#L12680):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDaysStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4016)

Source: [qcbor_encode.h:1534](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDaysStringToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1534)


<a id="method-capi_0544e969399f74e6"></a>
## `QCBOREncode_AddTDaysStringToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `szDate` | `const_char_ptr` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddTDaysStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysStringToMapSZ`](../document.lm2#L11849):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDaysStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4006)

Source: [qcbor_encode.h:1528](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1528)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDaysStringToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1528)


<a id="method-capi_5541db1b82b5e91a"></a>
## `QCBOREncode_AddTDecimalFraction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] Encoding context to add the decimal fraction to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `nMantissa` | `int64_t` | [in] The mantissa. |
| `nBase10Exponent` | `int64_t` | [in] The exponent.  The value is `nMantissa` * 10 ^ `nBase10Exponent.`  A decimal fraction is good for exact representation of some values that can't be represented exactly with standard C (IEEE 754) floating-point numbers.  Much larger and much smaller numbers can also be represented than floating-point because of the larger number of bits in the exponent.  The decimal fraction is conveyed as two integers, a mantissa and a base-10 scaling factor.  For example, 273.15 is represented by the two integers 27315 and -2.  The exponent and mantissa have the range from `INT64_MIN` to |

```c
static void QCBOREncode_AddTDecimalFraction ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase10Exponent )
```

Add a decimal fraction to the encoded output.

QCBOR_ENCODE_AS_BORROWED.
INT64_MAX for both encoding and decoding (CBOR allows
-UINT64_MAX to `UINT64_MAX`, but this implementation doesn't
support this range to reduce code size and interface complexity a
little).

Preferred serialization is used when the mantissa or exponent are
integers, thus they will be encoded in the smallest number of bytes.

See also QCBOREncode_AddTDecimalFractionBigNum() for a decimal
fraction with arbitrarily large precision and
QCBOREncode_AddTBigFloat().

There is no representation of positive or negative infinity or NaN
(Not a Number). Use QCBOREncode_AddDouble() to encode them.

See `expAndMantissa` for decoded representation.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFraction`](../document.lm2#L13215):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDecimalFraction(input_pCtx input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3298)

Source: [qcbor_encode.h:1067](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1067) · [qcbor_encode.h:1108](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1108)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDecimalFraction](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1108)


<a id="method-capi_36cba87e48d12ce3"></a>
## `QCBOREncode_AddTDecimalFractionBigNum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] Encoding context to add the decimal fraction to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `Mantissa` | `UsefulBufC` | [in] The mantissa. |
| `bIsNegative` | `native_bool` | [in] false if mantissa is positive, true if negative. |
| `nBase10Exponent` | `int64_t` | [in] The exponent.  This is the same as QCBOREncode_AddTDecimalFraction() except the mantissa is a big number (See QCBOREncode_AddTPositiveBignum()) allowing for arbitrarily large precision.  RFC 8949 preferred serialization requires reduction of big numbers that can fit into integers be encoded as integers, not big numbers. This implementation does NOT do that.  See `expAndMantissa` for decoded representation. |

```c
static void QCBOREncode_AddTDecimalFractionBigNum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

Add a decimal fraction with a big number mantissa to the encoded output.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFractionBigNum`](../document.lm2#L13099):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3385)

Source: [qcbor_encode.h:1128](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1128) · [qcbor_encode.h:1149](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1149)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDecimalFractionBigNum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1149)


<a id="method-capi_0932281b956ed610"></a>
## `QCBOREncode_AddTDecimalFractionBigNumToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddTDecimalFractionBigNumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFractionBigNumToMapN`](../document.lm2#L12639):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3422)

Source: [qcbor_encode.h:1164](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1164)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDecimalFractionBigNumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1164)


<a id="method-capi_d48f6656486f4ed6"></a>
## `QCBOREncode_AddTDecimalFractionBigNumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddTDecimalFractionBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../document.lm2#L11808):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3406)

Source: [qcbor_encode.h:1156](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1156)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDecimalFractionBigNumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1156)


<a id="method-capi_bd3164b3a6d4b966"></a>
## `QCBOREncode_AddTDecimalFractionToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddTDecimalFractionToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFractionToMapN`](../document.lm2#L12726):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDecimalFractionToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3332)

Source: [qcbor_encode.h:1121](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDecimalFractionToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1121)


<a id="method-capi_00bb7e43f37c89d1"></a>
## `QCBOREncode_AddTDecimalFractionToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddTDecimalFractionToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFractionToMapSZ`](../document.lm2#L11895):**

```lm2
document\binary\qcbor\QCBOREncode_AddTDecimalFractionToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3318)

Source: [qcbor_encode.h:1114](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1114)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTDecimalFractionToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1114)


<a id="method-capi_f776ee8e2d65153d"></a>
## `QCBOREncode_AddTMIMEData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the MIME data to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `MIMEData` | `UsefulBufC` | [in] Pointer and length of the MIME data.  The text content is in MIME format per [RFC 2045] (https://www.rfc-editor.org/rfc/rfc2045.html) including the headers.  It is output as CBOR major type 2, a binary string, with tag |

```c
static void QCBOREncode_AddTMIMEData ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC MIMEData )
```

MIME encoded data to the encoded output.

QCBOR_ENCODE_AS_BORROWED.
CBOR_TAG_BINARY_MIME indicating the string is MIME data.  This
outputs tag 257, not tag 36, as it can carry any type of MIME
binary, 7-bit, 8-bit, quoted-printable and base64 where tag 36
cannot.

Previous versions of QCBOR, those before spiffy decode, output tag
36. Decoding supports both tag 36 and 257.  (if the old behavior
with tag 36 is needed, copy the inline functions below and change
the tag number).

See also QCBORDecode_GetMIMEMessage() and
QCBOR_TYPE_BINARY_MIME.

This does no translation of line endings. See QCBOREncode_AddText()
for a discussion of line endings in CBOR.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTMIMEData`](../document.lm2#L13046):**

```lm2
document\binary\qcbor\QCBOREncode_AddTMIMEData(input_pCtx input_uTagRequirement input_MIMEData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3887)

Source: [qcbor_encode.h:1410](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1410) · [qcbor_encode.h:1439](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1439)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTMIMEData](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1439)


<a id="method-capi_b9eb0d9d2734316d"></a>
## `QCBOREncode_AddTMIMEDataToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTMIMEDataToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC MIMEData )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTMIMEDataToMapN`](../document.lm2#L12592):**

```lm2
document\binary\qcbor\QCBOREncode_AddTMIMEDataToMapN(input_pCtx input_nLabel input_uTagRequirement input_MIMEData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3908)

Source: [qcbor_encode.h:1450](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1450)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTMIMEDataToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1450)


<a id="method-capi_cc7195ca69a186e1"></a>
## `QCBOREncode_AddTMIMEDataToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTMIMEDataToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC MIMEData )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTMIMEDataToMapSZ`](../document.lm2#L11761):**

```lm2
document\binary\qcbor\QCBOREncode_AddTMIMEDataToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MIMEData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3898)

Source: [qcbor_encode.h:1444](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1444)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTMIMEDataToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1444)


<a id="method-capi_469a5eb2fc0558ed"></a>
## `QCBOREncode_AddTNegativeBignum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `BigNumber` | `UsefulBufC` | [in] Pointer and length of the big number. |

```c
static void QCBOREncode_AddTNegativeBignum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

Add a negative big number to the encoded output.

QCBOR_ENCODE_AS_BORROWED.
BigNumber makes up an aribtrary precision integer in
network/big-endian byte order.  The first byte is the most
significant.

It is encoded as CBOR major type 2, a binary string, possibly with
tag `CBOR_TAG_NEG_BIGNUM`. See [RFC 8949 section 3.4.3]
(https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). No
processing, such as removal of leading zeros or the required offset
of 1 for negative values, is perfomed.

RFC 8949 preferred serialization requires big numbers that
will fit in integers be encoded as integers. That is NOT
performed.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTNegativeBignum`](../document.lm2#L13008):**

```lm2
document\binary\qcbor\QCBOREncode_AddTNegativeBignum(input_pCtx input_uTagRequirement input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3235)

Source: [qcbor_encode.h:1026](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1026) · [qcbor_encode.h:1049](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1049)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTNegativeBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1049)


<a id="method-capi_830f5bc244fe9a88"></a>
## `QCBOREncode_AddTNegativeBignumToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddTNegativeBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTNegativeBignumToMapN`](../document.lm2#L12556):**

```lm2
document\binary\qcbor\QCBOREncode_AddTNegativeBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3256)

Source: [qcbor_encode.h:1060](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1060)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTNegativeBignumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1060)


<a id="method-capi_ea6b018e598b18a9"></a>
## `QCBOREncode_AddTNegativeBignumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddTNegativeBignumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTNegativeBignumToMapSZ`](../document.lm2#L11725):**

```lm2
document\binary\qcbor\QCBOREncode_AddTNegativeBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3246)

Source: [qcbor_encode.h:1054](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1054)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTNegativeBignumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1054)


<a id="method-capi_5c76516daae9f2c8"></a>
## `QCBOREncode_AddTPositiveBignum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `BigNumber` | `UsefulBufC` | [in] Pointer and length of the big number. |

```c
static void QCBOREncode_AddTPositiveBignum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

Add a positive big number to the encoded output.

QCBOR_ENCODE_AS_BORROWED.
BigNumber makes up an aribtrary precision integer in
network/big-endian byte order.  The first byte is the most
significant.

It is encoded as CBOR major type 2, a binary string, possibly with
tag `CBOR_TAG_POS_BIGNUM`. See [RFC 8949 section 3.4.3]
(https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). No
processing, such as removal of leading zeros, is perfomed.

RFC 8949 preferred serialization requires big numbers that
will fit in integers be encoded as integers. That is NOT
performed.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTPositiveBignum`](../document.lm2#L13016):**

```lm2
document\binary\qcbor\QCBOREncode_AddTPositiveBignum(input_pCtx input_uTagRequirement input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3175)

Source: [qcbor_encode.h:987](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L987) · [qcbor_encode.h:1009](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTPositiveBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1009)


<a id="method-capi_9798afdfb6834e41"></a>
## `QCBOREncode_AddTPositiveBignumToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddTPositiveBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTPositiveBignumToMapN`](../document.lm2#L12564):**

```lm2
document\binary\qcbor\QCBOREncode_AddTPositiveBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3196)

Source: [qcbor_encode.h:1020](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1020)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTPositiveBignumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1020)


<a id="method-capi_acf9068428c074a6"></a>
## `QCBOREncode_AddTPositiveBignumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddTPositiveBignumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTPositiveBignumToMapSZ`](../document.lm2#L11733):**

```lm2
document\binary\qcbor\QCBOREncode_AddTPositiveBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3186)

Source: [qcbor_encode.h:1014](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1014)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTPositiveBignumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1014)


<a id="method-capi_aaa8ed91f7428828"></a>
## `QCBOREncode_AddTRegex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] Encoding context to add the regular expression to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `Regex` | `UsefulBufC` | [in] Pointer and length of the regular expression.  The text content is Perl Compatible Regular Expressions (PCRE) / JavaScript syntax [ECMA262].  It is output as CBOR major type 3, a text string, with tag @ref CBOR_TAG_REGEX indicating the text string is a regular expression. |

```c
static void QCBOREncode_AddTRegex ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Regex )
```

Add Perl Compatible Regular Expression.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTRegex`](../document.lm2#L13061):**

```lm2
document\binary\qcbor\QCBOREncode_AddTRegex(input_pCtx input_uTagRequirement input_Regex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3832)

Source: [qcbor_encode.h:1378](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1378) · [qcbor_encode.h:1393](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1393)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTRegex](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1393)


<a id="method-capi_61a5a3fc23665851"></a>
## `QCBOREncode_AddTRegexToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTRegexToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC Regex )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTRegexToMapN`](../document.lm2#L12606):**

```lm2
document\binary\qcbor\QCBOREncode_AddTRegexToMapN(input_pCtx input_nLabel input_uTagRequirement input_Regex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3853)

Source: [qcbor_encode.h:1404](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1404)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTRegexToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1404)


<a id="method-capi_5460369e61ce1a73"></a>
## `QCBOREncode_AddTRegexToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTRegexToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Regex )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTRegexToMapSZ`](../document.lm2#L11775):**

```lm2
document\binary\qcbor\QCBOREncode_AddTRegexToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Regex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3843)

Source: [qcbor_encode.h:1398](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTRegexToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1398)


<a id="method-capi_cdd691ed25ea22df"></a>
## `QCBOREncode_AddTURI`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the URI to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `URI` | `UsefulBufC` | [in] Pointer and length of the URI.  The format of URI must be per [RFC 3986] (https://www.rfc-editor.org/rfc/rfc3986.html).  It is output as CBOR major type 3, a text string, with tag @ref CBOR_TAG_URI indicating the text string is a URI.  A URI in a NULL-terminated string, `szURI`, can be easily added with this code:  QCBOREncode_AddTURI(pCtx, QCBOR_ENCODE_AS_TAG, UsefulBuf_FromSZ(szURI)); |

```c
static void QCBOREncode_AddTURI ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC URI )
```

Add a text URI to the encoded output.

QCBOR_ENCODE_AS_BORROWED.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTURI`](../document.lm2#L13077):**

```lm2
document\binary\qcbor\QCBOREncode_AddTURI(input_pCtx input_uTagRequirement input_URI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3664)

Source: [qcbor_encode.h:1276](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1276) · [qcbor_encode.h:1296](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1296)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTURI](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1296)


<a id="method-capi_cf888e74f3f54918"></a>
## `QCBOREncode_AddTURIToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTURIToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC URI )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTURIToMapN`](../document.lm2#L12620):**

```lm2
document\binary\qcbor\QCBOREncode_AddTURIToMapN(input_pCtx input_nLabel input_uTagRequirement input_URI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3685)

Source: [qcbor_encode.h:1307](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1307)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTURIToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1307)


<a id="method-capi_d9d8366878588873"></a>
## `QCBOREncode_AddTURIToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTURIToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC URI )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTURIToMapSZ`](../document.lm2#L11789):**

```lm2
document\binary\qcbor\QCBOREncode_AddTURIToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_URI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3675)

Source: [qcbor_encode.h:1301](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1301)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTURIToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1301)


<a id="method-capi_9c30bd0346293e21"></a>
## `QCBOREncode_AddTag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the tag to. |
| `uTag` | `uint64_t` | [in] The tag to add  This outputs a CBOR major type 6 item that tags the next data item that is output usually to indicate it is some new data type.  For many of the common standard tags, a function to encode data using it is provided and this is not needed. For example, QCBOREncode_AddTDateEpoch() already exists to output integers representing dates with the right tag.  The tag is applied to the next data item added to the encoded output. That data item that is to be tagged can be of any major CBOR type. Any number of tags can be added to a data item by calling this multiple times before the data item is added.  See `Tags`-Overview for discussion of creating new non-standard tags. See QCBORDecode_GetNext() for discussion of decoding custom tags. |

```c
static void QCBOREncode_AddTag ( QCBOREncodeContext * pCtx , uint64_t uTag )
```

Add a tag number.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTag`](../document.lm2#L12903):**

```lm2
document\binary\qcbor\QCBOREncode_AddTag(input_pCtx input_uTag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2803)

Source: [qcbor_encode.h:748](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L748) · [qcbor_encode.h:772](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L772)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTag](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L772)


<a id="method-capi_03cbea4c681446d9"></a>
## `QCBOREncode_AddText`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the text to. |
| `Text` | `UsefulBufC` | [in] Pointer and length of text to add.  The text passed in must be unencoded UTF-8 according to [RFC 3629] (https://www.rfc-editor.org/rfc/rfc3629.html). There is no NULL termination. The text is added as CBOR major type 3.  If called with `nBytesLen` equal to 0, an empty string will be added. When `nBytesLen` is 0, `pBytes` may be `NULL.`  Note that the restriction of the buffer length to a `uint32_t` is entirely intentional as this encoder is not capable of encoding lengths greater. This limit to 4GB for a text string should not be a problem.  Text lines in Internet protocols (on the wire) are delimited by either a CRLF or just an LF. Officially many protocols specify CRLF, but implementations often work with either. CBOR type 3 text can be either line ending, even a mixture of both.  Operating systems usually have a line end convention. Windows uses CRLF. Linux and MacOS use LF. Some applications on a given OS may work with either and some may not.  The majority of use cases and CBOR protocols using type 3 text will work with either line ending. However, some use cases or protocols may not work with either in which case translation to and/or from the local line end convention, typically that of the OS, is necessary.  QCBOR does no line ending translation for type 3 text when encoding and decoding.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddText ( QCBOREncodeContext * pCtx , UsefulBufC Text )
```

Add a UTF-8 text string to the encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddText`](../document.lm2#L11089):**

```lm2
document\binary\qcbor\QCBOREncode_AddText(input_pCtx input_Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2741)

Source: [qcbor_encode.h:563](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L563) · [qcbor_encode.h:602](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L602)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddText](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L602)


<a id="method-capi_c0e5a0811fc63ad3"></a>
## `QCBOREncode_AddTextToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Text` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Text )
```

Use QCBOREncode_AddTextToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTextToMap`](../document.lm2#L11386):**

```lm2
document\binary\qcbor\QCBOREncode_AddTextToMap(input_pCtx input_szLabel input_Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2756)

Source: [qcbor_encode.h:2238](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2238) · [qcbor_encode.h:2240](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2240)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTextToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2240)


<a id="method-capi_e0d69865a7ced0e8"></a>
## `QCBOREncode_AddTextToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Text` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTextToMapN`](../document.lm2#L12278):**

```lm2
document\binary\qcbor\QCBOREncode_AddTextToMapN(input_pCtx input_nLabel input_Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2762)

Source: [qcbor_encode.h:608](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L608)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L608)


<a id="method-capi_4e8ea98c25ae7037"></a>
## `QCBOREncode_AddTextToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `Text` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTextToMapSZ`](../document.lm2#L11393):**

```lm2
document\binary\qcbor\QCBOREncode_AddTextToMapSZ(input_pCtx input_szLabel input_Text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2747)

Source: [qcbor_encode.h:605](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L605)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddTextToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L605)


<a id="method-capi_bfb5b767ddb4cd21"></a>
## `QCBOREncode_AddUInt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the integer to. |
| `uNum` | `uint64_t` | [in] The integer to add.  The integer will be encoded and added to the CBOR output.  The only reason so use this function is for integers larger than |

```c
static void QCBOREncode_AddUInt64 ( QCBOREncodeContext * pCtx , uint64_t uNum )
```

Add an unsigned 64-bit integer to the encoded output.

INT64_MAX and smaller than `UINT64_MAX.` Otherwise
QCBOREncode_AddInt64() will work fine.

Error handling is the same as for QCBOREncode_AddInt64().

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUInt64`](../document.lm2#L12885):**

```lm2
document\binary\qcbor\QCBOREncode_AddUInt64(input_pCtx input_uNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2709)

Source: [qcbor_encode.h:539](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L539) · [qcbor_encode.h:554](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L554)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddUInt64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L554)


<a id="method-capi_2a7477cfbf939be3"></a>
## `QCBOREncode_AddUInt64ToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uNum` | `uint64_t` | Unsigned integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddUInt64ToMap ( QCBOREncodeContext * pCtx , const char * szLabel , uint64_t uNum )
```

Use QCBOREncode_AddUInt64ToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUInt64ToMap`](../document.lm2#L11681):**

```lm2
document\binary\qcbor\QCBOREncode_AddUInt64ToMap(input_pCtx input_szLabel input_uNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2725)

Source: [qcbor_encode.h:2234](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2234) · [qcbor_encode.h:2236](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2236) · [qcbor_encode.h:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2234)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddUInt64ToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2236)


<a id="method-capi_c53bdad16b9fc2a7"></a>
## `QCBOREncode_AddUInt64ToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uNum` | `uint64_t` | Unsigned integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddUInt64ToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint64_t uNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUInt64ToMapN`](../document.lm2#L12519):**

```lm2
document\binary\qcbor\QCBOREncode_AddUInt64ToMapN(input_pCtx input_nLabel input_uNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2731)

Source: [qcbor_encode.h:560](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L560)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddUInt64ToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L560)


<a id="method-capi_b096d533959ae064"></a>
## `QCBOREncode_AddUInt64ToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `uNum` | `uint64_t` | Unsigned integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddUInt64ToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint64_t uNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUInt64ToMapSZ`](../document.lm2#L11688):**

```lm2
document\binary\qcbor\QCBOREncode_AddUInt64ToMapSZ(input_pCtx input_szLabel input_uNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2716)

Source: [qcbor_encode.h:557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L557)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddUInt64ToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L557)


<a id="method-capi_6c9e7ce7c1aacb3c"></a>
## `QCBOREncode_AddURI`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddURI ( QCBOREncodeContext * pCtx , UsefulBufC URI )
```

Use QCBOREncode_AddTURI() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddURI`](../document.lm2#L11100):**

```lm2
document\binary\qcbor\QCBOREncode_AddURI(input_pCtx input_URI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3695)

Source: [qcbor_encode.h:2410](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2410) · [qcbor_encode.h:2412](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2412)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddURI](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2412)


<a id="method-capi_12547a8e4ecf438f"></a>
## `QCBOREncode_AddURIToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddURIToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC URI )
```

Use QCBOREncode_AddTURIToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddURIToMap`](../document.lm2#L11406):**

```lm2
document\binary\qcbor\QCBOREncode_AddURIToMap(input_pCtx input_szLabel input_URI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3701)

Source: [qcbor_encode.h:2414](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2414) · [qcbor_encode.h:2416](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2416)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddURIToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2416)


<a id="method-capi_dd9b9a85a45f2216"></a>
## `QCBOREncode_AddURIToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddURIToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC URI )
```

Use QCBOREncode_AddTURIToMapN() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddURIToMapN`](../document.lm2#L12291):**

```lm2
document\binary\qcbor\QCBOREncode_AddURIToMapN(input_pCtx input_nLabel input_URI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3709)

Source: [qcbor_encode.h:2418](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2418) · [qcbor_encode.h:2420](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2420)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddURIToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2420)


<a id="method-capi_8cb5ac618d0d2da8"></a>
## `QCBOREncode_AddUndef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the "undef" to.  Adds the undef value as CBOR major type 7.  Note that this value will not translate to JSON.  "undef" doesn't have any special meaning in CBOR such as a terminating value for a string or an empty value.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddUndef ( QCBOREncodeContext * pCtx )
```

Add an "undef" to the encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUndef`](../document.lm2#L13926):**

```lm2
document\binary\qcbor\QCBOREncode_AddUndef(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4126)

Source: [qcbor_encode.h:1582](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1582) · [qcbor_encode.h:1597](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1597)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddUndef](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1597)


<a id="method-capi_85a1eb30673ab3bf"></a>
## `QCBOREncode_AddUndefToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddUndefToMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

Use QCBOREncode_AddUndefToMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUndefToMap`](../document.lm2#L11167):**

```lm2
document\binary\qcbor\QCBOREncode_AddUndefToMap(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4139)

Source: [qcbor_encode.h:2506](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2506) · [qcbor_encode.h:2508](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2508)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddUndefToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2508)


<a id="method-capi_ac918d3a4ad4e8a8"></a>
## `QCBOREncode_AddUndefToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddUndefToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUndefToMapN`](../document.lm2#L12101):**

```lm2
document\binary\qcbor\QCBOREncode_AddUndefToMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4145)

Source: [qcbor_encode.h:1603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1603)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddUndefToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1603)


<a id="method-capi_084b8200a1c96fcd"></a>
## `QCBOREncode_AddUndefToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddUndefToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUndefToMapSZ`](../document.lm2#L11173):**

```lm2
document\binary\qcbor\QCBOREncode_AddUndefToMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4132)

Source: [qcbor_encode.h:1600](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1600)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_AddUndefToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1600)


<a id="method-capi_7c62738cdbecb7e2"></a>
## `QCBOREncode_BstrWrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the bstr-wrapped CBOR in.  All added encoded items between this call and a call to QCBOREncode_CloseBstrWrap2() will be wrapped in a bstr. They will appear in the final output as a byte string.  That byte string will contain encoded CBOR. This increases nesting level by one.  The typical use case is for encoded CBOR that is to be cryptographically hashed, as part of a [RFC 9052, COSE] (https://www.rfc-editor.org/rfc/rfc9052.html) implementation. The wrapping byte string is taken as input by the hash function (which is why it is returned by QCBOREncode_CloseBstrWrap2()).  It is also easy to recover on decoding with standard CBOR decoders.  Using QCBOREncode_BstrWrap() and QCBOREncode_CloseBstrWrap2() avoids having to encode the items first in one buffer (e.g., the COSE payload) and then add that buffer as a bstr to another encoding (e.g. the COSE to-be-signed bytes, the `Sig_structure`) potentially halving the memory needed.  CBOR by nature must be decoded item by item in order from the start.  By wrapping some CBOR in a byte string, the decoding of that wrapped CBOR can be skipped. This is another use of wrapping, perhaps because the CBOR is large and deeply nested. Perhaps APIs for handling one defined CBOR message that is being embedded in another only take input as a byte string. Perhaps the desire is to be able to decode the out layer even in the wrapped has errors. |

```c
static void QCBOREncode_BstrWrap ( QCBOREncodeContext * pCtx )
```

Indicate start of encoded CBOR to be wrapped in a bstr.

**Native result:** `void`.

**Call shape [`QCBOREncode_BstrWrap`](../document.lm2#L13945):**

```lm2
document\binary\qcbor\QCBOREncode_BstrWrap(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4291)

Source: [qcbor_encode.h:1845](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1845) · [qcbor_encode.h:1877](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1877)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_BstrWrap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1877)


<a id="method-capi_900b5474c33caa54"></a>
## `QCBOREncode_BstrWrapInMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_BstrWrapInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

Use QCBOREncode_BstrWrapInMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_BstrWrapInMap`](../document.lm2#L11180):**

```lm2
document\binary\qcbor\QCBOREncode_BstrWrapInMap(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4304)

Source: [qcbor_encode.h:2534](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2534) · [qcbor_encode.h:2536](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2536)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_BstrWrapInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2536)


<a id="method-capi_f4d41619faf0b2ed"></a>
## `QCBOREncode_BstrWrapInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_BstrWrapInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_BstrWrapInMapN`](../document.lm2#L12107):**

```lm2
document\binary\qcbor\QCBOREncode_BstrWrapInMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4310)

Source: [qcbor_encode.h:1883](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1883)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_BstrWrapInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1883)


<a id="method-capi_256893b4f4da49a1"></a>
## `QCBOREncode_BstrWrapInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_BstrWrapInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_BstrWrapInMapSZ`](../document.lm2#L11186):**

```lm2
document\binary\qcbor\QCBOREncode_BstrWrapInMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4297)

Source: [qcbor_encode.h:1880](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1880)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_BstrWrapInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1880)


<a id="method-capi_1ac16fb0aea0aec7"></a>
## `QCBOREncode_CancelBstrWrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context.  This cancels QCBOREncode_BstrWrap() making the encoding as if it were never called.  WARNING: This does not work on QCBOREncode_BstrWrapInMapSZ() or QCBOREncode_BstrWrapInMapN() and there is no error detection of an attempt at their use.  This only works if nothing has been added into the wrapped byte string.  If something has been added, this sets the error |

```c
void QCBOREncode_CancelBstrWrap ( QCBOREncodeContext * pCtx )
```

Cancel byte string wrapping.

QCBOR_ERR_CANNOT_CANCEL.

Public function for canceling a bstr wrap. See qcbor/qcbor_encode.h

**Native result:** `void`.

**Call shape [`QCBOREncode_CancelBstrWrap`](../document.lm2#L13954):**

```lm2
document\binary\qcbor\QCBOREncode_CancelBstrWrap(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-967)

Source: [qcbor_encode.c:963](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L963) · [qcbor_encode.h:1928](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1928) · [qcbor_encode.h:1945](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1945)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_CancelBstrWrap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1945)


<a id="method-capi_d33c3a9638e20e49"></a>
## `QCBOREncode_CloseArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close the array in.  The closes an array opened by QCBOREncode_OpenArray(). It reduces nesting level by one. All arrays (and maps) must be closed before calling QCBOREncode_Finish().  When an error occurs as a result of this call, the encoder records the error and enters the error state. The error will be returned when QCBOREncode_Finish() is called.  If this has been called more times than QCBOREncode_OpenArray(), then |

```c
static void QCBOREncode_CloseArray ( QCBOREncodeContext * pCtx )
```

Close an open array.

QCBOR_ERR_TOO_MANY_CLOSES will be returned when QCBOREncode_Finish()
is called.

If this is called and it is not an array that is currently open,
QCBOR_ERR_CLOSE_MISMATCH will be returned when
QCBOREncode_Finish() is called.

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseArray`](../document.lm2#L13964):**

```lm2
document\binary\qcbor\QCBOREncode_CloseArray(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4180)

Source: [qcbor_encode.h:1681](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1681) · [qcbor_encode.h:1703](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1703)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_CloseArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1703)


<a id="method-capi_7211e07611f448e8"></a>
## `QCBOREncode_CloseArrayIndefiniteLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close the array in.  This is the same as QCBOREncode_CloseArray(), but the open array that is being close must be of indefinite length. |

```c
static void QCBOREncode_CloseArrayIndefiniteLength ( QCBOREncodeContext * pCtx )
```

Close an open indefinite length array.

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseArrayIndefiniteLength`](../document.lm2#L13971):**

```lm2
document\binary\qcbor\QCBOREncode_CloseArrayIndefiniteLength(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4248)

Source: [qcbor_encode.h:1795](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1795) · [qcbor_encode.h:1804](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1804)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_CloseArrayIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1804)


<a id="method-capi_c615c401475ca0bd"></a>
## `QCBOREncode_CloseBstrWrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `pWrappedCBOR` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_CloseBstrWrap ( QCBOREncodeContext * pCtx , UsefulBufC * pWrappedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseBstrWrap`](../document.lm2#L12842):**

```lm2
document\binary\qcbor\QCBOREncode_CloseBstrWrap(input_pCtx input_pWrappedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4317)

Source: [qcbor_encode.h:1925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1925)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_CloseBstrWrap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1925)


<a id="method-capi_0ae4a9b3b9e4e298"></a>
## `QCBOREncode_CloseBstrWrap2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close of bstr wrapping in. |
| `bIncludeCBORHead` | `native_bool` | [in] Include the encoded CBOR head of the bstr as well as the bytes in `pWrappedCBOR.` |
| `pWrappedCBOR` | `@UsefulBufC` | [out] A `UsefulBufC` containing wrapped bytes.  The closes a wrapping bstr opened by QCBOREncode_BstrWrap(). It reduces nesting level by one.  A pointer and length of the enclosed encoded CBOR is returned in @c *pWrappedCBOR if it is not `NULL.` The main purpose of this is so this data can be hashed (e.g., with SHA-256) as part of a [RFC 9052, COSE] (https://www.rfc-editor.org/rfc/rfc9052.html) implementation. **WARNING**, this pointer and length should be used right away before any other calls to `QCBOREncode_CloseXxx`() as they will move data around and the pointer and length will no longer be to the correct encoded CBOR.  When an error occurs as a result of this call, the encoder records the error and enters the error state. The error will be returned when QCBOREncode_Finish() is called.  If this has been called more times than QCBOREncode_BstrWrap(), then `QCBOR_ERR_TOO_MANY_CLOSES` will be returned when QCBOREncode_Finish() is called.  If this is called and it is not a wrapping bstr that is currently open, `QCBOR_ERR_CLOSE_MISMATCH` will be returned when QCBOREncode_Finish() is called.  QCBOREncode_CloseBstrWrap() is a deprecated version of this function that is equivalent to the call with `bIncludeCBORHead` `true.` |

```c
void QCBOREncode_CloseBstrWrap2 ( QCBOREncodeContext * pCtx , bool bIncludeCBORHead , UsefulBufC * pWrappedCBOR )
```

Close a wrapping bstr.

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseBstrWrap2`](../document.lm2#L12781):**

```lm2
document\binary\qcbor\QCBOREncode_CloseBstrWrap2(input_pCtx input_bIncludeCBORHead input_pWrappedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-926)

Source: [qcbor_encode.h:1886](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1886) · [qcbor_encode.h:1922](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1922)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_CloseBstrWrap2](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1922)


<a id="method-capi_260e624667ba42cc"></a>
## `QCBOREncode_CloseBytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the bytes to. |
| `uAmount` | `size_t` | [out] The number of bytes written, the length of the byte string.  This closes out a call to QCBOREncode_OpenBytes().  This inserts a CBOR header at the front of the byte string value to make it a well-formed byte string.  If there was no call to QCBOREncode_OpenBytes() then @ref QCBOR_ERR_TOO_MANY_CLOSES is set. |

```c
void QCBOREncode_CloseBytes ( QCBOREncodeContext * pCtx , size_t uAmount )
```

Close out a byte string written directly to encoded output.

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseBytes`](../document.lm2#L12872):**

```lm2
document\binary\qcbor\QCBOREncode_CloseBytes(input_pCtx input_uAmount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1019)

Source: [qcbor_encode.h:936](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L936) · [qcbor_encode.h:951](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L951)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_CloseBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L951)


<a id="method-capi_87056016a159aa6f"></a>
## `QCBOREncode_CloseMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close the map in.  This closes a map opened by QCBOREncode_OpenMap(). It reduces nesting level by one.  When an error occurs as a result of this call, the encoder records the error and enters the error state. The error will be returned when QCBOREncode_Finish() is called.  If this has been called more times than QCBOREncode_OpenMap(), then |

```c
static void QCBOREncode_CloseMap ( QCBOREncodeContext * pCtx )
```

Close an open map.

QCBOR_ERR_TOO_MANY_CLOSES will be returned when
QCBOREncode_Finish() is called.

If this is called and it is not a map that is currently open,
QCBOR_ERR_CLOSE_MISMATCH will be returned when
QCBOREncode_Finish() is called.

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseMap`](../document.lm2#L13980):**

```lm2
document\binary\qcbor\QCBOREncode_CloseMap(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4213)

Source: [qcbor_encode.h:1749](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1749) · [qcbor_encode.h:1770](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1770)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_CloseMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1770)


<a id="method-capi_f75c89fbe4b39e21"></a>
## `QCBOREncode_CloseMapIndefiniteLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close the map in.  This is the same as QCBOREncode_CloseMap(), but the open map that is being close must be of indefinite length. |

```c
static void QCBOREncode_CloseMapIndefiniteLength ( QCBOREncodeContext * pCtx )
```

Close an open indefinite length map.

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseMapIndefiniteLength`](../document.lm2#L13987):**

```lm2
document\binary\qcbor\QCBOREncode_CloseMapIndefiniteLength(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4284)

Source: [qcbor_encode.h:1831](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1831) · [qcbor_encode.h:1840](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1840)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_CloseMapIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1840)


<a id="method-capi_ef6f1f9a89cb86b4"></a>
## `QCBOREncode_EncodeHead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Buffer` | `UsefulBuf` | Buffer to output the encoded head to; must be |
| `uMajorType` | `uint8_t` | One of CBOR_MAJOR_TYPE_XX. |
| `uMinLen` | `uint8_t` | The minimum number of bytes to encode uNumber. Almost always this is 0 to use preferred serialization. If this is 4, then even the values 0xffff and smaller will be encoded in 4 bytes. This is used primarily when encoding a float or double put into uNumber as the leading zero bytes for them must be encoded. It must be 8 or less. |
| `uNumber` | `uint64_t` | The numeric argument part of the CBOR head. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC QCBOREncode_EncodeHead ( UsefulBuf Buffer , uint8_t uMajorType , uint8_t uMinLen , uint64_t uNumber )
```

Encode the head of a CBOR data item.

QCBOR_HEAD_BUFFER_SIZE bytes in size.
NULLUsefulBufC if the output buffer is too small
or `uMinLen` is more than 8.

Callers do not to need to call this for normal CBOR encoding. Note
that it doesn't even take a `QCBOREncodeContext` argument.

This encodes the major type and argument part of a data item. The
argument is an integer that is usually either the value or the length
of the data item.

This is exposed in the public interface to allow hashing of some CBOR
data types, bstr in particular, a chunk at a time so the full CBOR
doesn't have to be encoded in a contiguous buffer.

For example, if you have a 100,000 byte binary blob in a buffer that
needs to be bstr encoded and then hashed. You could allocate a
100,010 byte buffer and encode it normally. Alternatively, you can
encode the head in a 10 byte buffer with this function, hash that and
then hash the 100,000 bytes using the same hash context.

Public function to encode a CBOR head. See qcbor/qcbor_encode.h

**Result:** Pointer and length of the encoded head or

**Call shape [`QCBOREncode_EncodeHead`](../document.lm2#L8810):**

```lm2
document\binary\qcbor\QCBOREncode_EncodeHead(input_Buffer input_uMajorType input_uMinLen input_uNumber)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-269)

Source: [qcbor_encode.c:265](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L265) · [qcbor_encode.h:2178](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2178) · [qcbor_encode.h:2215](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_EncodeHead](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2215)


<a id="method-capi_e6647c020fd84248"></a>
## `QCBOREncode_Finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The context to finish encoding with. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Structure in which the pointer and length of the encoded CBOR is returned. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBOREncode_Finish ( QCBOREncodeContext * pCtx , UsefulBufC * pEncodedCBOR )
```

Get the encoded result.

QCBOR_ERR_ARRAY_NESTING_TOO_DEEP can be worked around by
encoding the CBOR in two (or more) phases and adding the CBOR from
the first phase to the second with `QCBOREncode_AddEncoded`().

If an error is returned, the buffer may have partially encoded
incorrect CBOR in it and it should not be used. Likewise, the length
may be incorrect and should not be used.

Note that the error could have occurred in one of the many
QCBOREncode_AddXxx() calls long before QCBOREncode_Finish() was
called. This error handling reduces the CBOR implementation size
but makes debugging harder.

This may be called multiple times. It will always return the
same. It can also be interleaved with calls to
QCBOREncode_FinishGetSize(). See QCBOREncode_SubString() for a
means to get the thus-far-encoded CBOR.

QCBOREncode_GetErrorState() can be called to get the current
error state in order to abort encoding early as an optimization, but
calling it is is never required.

Public function to finish and get the encoded result. See qcbor/qcbor_encode.h

**Result:** QCBOR_SUCCESS                     Encoded CBOR is returned.

QCBOR_ERR_TOO_MANY_CLOSES         Nesting error

QCBOR_ERR_CLOSE_MISMATCH          Nesting error

QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN Nesting error

QCBOR_ERR_BUFFER_TOO_LARGE        Encoded output buffer size

QCBOR_ERR_BUFFER_TOO_SMALL        Encoded output buffer size

QCBOR_ERR_ARRAY_NESTING_TOO_DEEP  Implementation limit

QCBOR_ERR_ARRAY_TOO_LONG          Implementation limit

On success, the pointer and length of the encoded CBOR are returned
in `*pEncodedCBOR.` The pointer is the same pointer that was passed
in to QCBOREncode_Init(). Note that it is not const when passed to
QCBOREncode_Init(), but it is const when returned here.  The length
will be smaller than or equal to the length passed in when
QCBOREncode_Init() as this is the length of the actual result, not
the size of the buffer it was written to.

If a `NULL` was passed for `Storage.ptr` when QCBOREncode_Init()
was called, `NULL` will be returned here, but the length will be
that of the CBOR that would have been encoded.

Encoding errors primarily manifest here as most other encoding function
do no return an error. They just set the error state in the encode
context after which no encoding function does anything.

Three types of errors manifest here. The first type are nesting
errors where the number of `QCBOREncode_OpenXxx`() calls do not
match the number `QCBOREncode_CloseXxx`() calls. The solution is to
fix the calling code.

The second type of error is because the buffer given is either too
small or too large. The remedy is to give a correctly sized buffer.

The third type are due to limits in this implementation.

**Call shape [`QCBOREncode_Finish`](../document.lm2#L12832):**

```lm2
document\binary\qcbor\QCBOREncode_Finish(input_pCtx input_pEncodedCBOR)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1060)

Source: [qcbor_encode.c:1056](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L1056) · [qcbor_encode.h:1976](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1976) · [qcbor_encode.h:2047](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Finish](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2047)


<a id="method-capi_a540d99b5d4e2cfc"></a>
## `QCBOREncode_FinishGetSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The context to finish encoding with. |
| `uEncodedLen` | `@size_t` | [out] The length of the encoded or potentially encoded CBOR in bytes. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBOREncode_FinishGetSize ( QCBOREncodeContext * pCtx , size_t * uEncodedLen )
```

Get the encoded CBOR and error status.

Public function to get size of the encoded result. See qcbor/qcbor_encode.h

**Result:** The same errors as QCBOREncode_Finish().

This functions the same as QCBOREncode_Finish(), but only returns the
size of the encoded output.

**Call shape [`QCBOREncode_FinishGetSize`](../document.lm2#L12857):**

```lm2
document\binary\qcbor\QCBOREncode_FinishGetSize(input_pCtx input_uEncodedLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1084)

Source: [qcbor_encode.c:1080](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L1080) · [qcbor_encode.h:2050](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2050) · [qcbor_encode.h:2063](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2063)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_FinishGetSize](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2063)


<a id="method-capi_70693b5c57065d9c"></a>
## `QCBOREncode_GetErrorState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |

**LMX result type:** `QCBORError`.

```c
static QCBORError QCBOREncode_GetErrorState ( QCBOREncodeContext * pCtx )
```

Get the encoding error state.

**Result:** One of `QCBORError`. See return values from
QCBOREncode_Finish()

Normally encoding errors need only be handled at the end of
encoding when QCBOREncode_Finish() is called. This can be called to
get the error result before finish should there be a need to halt
encoding before QCBOREncode_Finish() is called.

**Call shape [`QCBOREncode_GetErrorState`](../document.lm2#L13860):**

```lm2
document\binary\qcbor\QCBOREncode_GetErrorState(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4364)

Source: [qcbor_encode.h:2095](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2095) · [qcbor_encode.h:2109](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_GetErrorState](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2109)


<a id="method-capi_408f897c03725f99"></a>
## `QCBOREncode_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in,out] The encoder context to initialize. |
| `Storage` | `UsefulBuf` | [in] The buffer into which the encoded result will be written.  Call this once at the start of an encoding of some CBOR. Then call the many functions like QCBOREncode_AddInt64() and QCBOREncode_AddText() to add the different data items. Finally, call QCBOREncode_Finish() to get the pointer and length of the encoded result.  The primary purpose of this function is to give the pointer and length of the output buffer into which the encoded CBOR will be written. This is done with a `UsefulBuf` structure, which is just a pointer and length (it is equivalent to two parameters, one a pointer and one a length, but a little prettier).  The output buffer can be allocated any way (malloc, stack, static). It is just some memory that QCBOR writes to. The length must be the length of the allocated buffer. QCBOR will never write past that length, but might write up to that length. If the buffer is too small, encoding will go into an error state and not write anything further.  If allocating on the stack the convenience macro UsefulBuf_MAKE_STACK_UB() can be used, but its use is not required.  Since there is no reallocation or such, the output buffer must be correctly sized when passed in here. It is OK, but wasteful if it is too large. One way to pick the size is to figure out the maximum size that will ever be needed and hard code a buffer of that size.  Another way to do it is to have QCBOR calculate it for you. To do this, pass `SizeCalculateUsefulBuf` for `Storage.`  Then call all the functions to add the CBOR exactly as if encoding for real. Finally, call QCBOREncode_FinishGetSize().  Once the length is obtained, allocate a buffer of that size, call QCBOREncode_Init() again with the real buffer. Call all the add functions again and finally, QCBOREncode_Finish() to obtain the final result. This uses twice the CPU time, but that is usually not an issue.  See QCBOREncode_Finish() for how the pointer and length for the encoded CBOR is returned.  For practical purposes QCBOR can't output encoded CBOR larger than |

```c
void QCBOREncode_Init ( QCBOREncodeContext * pCtx , UsefulBuf Storage )
```

Initialize the encoder.

UINT32_MAX (4GB) even on 64-bit CPUs because the internal
offsets used to track the start of an array/map are 32 bits to
reduce the size of the encoding context.

A `QCBOREncodeContext` can be reused over and over as long as
QCBOREncode_Init() is called before each use.

Public function for initialization. See qcbor/qcbor_encode.h

**Native result:** `void`.

**Call shape [`QCBOREncode_Init`](../document.lm2#L10956):**

```lm2
document\binary\qcbor\QCBOREncode_Init(input_pCtx input_Storage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-257)

Source: [qcbor_encode.c:253](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L253) · [qcbor_encode.h:430](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L430) · [qcbor_encode.h:486](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L486)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Init](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L486)


<a id="method-capi_c6a797e5dae0ace3"></a>
## `QCBOREncode_IsBufferNULL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |

**LMX result type:** `int`.

```c
static int QCBOREncode_IsBufferNULL ( QCBOREncodeContext * pCtx )
```

Indicate whether the output storage buffer is NULL.

**Result:** 1 if the output buffer is `NULL.`

As described in QCBOREncode_Init(), `Storage.ptr` may be give as `NULL`
for output size calculation. This returns 1 when that is the true, and 0 if not.

**Call shape [`QCBOREncode_IsBufferNULL`](../document.lm2#L13884):**

```lm2
document\binary\qcbor\QCBOREncode_IsBufferNULL(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4350)

Source: [qcbor_encode.h:2066](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2066) · [qcbor_encode.h:2077](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2077)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_IsBufferNULL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2077)


<a id="method-capi_b0e45de2f7f5a22f"></a>
## `QCBOREncode_OpenArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the array in.  Arrays are the basic CBOR aggregate or structure type. Call this function to start or open an array. Then call the various |

```c
static void QCBOREncode_OpenArray ( QCBOREncodeContext * pCtx )
```

Indicates that the next items added are in an array.

QCBOREncode_AddXxx() functions to add the items that go into the
array. Then call QCBOREncode_CloseArray() when all items have been
added. The data items in the array can be of any type and can be of
mixed types.

Nesting of arrays and maps is allowed and supported just by calling
QCBOREncode_OpenArray() again before calling
QCBOREncode_CloseArray().  While CBOR has no limit on nesting, this
implementation does in order to keep it smaller and simpler.  The
limit is `QCBOR_MAX_ARRAY_NESTING`. This is the max number of
times this can be called without calling
QCBOREncode_CloseArray(). QCBOREncode_Finish() will return
QCBOR_ERR_ARRAY_NESTING_TOO_DEEP when it is called as this
function just sets an error state and returns no value when this
occurs.

If you try to add more than `QCBOR_MAX_ITEMS_IN_ARRAY` items to
a single array or map, `QCBOR_ERR_ARRAY_TOO_LONG` will be
returned when QCBOREncode_Finish() is called.

An array itself must have a label if it is being added to a map.
Note that array elements do not have labels (but map elements do).

An array itself may be tagged by calling QCBOREncode_AddTag()
before this call.

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArray`](../document.lm2#L13994):**

```lm2
document\binary\qcbor\QCBOREncode_OpenArray(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4153)

Source: [qcbor_encode.h:1638](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1638) · [qcbor_encode.h:1672](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1672)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1672)


<a id="method-capi_2e086e284890ef6d"></a>
## `QCBOREncode_OpenArrayInMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

Use QCBOREncode_OpenArrayInMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayInMap`](../document.lm2#L11193):**

```lm2
document\binary\qcbor\QCBOREncode_OpenArrayInMap(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4166)

Source: [qcbor_encode.h:2516](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2516) · [qcbor_encode.h:2518](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2518)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenArrayInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2518)


<a id="method-capi_23e24a24707fa930"></a>
## `QCBOREncode_OpenArrayInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayInMapN`](../document.lm2#L12113):**

```lm2
document\binary\qcbor\QCBOREncode_OpenArrayInMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4173)

Source: [qcbor_encode.h:1678](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1678)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenArrayInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1678)


<a id="method-capi_228fb5fe1e89db6e"></a>
## `QCBOREncode_OpenArrayInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayInMapSZ`](../document.lm2#L11199):**

```lm2
document\binary\qcbor\QCBOREncode_OpenArrayInMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4159)

Source: [qcbor_encode.h:1675](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1675)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenArrayInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1675)


<a id="method-capi_0c95333196e102bb"></a>
## `QCBOREncode_OpenArrayIndefiniteLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the array in.  This is the same as QCBOREncode_OpenArray() except the array is indefinite length.  This must be closed with QCBOREncode_CloseArrayIndefiniteLength(). |

```c
static void QCBOREncode_OpenArrayIndefiniteLength ( QCBOREncodeContext * pCtx )
```

Indicates that the next items added are in an indefinite length array.

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayIndefiniteLength`](../document.lm2#L14002):**

```lm2
document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLength(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4219)

Source: [qcbor_encode.h:1773](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1773) · [qcbor_encode.h:1784](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1784)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenArrayIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1784)


<a id="method-capi_15d20460473dbe26"></a>
## `QCBOREncode_OpenArrayIndefiniteLengthInMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayIndefiniteLengthInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

Use QCBOREncode_OpenArrayIndefiniteLengthInMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMap`](../document.lm2#L11206):**

```lm2
document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMap(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4233)

Source: [qcbor_encode.h:2524](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2524) · [qcbor_encode.h:2526](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2526)


<a id="method-capi_608b0c7f1bef3437"></a>
## `QCBOREncode_OpenArrayIndefiniteLengthInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayIndefiniteLengthInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../document.lm2#L12119):**

```lm2
document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4240)

Source: [qcbor_encode.h:1791](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1791)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1791)


<a id="method-capi_1f07b21e5bb87a3a"></a>
## `QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayIndefiniteLengthInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../document.lm2#L11212):**

```lm2
document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4225)

Source: [qcbor_encode.h:1787](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1787)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1787)


<a id="method-capi_0b32c8334303ff3f"></a>
## `QCBOREncode_OpenBytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the bytes to. |
| `pPlace` | `@UsefulBuf` | [out] Pointer and length of place to write byte string value.  QCBOREncode_AddBytes() is the normal way to encode a byte string. This is for special cases and by passes some of the pointer safety.  The purpose of this is to output the bytes that make up a byte string value directly to the QCBOR output buffer so you don't need to have a copy of it in memory. This is particularly useful if the byte string is large, for example, the encrypted payload of a COSE_Encrypt message. The payload encryption algorithm can output directly to the encoded CBOR buffer, perhaps by making it the output buffer for some function (e.g. symmetric encryption) or by multiple writes.  The pointer in `pPlace` is where to start writing. Writing is just copying bytes to the location by the pointer in `pPlace.`  Writing past the length in `pPlace` will be writing off the end of the output buffer.  If there is no room in the output buffer `NULLUsefulBuf` will be returned and there is no need to call QCBOREncode_CloseBytes().  The byte string must be closed by calling QCBOREncode_CloseBytes().  Warning: this bypasses some of the usual checks provided by QCBOR against writing off the end of the encoded output buffer. |

```c
void QCBOREncode_OpenBytes ( QCBOREncodeContext * pCtx , UsefulBuf * pPlace )
```

Set up to write a byte string value directly to encoded output.

Public function for opening a byte string. See qcbor/qcbor_encode.h

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenBytes`](../document.lm2#L12804):**

```lm2
document\binary\qcbor\QCBOREncode_OpenBytes(input_pCtx input_pPlace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-998)

Source: [qcbor_encode.c:994](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L994) · [qcbor_encode.h:891](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L891) · [qcbor_encode.h:923](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L923)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L923)


<a id="method-capi_d3d3fc87c4e65db8"></a>
## `QCBOREncode_OpenBytesInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `pPlace` | `@UsefulBuf` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_OpenBytesInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBuf * pPlace )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenBytesInMapN`](../document.lm2#L12506):**

```lm2
document\binary\qcbor\QCBOREncode_OpenBytesInMapN(input_pCtx input_nLabel input_pPlace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3082)

Source: [qcbor_encode.h:931](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenBytesInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L931)


<a id="method-capi_8a360af2297c9be3"></a>
## `QCBOREncode_OpenBytesInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |
| `pPlace` | `@UsefulBuf` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_OpenBytesInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBuf * pPlace )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenBytesInMapSZ`](../document.lm2#L11667):**

```lm2
document\binary\qcbor\QCBOREncode_OpenBytesInMapSZ(input_pCtx input_szLabel input_pPlace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:3073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3073)

Source: [qcbor_encode.h:926](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L926)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenBytesInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L926)


<a id="method-capi_51161fbcc30cd078"></a>
## `QCBOREncode_OpenMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the map in.  See QCBOREncode_OpenArray() for more information, particularly error handling.  CBOR maps are an aggregate type where each item in the map consists of a label and a value. They are similar to JSON objects.  The value can be any CBOR type including another map.  The label can also be any CBOR type, but in practice they are typically, integers as this gives the most compact output. They might also be text strings which gives readability and translation to JSON.  Every `QCBOREncode_AddXxx`() call has one version that ends with |

```c
static void QCBOREncode_OpenMap ( QCBOREncodeContext * pCtx )
```

Indicates that the next items added are in a map.

InMap for adding items to maps with string labels and one that
ends with `InMapN` that is for adding with integer labels.

RFC 8949 uses the term "key" instead of "label".

If you wish to use map labels that are neither integer labels nor
text strings, then just call the QCBOREncode_AddXxx() function
explicitly to add the label. Then call it again to add the value.

See the [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html)
for a lot more information on creating maps.

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMap`](../document.lm2#L14013):**

```lm2
document\binary\qcbor\QCBOREncode_OpenMap(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4187)

Source: [qcbor_encode.h:1708](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1708) · [qcbor_encode.h:1740](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1740)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1740)


<a id="method-capi_869021cfab6248c7"></a>
## `QCBOREncode_OpenMapInMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

Use QCBOREncode_OpenMapInMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapInMap`](../document.lm2#L11219):**

```lm2
document\binary\qcbor\QCBOREncode_OpenMapInMap(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4200)

Source: [qcbor_encode.h:2520](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2520) · [qcbor_encode.h:2522](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2522)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenMapInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2522)


<a id="method-capi_57fefece97acf1b9"></a>
## `QCBOREncode_OpenMapInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapInMapN`](../document.lm2#L12125):**

```lm2
document\binary\qcbor\QCBOREncode_OpenMapInMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4206)

Source: [qcbor_encode.h:1746](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1746)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenMapInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1746)


<a id="method-capi_fca7b389d6e51444"></a>
## `QCBOREncode_OpenMapInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapInMapSZ`](../document.lm2#L11225):**

```lm2
document\binary\qcbor\QCBOREncode_OpenMapInMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4193)

Source: [qcbor_encode.h:1743](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1743)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenMapInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1743)


<a id="method-capi_f5c16c4e87434922"></a>
## `QCBOREncode_OpenMapIndefiniteLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the map in.  This is the same as QCBOREncode_OpenMap() except the array is indefinite length.  This must be closed with QCBOREncode_CloseMapIndefiniteLength(). |

```c
static void QCBOREncode_OpenMapIndefiniteLength ( QCBOREncodeContext * pCtx )
```

Indicates that the next items added are in an indefinite length map.

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapIndefiniteLength`](../document.lm2#L14021):**

```lm2
document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4255)

Source: [qcbor_encode.h:1807](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1807) · [qcbor_encode.h:1818](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenMapIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1818)


<a id="method-capi_85f142e38ab6e7cc"></a>
## `QCBOREncode_OpenMapIndefiniteLengthInMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapIndefiniteLengthInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

Use QCBOREncode_OpenMapIndefiniteLengthInMapSZ() instead

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMap`](../document.lm2#L11232):**

```lm2
document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMap(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4269)

Source: [qcbor_encode.h:2529](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2529) · [qcbor_encode.h:2531](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2531)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenMapIndefiniteLengthInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2531)


<a id="method-capi_6e90be68541a1f51"></a>
## `QCBOREncode_OpenMapIndefiniteLengthInMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapIndefiniteLengthInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMapN`](../document.lm2#L12131):**

```lm2
document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapN(input_pCtx input_nLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4276)

Source: [qcbor_encode.h:1825](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1825)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenMapIndefiniteLengthInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1825)


<a id="method-capi_aaadf5865a951636"></a>
## `QCBOREncode_OpenMapIndefiniteLengthInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const_char_ptr` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapIndefiniteLengthInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../document.lm2#L11238):**

```lm2
document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4261)

Source: [qcbor_encode.h:1821](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1821)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_OpenMapIndefiniteLengthInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1821)


<a id="method-capi_af3d981c95ba879b"></a>
## `QCBOREncode_Private_AddBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBOREncode_Private_AddBuffer ( QCBOREncodeContext * pCtx , uint8_t uMajorType , UsefulBufC Bytes )
```

Semi-private funcion used by public inline functions. See qcbor_encode.c

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddBuffer`](../document.lm2#L12970):**

```lm2
document\binary\qcbor\QCBOREncode_Private_AddBuffer(input_pCtx input_uMajorType input_Bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-622)

Source: [qcbor_encode.h:2562](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2562) · [qcbor_encode.h:2564](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2564) · [qcbor_encode.h:2562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2562)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_AddBuffer](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2564)


<a id="method-capi_c5414ce7ed5ad81c"></a>
## `QCBOREncode_Private_AddExpMantissa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uTag` | `uint64_t` | CBOR semantic tag identifying the exponent/mantissa numeric representation. † |
| `BigNumMantissa` | `UsefulBufC` | Buffer view pairing a data address with its length. † |
| `bBigNumIsNegative` | `native_bool` | Sign flag for the arbitrary-precision mantissa being encoded. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nExponent` | `int64_t` | Exponent to encode together with the mantissa, interpreted according to the selected numeric CBOR tag. † |

```c
void QCBOREncode_Private_AddExpMantissa ( QCBOREncodeContext * pCtx , uint64_t uTag , UsefulBufC BigNumMantissa , bool bBigNumIsNegative , int64_t nMantissa , int64_t nExponent )
```

Semi-private funcion used by public inline functions. See qcbor_encode.c

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddExpMantissa`](../document.lm2#L12923):**

```lm2
document\binary\qcbor\QCBOREncode_Private_AddExpMantissa(input_pCtx input_uTag input_BigNumMantissa input_bBigNumIsNegative input_nMantissa input_nExponent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-710)

Source: [qcbor_encode.h:2603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2603) · [qcbor_encode.h:2605](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2605) · [qcbor_encode.h:2603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2603)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_AddExpMantissa](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2605)


<a id="method-capi_a8b3ab26eaa1c3a4"></a>
## `QCBOREncode_Private_AddPreferredDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] The encode context. |
| `dNum` | `const_double` | [in] The double to add.  This converts the double to a float or half-precision if it can be done without a loss of precision. See QCBOREncode_AddDouble(). |

```c
void QCBOREncode_Private_AddPreferredDouble ( QCBOREncodeContext * pMe , const double dNum )
```

Semi-private function for adding a double with preferred encoding. See qcbor_encode.c

Semi-private method to add a double using preferred encoding.

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddPreferredDouble`](../document.lm2#L11924):**

```lm2
document\binary\qcbor\QCBOREncode_Private_AddPreferredDouble(input_pMe input_dNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-653)

Source: [qcbor_encode.c:643](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L643) · [qcbor_encode.h:2569](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2569) · [qcbor_encode.h:2571](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2571)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_AddPreferredDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2571)


<a id="method-capi_26edc01e051e9057"></a>
## `QCBOREncode_Private_AddPreferredFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] The encode context. |
| `fNum` | `const_float` | [in] The float to add.  This converts the float to a half-precision if it can be done without a loss of precision. See QCBOREncode_AddFloat(). |

```c
void QCBOREncode_Private_AddPreferredFloat ( QCBOREncodeContext * pMe , const float fNum )
```

Semi-private function for adding a float with preferred encoding. See qcbor_encode.c

Semi-private method to add a float using preferred encoding.

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddPreferredFloat`](../document.lm2#L11937):**

```lm2
document\binary\qcbor\QCBOREncode_Private_AddPreferredFloat(input_pMe input_fNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-670)

Source: [qcbor_encode.c:660](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L660) · [qcbor_encode.h:2574](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2574) · [qcbor_encode.h:2576](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2576)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_AddPreferredFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2576)


<a id="method-capi_1f0027d9b27dfd0a"></a>
## `QCBOREncode_Private_AddType7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] The encoding context. |
| `uMinLen` | `const_uint8_t` | [in] Minimum encoding size for uNum. Usually 0. |
| `uArgument` | `const_uint64_t` | [in] The value to add.  This is used to add simple types like true and false and float-point values, both of which are type 7.  Call QCBOREncode_AddBool(), QCBOREncode_AddNULL(), QCBOREncode_AddUndef() QCBOREncode_AddDouble() instead of this.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static inline void QCBOREncode_Private_AddType7 ( QCBOREncodeContext * pMe , const uint8_t uMinLen , const uint64_t uArgument )
```

Semi-private method to add simple items and floating-point.

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddType7`](../document.lm2#L11998):**

```lm2
document\binary\qcbor\QCBOREncode_Private_AddType7(input_pMe input_uMinLen input_uArgument)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2629)

Source: [qcbor_encode.h:2613](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2613) · [qcbor_encode.h:2629](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2629)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_AddType7](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2629)


<a id="method-capi_ba0daeeb620d8333"></a>
## `QCBOREncode_Private_AppendCBORHead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | Encoder context. |
| `uMajorType` | `const_uint8_t` | Major type to insert. |
| `uArgument` | `const_uint64_t` | The argument (an integer value or a length). |
| `uMinLen` | `const_uint8_t` | The minimum number of bytes for encoding the CBOR argument.  This formats the CBOR "head" and appends it to the output.  This also increments the array/map item counter in most cases. |

```c
void QCBOREncode_Private_AppendCBORHead ( QCBOREncodeContext * pMe , const uint8_t uMajorType , const uint64_t uArgument , const uint8_t uMinLen )
```

Semi-private funcion used by public inline functions. See qcbor_encode.c

Append the CBOR head, the major type and argument

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AppendCBORHead`](../document.lm2#L12015):**

```lm2
document\binary\qcbor\QCBOREncode_Private_AppendCBORHead(input_pMe input_uMajorType input_uArgument input_uMinLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-548)

Source: [qcbor_encode.c:535](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L535) · [qcbor_encode.h:2555](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2555) · [qcbor_encode.h:2556](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2556)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_AppendCBORHead](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2556)


<a id="method-capi_6f3c03d3c34312da"></a>
## `QCBOREncode_Private_CloseMapOrArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |

```c
void QCBOREncode_Private_CloseMapOrArray ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

Semi-private funcion used by public inline functions. See qcbor_encode.c

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_CloseMapOrArray`](../document.lm2#L12935):**

```lm2
document\binary\qcbor\QCBOREncode_Private_CloseMapOrArray(input_pCtx input_uMajorType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-915)

Source: [qcbor_encode.h:2591](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2591) · [qcbor_encode.h:2593](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2593) · [qcbor_encode.h:2591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2591)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_CloseMapOrArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2593)


<a id="method-capi_406f978d99005a8f"></a>
## `QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |

```c
void QCBOREncode_Private_CloseMapOrArrayIndefiniteLength ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

Semi-private funcion used by public inline functions. See qcbor_encode.c

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../document.lm2#L12942):**

```lm2
document\binary\qcbor\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1042)

Source: [qcbor_encode.h:2597](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2597) · [qcbor_encode.h:2599](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2599) · [qcbor_encode.h:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2597)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_CloseMapOrArrayIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2599)


<a id="method-capi_fd49c6f2eb2ab14c"></a>
## `QCBOREncode_Private_OpenMapOrArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |

```c
void QCBOREncode_Private_OpenMapOrArray ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

Semi-private funcion used by public inline functions. See qcbor_encode.c

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_OpenMapOrArray`](../document.lm2#L12949):**

```lm2
document\binary\qcbor\QCBOREncode_Private_OpenMapOrArray(input_pCtx input_uMajorType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-752)

Source: [qcbor_encode.h:2579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2579) · [qcbor_encode.h:2581](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2581) · [qcbor_encode.h:2579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2579)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_OpenMapOrArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2581)


<a id="method-capi_44627be16f57cc3d"></a>
## `QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |

```c
void QCBOREncode_Private_OpenMapOrArrayIndefiniteLength ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

Semi-private funcion used by public inline functions. See qcbor_encode.c

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../document.lm2#L12956):**

```lm2
document\binary\qcbor\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-797)

Source: [qcbor_encode.h:2585](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2585) · [qcbor_encode.h:2587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2587) · [qcbor_encode.h:2585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_encode.h#L2585)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Private_OpenMapOrArrayIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2587)


<a id="method-capi_0c14e08a600a8956"></a>
## `QCBOREncode_RetrieveOutputStorage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |

**LMX result type:** `UsefulBuf`.

```c
static UsefulBuf QCBOREncode_RetrieveOutputStorage ( QCBOREncodeContext * pCtx )
```

Retrieve the storage buffer passed in to QCBOREncode_Init().

**Result:** The output storage buffer passed to QCBOREncode_Init().

This doesn't give any information about how much has been encoded
or the error state. It just returns the exact `UsefulOutBuf` given
to QCBOREncode_Init().

**Call shape [`QCBOREncode_RetrieveOutputStorage`](../document.lm2#L13872):**

```lm2
document\binary\qcbor\QCBOREncode_RetrieveOutputStorage(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4357)

Source: [qcbor_encode.h:2080](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2080) · [qcbor_encode.h:2092](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_RetrieveOutputStorage](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2092)


<a id="method-capi_5b5ac1f25193aeb2"></a>
## `QCBOREncode_SubString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |
| `uStart` | `const_size_t` | [in] The start offset of substring. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC QCBOREncode_SubString ( QCBOREncodeContext * pCtx , const size_t uStart )
```

Get a substring of encoded CBOR for cryptographic hash

uStart is obtained by calling QCBOREncode_Tell() before encoding
the first item in the substring. Then encode some data items. Then
call this. The substring returned contains the encoded data items.

The substring may have deeply nested arrays and maps as long as any
opened after the call to QCBOREncode_Tell() are closed before this
is called.

This will return `NULLUsefulBufC` if the encoder is in the error
state or if `uStart` is beyond the end of the thus-far encoded
data items.

If `uStart` is 0, all the thus-far-encoded CBOR will be returned.
Unlike QCBOREncode_Finish(), this will succeed even if some arrays
and maps are not closed.

See important usage WARNING in QCBOREncode_Tell()

Public function to get substring of encoded-so-far. See qcbor/qcbor_encode.h

**Result:** Pointer and length of of substring.

**Call shape [`QCBOREncode_SubString`](../document.lm2#L11964):**

```lm2
document\binary\qcbor\QCBOREncode_SubString(input_pCtx input_uStart)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_encode.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1102)

Source: [qcbor_encode.c:1098](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L1098) · [qcbor_encode.h:2148](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2148) · [qcbor_encode.h:2175](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2175)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_SubString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2175)


<a id="method-capi_2df2ef5f2c86a43a"></a>
## `QCBOREncode_Tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |

**LMX result type:** `size_t`.

```c
static size_t QCBOREncode_Tell ( QCBOREncodeContext * pCtx )
```

Returns current end of encoded data.

**Result:** Byte offset of end of encoded data.

The purpose of this is to enable cryptographic hashing over a
subpart of thus far CBOR-encoded data. Then perhaps a signature
over the hashed CBOR is added to the encoded output. There is
nothing specific to hashing or signing in this, so this can be used
for other too.

Call this to get the offset of the start of the encoded
to-be-hashed CBOR items, then call QCBOREncode_SubString().
QCBOREncode_Tell() can also be called twice, first to get the
offset of the start and second for the offset of the end. Those
offsets can be applied to the output storage buffer.

This will return successfully even if the encoder is in the error
state.

WARNING: All definite-length arrays and maps opened before the
first call to QCBOREncode_Tell() must not be closed until the
substring is obtained and processed. Similarly, every
definite-length array or map opened after the first call to
QCBOREncode_Tell() must be closed before the substring is obtained
and processed.  The same applies for opened byte strings. There is
no detection of these errors. This occurs because QCBOR goes back
and inserts the lengths of definite-length arrays and maps when
they are closed. This insertion will make the offsets incorrect.

**Call shape [`QCBOREncode_Tell`](../document.lm2#L13906):**

```lm2
document\binary\qcbor\QCBOREncode_Tell(input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_encode.h:4385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4385)

Source: [qcbor_encode.h:2112](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2112) · [qcbor_encode.h:2145](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBOREncode_Tell](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2145)


<a id="method-capi_184149f1790c3fd9"></a>
## `QCBOR_Int64ToInt16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | Signed 64-bit integer whose range is checked before conversion to the destination integer type. † |
| `dest` | `@int16_t` | Receives the integer converted to the narrower or unsigned destination type when the range check succeeds. † |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToInt16 ( int64_t src , int16_t * dest )
```

**Native result:** `int`.

**Call shape [`QCBOR_Int64ToInt16`](../document.lm2#L8836):**

```lm2
document\binary\qcbor\QCBOR_Int64ToInt16(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1431)

Source: [qcbor_decode.h:1431](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_546e7d5689646c22"></a>
## `QCBOR_Int64ToInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | [in] An `int64_t.` |
| `dest` | `@int32_t` | [out] A smaller sized integer to convert to. |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToInt32 ( int64_t src , int32_t * dest )
```

Convert int64_t to smaller integers safely.

UINT64_MAX. That is, unless the value is so large that it can only be
represented as a `uint64_t`, it will be an `int64_t.`

CBOR itself doesn't size the individual integers it carries at
all. The only limits it puts on the major integer types is that they
are 8 bytes or less in length. Then encoders like this one use the
smallest number of 1, 2, 4 or 8 bytes to represent the integer based
on its value. There is thus no notion that one data item in CBOR is
a 1-byte integer and another is a 4-byte integer.

The interface to this CBOR encoder only uses 64-bit integers. Some
CBOR protocols or implementations of CBOR protocols may not want to
work with something smaller than a 64-bit integer.  Perhaps an array
of 1,000 integers needs to be sent and none has a value larger than
50,000 and are represented as `uint16_t.`

The sending / encoding side is easy. Integers are temporarily widened
to 64-bits as a parameter passing through QCBOREncode_AddInt64() and
encoded in the smallest way possible for their value, possibly in
less than an `uint16_t.`

On the decoding side the integers will be returned at `int64_t` even if
they are small and were represented by only 1 or 2 bytes in the
encoded CBOR. The functions here will convert integers to a small
representation with an overflow check.

(The decoder could have support 8 different integer types and
represented the integer with the smallest type automatically, but
this would have made the decoder more complex and code calling the
decoder more complex in most use cases.  In most use cases on 64-bit
machines it is no burden to carry around even small integers as
64-bit values).

**Result:** 0 on success -1 if not

When decoding an integer, the CBOR decoder will return the value as
an int64_t unless the integer is in the range of `INT64_MAX` and

**Call shape [`QCBOR_Int64ToInt32`](../document.lm2#L8851):**

```lm2
document\binary\qcbor\QCBOR_Int64ToInt32(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1420)

Source: [qcbor_decode.h:1376](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1376) · [qcbor_decode.h:1420](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1420)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_845ac6e0e0f25127"></a>
## `QCBOR_Int64ToInt8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | Signed 64-bit integer whose range is checked before conversion to the destination integer type. † |
| `dest` | `@int8_t` | Receives the integer converted to the narrower or unsigned destination type when the range check succeeds. † |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToInt8 ( int64_t src , int8_t * dest )
```

**Native result:** `int`.

**Call shape [`QCBOR_Int64ToInt8`](../document.lm2#L8863):**

```lm2
document\binary\qcbor\QCBOR_Int64ToInt8(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1442)

Source: [qcbor_decode.h:1442](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_234fe67188b9f63a"></a>
## `QCBOR_Int64ToUInt16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | Signed 64-bit integer whose range is checked before conversion to the destination integer type. † |
| `dest` | `@uint16_t` | Receives the integer converted to the narrower or unsigned destination type when the range check succeeds. † |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToUInt16 ( int64_t src , uint16_t * dest )
```

https://github.com/laurencelundblade/QCBOR/pull/243 For backwards compatibility

**Native result:** `int`.

**Call shape [`QCBOR_Int64ToUInt16`](../document.lm2#L8876):**

```lm2
document\binary\qcbor\QCBOR_Int64ToUInt16(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1470)

Source: [qcbor_decode.h:1463](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1463) · [qcbor_decode.h:1470](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1470) · [qcbor_decode.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1463)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_52eb45f95e93d967"></a>
## `QCBOR_Int64ToUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | Signed 64-bit integer whose range is checked before conversion to the destination integer type. † |
| `dest` | `@uint32_t` | Receives the integer converted to the narrower or unsigned destination type when the range check succeeds. † |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToUInt32 ( int64_t src , uint32_t * dest )
```

**Native result:** `int`.

**Call shape [`QCBOR_Int64ToUInt32`](../document.lm2#L8888):**

```lm2
document\binary\qcbor\QCBOR_Int64ToUInt32(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1453)

Source: [qcbor_decode.h:1453](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1453)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_ba828d1b854b3473"></a>
## `QCBOR_Int64ToUInt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | Signed 64-bit integer whose range is checked before conversion to the destination integer type. † |
| `dest` | `@uint64_t` | Receives the integer converted to the narrower or unsigned destination type when the range check succeeds. † |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToUInt64 ( int64_t src , uint64_t * dest )
```

**Native result:** `int`.

**Call shape [`QCBOR_Int64ToUInt64`](../document.lm2#L8900):**

```lm2
document\binary\qcbor\QCBOR_Int64ToUInt64(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1492)

Source: [qcbor_decode.h:1492](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1492)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_1fc93f5293e1d3a1"></a>
## `QCBOR_Int64ToUInt8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | Signed 64-bit integer whose range is checked before conversion to the destination integer type. † |
| `dest` | `@uint8_t` | Receives the integer converted to the narrower or unsigned destination type when the range check succeeds. † |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToUInt8 ( int64_t src , uint8_t * dest )
```

**Native result:** `int`.

**Call shape [`QCBOR_Int64ToUInt8`](../document.lm2#L8912):**

```lm2
document\binary\qcbor\QCBOR_Int64ToUInt8(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qcbor_decode.h:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1481)

Source: [qcbor_decode.h:1481](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1481)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)


<a id="method-capi_dfdf32dc9e30824c"></a>
## `UsefulBufC_Unconst`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UBC` | `const_UsefulBufC` | Buffer view pairing a data address with its length. † |

**LMX result type:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulBufC_Unconst ( const UsefulBufC UBC )
```

Deprecated function; use UsefulBuf_Unconst() instead

**Native result:** `UsefulBuf`.

**Call shape [`UsefulBufC_Unconst`](../document.lm2#L8609):**

```lm2
document\binary\qcbor\UsefulBufC_Unconst(input_UBC)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-697)

Source: [UsefulBuf.h:696](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L696) · [UsefulBuf.h:697](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L697)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufC_Unconst](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L697)


<a id="method-capi_4b715c57f13a7bf5"></a>
## `UsefulBufUtil_CopyDoubleToUint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | [in] Double value to copy. |

**LMX result type:** `uint64_t`.

```c
static inline uint64_t UsefulBufUtil_CopyDoubleToUint64 ( double d )
```

Copy a `double` to a `uint64_t.`

**Result:** A `uint64_t` with the double bits.

Convenience function to avoid type punning, compiler warnings and
such. The optimizer usually reduces this to a simple assignment.  This
is a crusty corner of C.

**Call shape [`UsefulBufUtil_CopyDoubleToUint64`](../document.lm2#L8657):**

```lm2
document\binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1953)

Source: [UsefulBuf.h:728](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L728) · [UsefulBuf.h:739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L739)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufUtil_CopyDoubleToUint64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L739)


<a id="method-capi_e16f6e2fe5fb164a"></a>
## `UsefulBufUtil_CopyFloatToUint32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | [in] Float value to copy. |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t UsefulBufUtil_CopyFloatToUint32 ( float f )
```

Copy a `float` to a `uint32_t.`

**Result:** A `uint32_t` with the float bits.

Convenience function to avoid type punning, compiler warnings and
such. The optimizer usually reduces this to a simple assignment.  This
is a crusty corner of C.

**Call shape [`UsefulBufUtil_CopyFloatToUint32`](../document.lm2#L8670):**

```lm2
document\binary\qcbor\UsefulBufUtil_CopyFloatToUint32(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1946)

Source: [UsefulBuf.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L714) · [UsefulBuf.h:725](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L725)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufUtil_CopyFloatToUint32](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L725)


<a id="method-capi_ea9a170f317f4156"></a>
## `UsefulBufUtil_CopyUint32ToFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u32` | `uint32_t` | [in] Integer value to copy. |

**LMX result type:** `float`.

```c
static inline float UsefulBufUtil_CopyUint32ToFloat ( uint32_t u32 )
```

Copy a `uint32_t` to a `float.`

**Result:** The value as a `float.`

Convenience function to avoid type punning, compiler warnings and
such. The optimizer usually reduces this to a simple assignment.  This
is a crusty corner of C.

**Call shape [`UsefulBufUtil_CopyUint32ToFloat`](../document.lm2#L14266):**

```lm2
document\binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(input_u32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1967)

Source: [UsefulBuf.h:742](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L742) · [UsefulBuf.h:753](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L753)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufUtil_CopyUint32ToFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L753)


<a id="method-capi_bd6d3460d6c03efb"></a>
## `UsefulBufUtil_CopyUint64ToDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u64` | `uint64_t` | [in] Integer value to copy. |

**LMX result type:** `double`.

```c
static inline double UsefulBufUtil_CopyUint64ToDouble ( uint64_t u64 )
```

Copy a `uint64_t` to a `double.`

**Result:** The value as a `double.`

Convenience function to avoid type punning, compiler warnings and
such. The optimizer usually reduces this to a simple assignment.  This
is a crusty corner of C.

**Call shape [`UsefulBufUtil_CopyUint64ToDouble`](../document.lm2#L14279):**

```lm2
document\binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(input_u64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1960)

Source: [UsefulBuf.h:756](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L756) · [UsefulBuf.h:767](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufUtil_CopyUint64ToDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L767)


<a id="method-capi_c2ae643063f79042"></a>
## `UsefulBuf_Compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB1` | `const_UsefulBufC` | [in] The first buffer to compare. |
| `UB2` | `const_UsefulBufC` | [in] The second buffer to compare. |

**LMX result type:** `int`.

```c
int UsefulBuf_Compare ( const UsefulBufC UB1 , const UsefulBufC UB2 )
```

Compare one `UsefulBufC` to another.

Public function -- see UsefulBuf.h

**Result:** 0, positive or negative value.

Returns a negative value if `UB1` if is less than `UB2.` `UB1` is
less than `UB2` if it is shorter or the first byte that is not the
same is less.

Returns 0 if the inputs are the same.

Returns a positive value if `UB2` is less than `UB1.`

All that is of significance is that the result is positive, negative
or 0. (This doesn't return the difference between the first
non-matching byte like `memcmp`() ).

**Call shape [`UsefulBuf_Compare`](../document.lm2#L8599):**

```lm2
document\binary\qcbor\UsefulBuf_Compare(input_UB1 input_UB2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-95)

Source: [UsefulBuf.c:92](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L92) · [UsefulBuf.h:606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L606) · [UsefulBuf.h:626](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Compare](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L626)


<a id="method-capi_9bccb28bb47a3268"></a>
## `UsefulBuf_Const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `const_UsefulBuf` | [in] The `UsefulBuf` to convert. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Const ( const UsefulBuf UB )
```

Convert a non-const `UsefulBuf` to a const `UsefulBufC`.

**Result:** A `UsefulBufC` struct.

**Call shape [`UsefulBuf_Const`](../document.lm2#L8632):**

```lm2
document\binary\qcbor\UsefulBuf_Const(input_UB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1818)

Source: [UsefulBuf.h:405](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L405) · [UsefulBuf.h:412](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L412)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Const](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L412)


<a id="method-capi_c8e093749f219639"></a>
## `UsefulBuf_Copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Dest` | `UsefulBuf` | [in] The destination buffer to copy into. |
| `Src` | `const_UsefulBufC` | [out] The source to copy from. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Copy ( UsefulBuf Dest , const UsefulBufC Src )
```

Copy one `UsefulBuf` into another.

**Result:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
on failure.

This fails if `Src.len` is greater than `Dest.len.`

Note that like `memcpy`(), the pointers are not checked and this
will crash rather than return `NULLUsefulBufC` if they are @c
NULL or invalid.

The results are undefined if `Dest` and `Src` overlap.

**Call shape [`UsefulBuf_Copy`](../document.lm2#L8737):**

```lm2
document\binary\qcbor\UsefulBuf_Copy(input_Dest input_Src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1851)

Source: [UsefulBuf.h:526](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L526) · [UsefulBuf.h:543](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L543)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Copy](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L543)


<a id="method-capi_3352a2a4d7e95321"></a>
## `UsefulBuf_CopyOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Dest` | `UsefulBuf` | [in] Destination buffer to copy into. |
| `uOffset` | `size_t` | [in] The byte offset in `Dest` at which to copy to. |
| `Src` | `const_UsefulBufC` | [in] The bytes to copy. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC UsefulBuf_CopyOffset ( UsefulBuf Dest , size_t uOffset , const UsefulBufC Src )
```

Copy one `UsefulBuf` into another at an offset.

Public function -- see UsefulBuf.h

**Result:** Pointer and length of the copy or `NULLUsefulBufC`.

This fails and returns `NULLUsefulBufC` if `offset` is beyond the
size of `Dest.`

This fails and returns `NULLUsefulBufC` if the `Src` length
plus `uOffset` is greater than the length of `Dest.`

The results are undefined if `Dest` and `Src` overlap.

This assumes that there is valid data in `Dest` up to @c
uOffset. The `UsefulBufC` returned starts at the beginning of @c
Dest and goes to `Src.len` @c + `uOffset.`

**Call shape [`UsefulBuf_CopyOffset`](../document.lm2#L8775):**

```lm2
document\binary\qcbor\UsefulBuf_CopyOffset(input_Dest input_uOffset input_Src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-76)

Source: [UsefulBuf.c:73](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L73) · [UsefulBuf.h:502](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L502) · [UsefulBuf.h:523](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L523)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_CopyOffset](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L523)


<a id="method-capi_1f9d7b8469ffcbd8"></a>
## `UsefulBuf_CopyPtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Dest` | `UsefulBuf` | [in,out] The destination buffer to copy into. |
| `ptr` | `const_void_ptr` | [in] The source to copy from. |
| `uLen` | `size_t` | [in] Length of the source; amount to copy. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_CopyPtr ( UsefulBuf Dest , const void * ptr , size_t uLen )
```

Copy a pointer into a `UsefulBuf`.

**Result:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
on failure.

This fails and returns `NULLUsefulBufC` if `uLen` is greater
than `pDest`->len.

Note that like `memcpy`(), the pointers are not checked and this
will crash, rather than return 1 if they are `NULL` or invalid.

**Call shape [`UsefulBuf_CopyPtr`](../document.lm2#L8755):**

```lm2
document\binary\qcbor\UsefulBuf_CopyPtr(input_Dest input_ptr input_uLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1869)

Source: [UsefulBuf.h:558](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L558) · [UsefulBuf.h:574](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L574)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_CopyPtr](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L574)


<a id="method-capi_23e430ef57d7f276"></a>
## `UsefulBuf_FindBytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `BytesToSearch` | `UsefulBufC` | [in] Buffer to search through. |
| `BytesToFind` | `UsefulBufC` | [in] Buffer with bytes to be found. |

**LMX result type:** `size_t`.

```c
size_t UsefulBuf_FindBytes ( UsefulBufC BytesToSearch , UsefulBufC BytesToFind )
```

Find one `UsefulBufC` in another.

Public function -- see UsefulBuf.h

**Result:** Position of found bytes or `SIZE_MAX` if not found.

**Call shape [`UsefulBuf_FindBytes`](../document.lm2#L8457):**

```lm2
document\binary\qcbor\UsefulBuf_FindBytes(input_BytesToSearch input_BytesToFind)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-137)

Source: [UsefulBuf.c:134](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L134) · [UsefulBuf.h:650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L650) · [UsefulBuf.h:658](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L658)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_FindBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L658)


<a id="method-capi_b643648dbec04c9d"></a>
## `UsefulBuf_FromSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szString` | `const_char_ptr` | [in] The string to convert. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_FromSZ ( const char * szString )
```

Convert a NULL-terminated string to a `UsefulBufC`.

UsefulBufC.ptr points to the string so its lifetime must be
maintained.

The terminating \0 (NULL) is NOT included in the length.

**Result:** A `UsefulBufC` struct.

**Call shape [`UsefulBuf_FromSZ`](../document.lm2#L8644):**

```lm2
document\binary\qcbor\UsefulBuf_FromSZ(input_szString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1842)

Source: [UsefulBuf.h:487](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L487) · [UsefulBuf.h:499](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L499)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_FromSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L499)


<a id="method-capi_92847b32252a79db"></a>
## `UsefulBuf_Head`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The buffer to get the head of. |
| `uAmount` | `size_t` | [in] The number of bytes in the head. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Head ( UsefulBufC UB , size_t uAmount )
```

Returns a truncation of a `UsefulBufC`.

**Result:** A `UsefulBufC` that is the head of UB.

**Call shape [`UsefulBuf_Head`](../document.lm2#L8698):**

```lm2
document\binary\qcbor\UsefulBuf_Head(input_UB input_uAmount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1878)

Source: [UsefulBuf.h:579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L579) · [UsefulBuf.h:587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L587)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Head](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L587)


<a id="method-capi_240580e68d9c26ab"></a>
## `UsefulBuf_IsEmpty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBuf` | [in] The `UsefulBuf` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsEmpty ( UsefulBuf UB )
```

Check if a `UsefulBuf` is empty or not.

len 0.  However if a use of `UsefulBuf` needs to make a
distinction then `ptr` should not be `NULL` when the @ref
UsefulBuf is considered empty, but not `NULL.`

**Result:** 1 if it is empty, 0 if not.

An "empty" `UsefulBuf` is one that has a value and can be
considered to be set, but that value is of zero length.  It is
empty when `len` is zero. It doesn't matter what the `ptr` is.

Many uses will not need to clearly distinguish a `NULL` @ref
UsefulBuf from an empty one and can have the `ptr` `NULL` and the

**Call shape [`UsefulBuf_IsEmpty`](../document.lm2#L8497):**

```lm2
document\binary\qcbor\UsefulBuf_IsEmpty(input_UB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1794)

Source: [UsefulBuf.h:355](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L355) · [UsefulBuf.h:372](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L372)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsEmpty](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L372)


<a id="method-capi_e14c215edcdfe043"></a>
## `UsefulBuf_IsEmptyC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The `UsefulBufC` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsEmptyC ( UsefulBufC UB )
```

Check if a `UsefulBufC` is empty or not.

**Result:** 1 if it is empty, 0 if not.

**Call shape [`UsefulBuf_IsEmptyC`](../document.lm2#L8468):**

```lm2
document\binary\qcbor\UsefulBuf_IsEmptyC(input_UB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1800)

Source: [UsefulBuf.h:375](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L375) · [UsefulBuf.h:382](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L382)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsEmptyC](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L382)


<a id="method-capi_ff1bab28f9e7be11"></a>
## `UsefulBuf_IsNULL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBuf` | [in] The UsefulBuf to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsNULL ( UsefulBuf UB )
```

Check if a `UsefulBuf` is `NULLUsefulBuf` or not.

**Result:** 1 if it is `NULLUsefulBuf`, 0 if not.

**Call shape [`UsefulBuf_IsNULL`](../document.lm2#L8504):**

```lm2
document\binary\qcbor\UsefulBuf_IsNULL(input_UB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1782)

Source: [UsefulBuf.h:335](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L335) · [UsefulBuf.h:342](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L342)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsNULL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L342)


<a id="method-capi_c1c0284a609bdf33"></a>
## `UsefulBuf_IsNULLC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The `UsefulBufC` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsNULLC ( UsefulBufC UB )
```

Check if a `UsefulBufC` is `NULLUsefulBufC` or not.

**Result:** 1 if it is `NULLUsefulBufC`, 0 if not.

**Call shape [`UsefulBuf_IsNULLC`](../document.lm2#L8475):**

```lm2
document\binary\qcbor\UsefulBuf_IsNULLC(input_UB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1788)

Source: [UsefulBuf.h:345](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L345) · [UsefulBuf.h:352](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L352)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsNULLC](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L352)


<a id="method-capi_d8e717f5f0a78fda"></a>
## `UsefulBuf_IsNULLOrEmpty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBuf` | [in] The `UsefulBuf` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsNULLOrEmpty ( UsefulBuf UB )
```

Check if a `UsefulBuf` is `NULLUsefulBuf` or empty.

**Result:** 1 if it is either `NULLUsefulBuf` or empty, 0 if not.

**Call shape [`UsefulBuf_IsNULLOrEmpty`](../document.lm2#L8511):**

```lm2
document\binary\qcbor\UsefulBuf_IsNULLOrEmpty(input_UB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1806)

Source: [UsefulBuf.h:385](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L385) · [UsefulBuf.h:392](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsNULLOrEmpty](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L392)


<a id="method-capi_4958fcbcba68b184"></a>
## `UsefulBuf_IsNULLOrEmptyC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The `UsefulBufC` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsNULLOrEmptyC ( UsefulBufC UB )
```

Check if a `UsefulBufC` is `NULLUsefulBufC` or empty.

**Result:** 1 if it is either `NULLUsefulBufC` or empty, 0 if not.

**Call shape [`UsefulBuf_IsNULLOrEmptyC`](../document.lm2#L8482):**

```lm2
document\binary\qcbor\UsefulBuf_IsNULLOrEmptyC(input_UB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1812)

Source: [UsefulBuf.h:395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L395) · [UsefulBuf.h:402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L402)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsNULLOrEmptyC](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L402)


<a id="method-capi_740c9239e8013182"></a>
## `UsefulBuf_IsValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `const_UsefulBufC` | [in] The destination buffer for byte comparison. |
| `uValue` | `uint8_t` | [in] The byte value to compare to. |

**LMX result type:** `size_t`.

```c
size_t UsefulBuf_IsValue ( const UsefulBufC UB , uint8_t uValue )
```

Find first byte that is not a particular byte value.

SIZE_MAX if all bytes are `uValue.`

Note that unlike most comparison functions, 0
does not indicate a successful comparison, so the
test for match is:

UsefulBuf_IsValue(...) == SIZE_MAX

If `UB` is null or empty, there is no match
and 0 is returned.

Public function -- see UsefulBuf.h

**Result:** Offset of first byte that isn't `uValue` or

**Call shape [`UsefulBuf_IsValue`](../document.lm2#L8824):**

```lm2
document\binary\qcbor\UsefulBuf_IsValue(input_UB input_uValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-113)

Source: [UsefulBuf.c:110](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L110) · [UsefulBuf.h:629](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L629) · [UsefulBuf.h:647](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L647)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsValue](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L647)


<a id="method-capi_76db48a509829d46"></a>
## `UsefulBuf_OffsetToPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] A UsefulBuf. |
| `uOffset` | `size_t` | [in] Offset in `pUInBuf.` |

**LMX result type:** `const_void_ptr`.

```c
static inline const void * UsefulBuf_OffsetToPointer ( UsefulBufC UB , size_t uOffset )
```

Convert an offset to a pointer with bounds checking.

**Result:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

**Call shape [`UsefulBuf_OffsetToPointer`](../document.lm2#L8721):**

```lm2
document\binary\qcbor\UsefulBuf_OffsetToPointer(input_UB input_uOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1933)

Source: [UsefulBuf.h:672](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L672) · [UsefulBuf.h:680](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L680)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_OffsetToPointer](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L680)


<a id="method-capi_725fdb1a84fd8a09"></a>
## `UsefulBuf_PointerToOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] A UsefulBuf. |
| `p` | `const_void_ptr` | [in] Pointer to convert to offset. |

**LMX result type:** `size_t`.

```c
static inline size_t UsefulBuf_PointerToOffset ( UsefulBufC UB , const void * p )
```

Convert a pointer to an offset with bounds checking.

**Result:** SIZE_MAX if `p` is out of range, the byte offset if not.

**Call shape [`UsefulBuf_PointerToOffset`](../document.lm2#L8684):**

```lm2
document\binary\qcbor\UsefulBuf_PointerToOffset(input_UB input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1910)

Source: [UsefulBuf.h:661](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L661) · [UsefulBuf.h:669](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L669)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_PointerToOffset](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L669)


<a id="method-capi_4e760c14a9b7c179"></a>
## `UsefulBuf_Set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `UsefulBuf` | [in] The destination buffer to copy into. |
| `value` | `uint8_t` | [in] The value to set the bytes to.  Note that like `memset`(), the pointer in `pDest` is not checked and this will crash if `NULL` or invalid. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Set ( UsefulBuf pDest , uint8_t value )
```

Set all bytes in a `UsefulBuf` to a value, for example to 0.

**Native result:** `UsefulBufC`.

**Call shape [`UsefulBuf_Set`](../document.lm2#L8789):**

```lm2
document\binary\qcbor\UsefulBuf_Set(input_pDest input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1857)

Source: [UsefulBuf.h:546](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L546) · [UsefulBuf.h:555](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L555)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Set](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L555)


<a id="method-capi_bd2e1d39eaa3fdf9"></a>
## `UsefulBuf_Tail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The buffer to get the tail of. |
| `uAmount` | `size_t` | [in] The offset from the start where the tail is to begin. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Tail ( UsefulBufC UB , size_t uAmount )
```

Returns bytes from the end of a `UsefulBufC`.

**Result:** A `UsefulBufC` that is the tail of `UB` or `NULLUsefulBufC`
if `uAmount` is greater than the length of the `UsefulBufC`.

If `UB.ptr` is `NULL`, but `UB.len` is not zero, then the result will
be a `UsefulBufC` with a `NULL` `ptr` and `len` with the length
of the tail.

**Call shape [`UsefulBuf_Tail`](../document.lm2#L8708):**

```lm2
document\binary\qcbor\UsefulBuf_Tail(input_UB input_uAmount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1892)

Source: [UsefulBuf.h:590](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L590) · [UsefulBuf.h:603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L603)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Tail](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L603)


<a id="method-capi_69cbcf69bbae1829"></a>
## `UsefulBuf_Unconst`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UBC` | `const_UsefulBufC` | [in] The `UsefulBuf` to convert. |

**LMX result type:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulBuf_Unconst ( const UsefulBufC UBC )
```

Convert a const `UsefulBufC` to a non-const `UsefulBuf`.

**Result:** A non-const `UsefulBuf` struct.

Use of this is not necessary for the intended use mode of @ref
UsefulBufC and `UsefulBuf`.  In that mode, the `UsefulBuf` is
created to describe a buffer that has not had any data put in
it. Then the data is put in it.  Then a `UsefulBufC` is create
to describe the part with the data in it. This goes from non-const
to const, so this function is not needed.

If the -Wcast-qual warning is enabled, this function can be used to
avoid that warning.

**Call shape [`UsefulBuf_Unconst`](../document.lm2#L8620):**

```lm2
document\binary\qcbor\UsefulBuf_Unconst(input_UBC)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1827)

Source: [UsefulBuf.h:415](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L415) · [UsefulBuf.h:432](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Unconst](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L432)


<a id="method-capi_8aa3c2ed845bd439"></a>
## `UsefulInputBuf_BytesAvailable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uLen` | `size_t` | [in] Number of bytes to check availability for. |

**LMX result type:** `int`.

```c
static int UsefulInputBuf_BytesAvailable ( UsefulInputBuf * pUInBuf , size_t uLen )
```

Check if there are unconsumed bytes.

**Result:** 1 if `uLen` bytes are available after the cursor, and 0 if not.

**Call shape [`UsefulInputBuf_BytesAvailable`](../document.lm2#L13276):**

```lm2
document\binary\qcbor\UsefulInputBuf_BytesAvailable(input_pUInBuf input_uLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2345)

Source: [UsefulBuf.h:1527](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1527) · [UsefulBuf.h:1535](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1535)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_BytesAvailable](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1535)


<a id="method-capi_1ff3f3cbafe681ee"></a>
## `UsefulInputBuf_BytesUnconsumed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `size_t`.

```c
static size_t UsefulInputBuf_BytesUnconsumed ( UsefulInputBuf * pUInBuf )
```

Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.

UsefulInputBuf structure is detected.

**Result:** Number of bytes unconsumed or 0 on error.

Returns 0 if the cursor is invalid or corruption of the

**Call shape [`UsefulInputBuf_BytesUnconsumed`](../document.lm2#L14087):**

```lm2
document\binary\qcbor\UsefulInputBuf_BytesUnconsumed(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2319)

Source: [UsefulBuf.h:1513](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1513) · [UsefulBuf.h:1524](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1524)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_BytesUnconsumed](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1524)


<a id="method-capi_1c6121a2b0dd5203"></a>
## `UsefulInputBuf_GetBufferLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `size_t`.

```c
static inline size_t UsefulInputBuf_GetBufferLength ( UsefulInputBuf * pUInBuf )
```

Gets the input buffer length.

**Result:** The length of the input buffer.

This returns the length of the input buffer set by
UsefulInputBuf_Init() or UsefulInputBuf_SetBufferLength().

**Call shape [`UsefulInputBuf_GetBufferLength`](../document.lm2#L14095):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetBufferLength(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2303)

Source: [UsefulBuf.h:1729](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1729) · [UsefulBuf.h:1739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1739)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetBufferLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1739)


<a id="method-capi_b5256344326e9b1d"></a>
## `UsefulInputBuf_GetByte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `uint8_t`.

```c
static inline uint8_t UsefulInputBuf_GetByte ( UsefulInputBuf * pUInBuf )
```

Get a byte out of the input buffer.

**Result:** The byte.

This consumes 1 byte from the input buffer, returns it and advances
the position cursor by 1.

If there is not 1 byte in the buffer, 0 will be returned for the
byte and the error state is entered. To know if the 0 returned was
in error or the real value, the error state must be checked.  If
possible, put this off until all values are retrieved to have
smaller and simpler code, but if not possible
UsefulInputBuf_GetError() can be called. Also, in the error state
UsefulInputBuf_GetBytes() returns `NULL` *or the `ptr` from
UsefulInputBuf_GetUsefulBuf() is `NULL.`

**Call shape [`UsefulInputBuf_GetByte`](../document.lm2#L14154):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetByte(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2377)

Source: [UsefulBuf.h:1598](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1598) · [UsefulBuf.h:1617](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1617)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetByte](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1617)


<a id="method-capi_2af1126e5036cbb9"></a>
## `UsefulInputBuf_GetBytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uNum` | `size_t` | [in] Number of bytes to get. |

**LMX result type:** `const_void_ptr`.

```c
const void * UsefulInputBuf_GetBytes ( UsefulInputBuf * pUInBuf , size_t uNum )
```

Get pointer to bytes out of the input buffer.

Public function -- see UsefulBuf.h

The core of UsefulInputBuf -- consume bytes without going off end of buffer.

Code Reviewers: THIS FUNCTION DOES POINTER MATH

**Result:** Pointer to bytes.

This consumes `uNum` bytes from the input buffer. This returns a
pointer to the start of the `uNum` bytes.

If there are not `uNum` bytes in the input buffer, `NULL` will be
returned and the error state is entered.

This advances the position cursor by `uNum` bytes.

**Call shape [`UsefulInputBuf_GetBytes`](../document.lm2#L13322):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetBytes(input_pUInBuf input_uNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-455)

Source: [UsefulBuf.c:448](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L448) · [UsefulBuf.h:1560](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1560) · [UsefulBuf.h:1576](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1576)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1576)


<a id="method-capi_504386a0c9c591cd"></a>
## `UsefulInputBuf_GetDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `double`.

```c
static double UsefulInputBuf_GetDouble ( UsefulInputBuf * pUInBuf )
```

Get a double out of the input buffer.

**Result:** The double.

See UsefulInputBuf_GetByte(). This works the same, except it
returns a double and eight bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetDouble`](../document.lm2#L14046):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetDouble(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2535)

Source: [UsefulBuf.h:1681](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1681) · [UsefulBuf.h:1693](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1693)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1693)


<a id="method-capi_2d0dbd661db758ed"></a>
## `UsefulInputBuf_GetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `int`.

```c
static int UsefulInputBuf_GetError ( UsefulInputBuf * pUInBuf )
```

Get the error status.

NULL if the error state has been entered. (The others can't stand
in because they don't return a clearly distinct error value.)

**Result:** 0 if not in the error state, 1 if in the error state.

This returns whether the `UsefulInputBuf` is in the
error state or not.

The error state is entered for one of these reasons:
- Attempt to fetch data past the end of the buffer
- Attempt to seek to a position past the end of the buffer
- Attempt to get data from an uninitialized  or corrupt instance
of `UsefulInputBuf`

Once in the error state, it can only be cleared by calling
UsefulInputBuf_Init().

For many use cases, it is possible to only call this once after all
the `UsefulInputBuf_GetXxxx`() calls have been made.  This is
possible if no reference to the data returned are needed before the
error state is checked.

In some cases UsefulInputBuf_GetUsefulBuf() or
UsefulInputBuf_GetBytes() can stand in for this because they return

**Call shape [`UsefulInputBuf_GetError`](../document.lm2#L14076):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetError(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2544)

Source: [UsefulBuf.h:1697](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1697) · [UsefulBuf.h:1726](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1726)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetError](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1726)


<a id="method-capi_1317c3095427c1ab"></a>
## `UsefulInputBuf_GetFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `float`.

```c
static float UsefulInputBuf_GetFloat ( UsefulInputBuf * pUInBuf )
```

Get a float out of the input buffer.

**Result:** The float.

See UsefulInputBuf_GetByte(). This works the same, except it
returns a float and four bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetFloat`](../document.lm2#L14058):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetFloat(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2527)

Source: [UsefulBuf.h:1666](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1666) · [UsefulBuf.h:1678](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1678)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1678)


<a id="method-capi_eb0e3dc508d72e21"></a>
## `UsefulInputBuf_GetUint16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t UsefulInputBuf_GetUint16 ( UsefulInputBuf * pUInBuf )
```

Get a `uint16_t` out of the input buffer.

**Result:** The `uint16_t.`

See UsefulInputBuf_GetByte(). This works the same, except it returns
a `uint16_t` and two bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetUint16`](../document.lm2#L14114):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetUint16(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2389)

Source: [UsefulBuf.h:1620](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1620) · [UsefulBuf.h:1632](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1632)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetUint16](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1632)


<a id="method-capi_d9ba3a0ce6356a5c"></a>
## `UsefulInputBuf_GetUint32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `uint32_t`.

```c
static uint32_t UsefulInputBuf_GetUint32 ( UsefulInputBuf * pUInBuf )
```

Get a `uint32_t` out of the input buffer.

**Result:** The `uint32_t.`

See UsefulInputBuf_GetByte(). This works the same, except it
returns a `uint32_t` and four bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetUint32`](../document.lm2#L14126):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetUint32(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2427)

Source: [UsefulBuf.h:1635](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1635) · [UsefulBuf.h:1647](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1647)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetUint32](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1647)


<a id="method-capi_2df488b78cacc601"></a>
## `UsefulInputBuf_GetUint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `uint64_t`.

```c
static uint64_t UsefulInputBuf_GetUint64 ( UsefulInputBuf * pUInBuf )
```

Get a `uint64_t` out of the input buffer.

**Result:** The uint64_t.

See UsefulInputBuf_GetByte(). This works the same, except it returns
a `uint64_t` and eight bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetUint64`](../document.lm2#L14138):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetUint64(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2460)

Source: [UsefulBuf.h:1650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1650) · [UsefulBuf.h:1662](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1662)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetUint64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1662)


<a id="method-capi_6e946bb768439007"></a>
## `UsefulInputBuf_GetUsefulBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uNum` | `size_t` | [in] Number of bytes to get. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulInputBuf_GetUsefulBuf ( UsefulInputBuf * pUInBuf , size_t uNum )
```

Get `UsefulBuf` out of the input buffer.

uNum bytes.

If there are not `uNum` bytes in the input buffer, @ref
NULLUsefulBufC will be returned and the error state is entered.

**Result:** A `UsefulBufC` with ptr and length of bytes consumed.

This consumes `uNum` bytes from the input buffer and returns the
pointer and length for them as a `UsefulBufC`. The length
returned will always be `uNum.` The position cursor is advanced by

**Call shape [`UsefulInputBuf_GetUsefulBuf`](../document.lm2#L13307):**

```lm2
document\binary\qcbor\UsefulInputBuf_GetUsefulBuf(input_pUInBuf input_uNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2363)

Source: [UsefulBuf.h:1579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1579) · [UsefulBuf.h:1595](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1595)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetUsefulBuf](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1595)


<a id="method-capi_090b7ece90da8e86"></a>
## `UsefulInputBuf_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `UB` | `UsefulBufC` | [in] The data to parse. |

```c
static inline void UsefulInputBuf_Init ( UsefulInputBuf * pUInBuf , UsefulBufC UB )
```

Initialize the `UsefulInputBuf` structure before use.

**Native result:** `void`.

**Call shape [`UsefulInputBuf_Init`](../document.lm2#L13248):**

```lm2
document\binary\qcbor\UsefulInputBuf_Init(input_pUInBuf input_UB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2289)

Source: [UsefulBuf.h:1477](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1477) · [UsefulBuf.h:1483](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1483)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_Init](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1483)


<a id="method-capi_295e955ec2ea11c5"></a>
## `UsefulInputBuf_OffsetToPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uOffset` | `size_t` | [in] Offset in `pUInBuf.` |

**LMX result type:** `const_void_ptr`.

```c
static const void * UsefulInputBuf_OffsetToPointer ( UsefulInputBuf * pUInBuf , size_t uOffset )
```

Convert an offset to a pointer with bounds checking.

**Result:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

**Call shape [`UsefulInputBuf_OffsetToPointer`](../document.lm2#L13335):**

```lm2
document\binary\qcbor\UsefulInputBuf_OffsetToPointer(input_pUInBuf input_uOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2357)

Source: [UsefulBuf.h:1549](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1549) · [UsefulBuf.h:1557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1557)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_OffsetToPointer](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1557)


<a id="method-capi_f66f3cde0c13c06d"></a>
## `UsefulInputBuf_PointerToOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `p` | `const_void_ptr` | [in] Pointer to convert to offset. |

**LMX result type:** `size_t`.

```c
static size_t UsefulInputBuf_PointerToOffset ( UsefulInputBuf * pUInBuf , const void * p )
```

Convert a pointer to an offset with bounds checking.

**Result:** SIZE_MAX if `p` is out of range, the byte offset if not.

**Call shape [`UsefulInputBuf_PointerToOffset`](../document.lm2#L13262):**

```lm2
document\binary\qcbor\UsefulInputBuf_PointerToOffset(input_pUInBuf input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2351)

Source: [UsefulBuf.h:1538](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1538) · [UsefulBuf.h:1546](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1546)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_PointerToOffset](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1546)


<a id="method-capi_eaf8b62e34182793"></a>
## `UsefulInputBuf_RetrieveUndecodedInput`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `UsefulBufC`.

```c
static UsefulBufC UsefulInputBuf_RetrieveUndecodedInput ( UsefulInputBuf * pUInBuf )
```

Retrieve the undecoded input buffer.

**Result:** The input that was given to UsefulInputBuf_Init().

A simple convenience method, should it be useful to get the original input back.

**Call shape [`UsefulInputBuf_RetrieveUndecodedInput`](../document.lm2#L14034):**

```lm2
document\binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2555)

Source: [UsefulBuf.h:1767](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1767) · [UsefulBuf.h:1776](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1776)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_RetrieveUndecodedInput](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1776)


<a id="method-capi_7c0917e9544d7865"></a>
## `UsefulInputBuf_Seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uPos` | `size_t` | [in] Position to set to.  If the position is off the end of the input buffer, the error state is entered.  Seeking to a valid position in the buffer will not reset the error state. Only re-initialization will do that. |

```c
static void UsefulInputBuf_Seek ( UsefulInputBuf * pUInBuf , size_t uPos )
```

Sets the current position in input buffer.

**Native result:** `void`.

**Call shape [`UsefulInputBuf_Seek`](../document.lm2#L13348):**

```lm2
document\binary\qcbor\UsefulInputBuf_Seek(input_pUInBuf input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2309)

Source: [UsefulBuf.h:1498](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1498) · [UsefulBuf.h:1510](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_Seek](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1510)


<a id="method-capi_95c7ba6872b8f74d"></a>
## `UsefulInputBuf_SetBufferLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uNewLen` | `size_t` | [in] The new length of the input buffer.  This alters the internal remembered length of the input buffer set when UsefulInputBuf_Init() was called.  The new length given here should always be equal to or less than the length given when UsefulInputBuf_Init() was called. Making it larger allows `UsefulInputBuf` to run off the input buffer.  The typical use is to set a length shorter than that when initialized to constrain parsing. If UsefulInputBuf_GetBufferLength() was called before this, then the original length can be restored with another call to this.  This should be used with caution. It is the only |

```c
static void UsefulInputBuf_SetBufferLength ( UsefulInputBuf * pUInBuf , size_t uNewLen )
```

Alters the input buffer length (use with caution).

UsefulInputBuf method that can violate the safety of input
buffer parsing.

**Native result:** `void`.

**Call shape [`UsefulInputBuf_SetBufferLength`](../document.lm2#L13292):**

```lm2
document\binary\qcbor\UsefulInputBuf_SetBufferLength(input_pUInBuf input_uNewLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2550)

Source: [UsefulBuf.h:1742](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1742) · [UsefulBuf.h:1764](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1764)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_SetBufferLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1764)


<a id="method-capi_417b88f3c419c22d"></a>
## `UsefulInputBuf_Tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `size_t`.

```c
static size_t UsefulInputBuf_Tell ( UsefulInputBuf * pUInBuf )
```

Returns current position in input buffer.

**Result:** Integer position of the cursor.

The position that the next bytes will be returned from.

**Call shape [`UsefulInputBuf_Tell`](../document.lm2#L14102):**

```lm2
document\binary\qcbor\UsefulInputBuf_Tell(input_pUInBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2297)

Source: [UsefulBuf.h:1486](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1486) · [UsefulBuf.h:1495](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_Tell](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1495)


<a id="method-capi_158568affc2b0550"></a>
## `UsefulOutBuf_Advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uAmount` | `size_t` | [in] The amount to advance.  This advances the position in the output buffer by `uAmount.` This assumes that the caller has written `uAmount` to the pointer obtained with UsefulOutBuf_GetOutPlace().  Warning: this bypasses the buffer safety provided by UsefulOutBuf! |

```c
void UsefulOutBuf_Advance ( UsefulOutBuf * pUOutBuf , size_t uAmount )
```

Advance the amount output assuming it was written by the caller.

Public function for advancing data length. See qcbor/UsefulBuf.h

**Native result:** `void`.

**Call shape [`UsefulOutBuf_Advance`](../document.lm2#L13551):**

```lm2
document\binary\qcbor\UsefulOutBuf_Advance(input_pUOutBuf input_uAmount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-329)

Source: [UsefulBuf.c:326](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L326) · [UsefulBuf.h:1343](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1343) · [UsefulBuf.h:1358](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1358)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_Advance](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1358)


<a id="method-capi_3547bba9b6f8d936"></a>
## `UsefulOutBuf_AppendByte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `byte` | `uint8_t` | [in] Bytes to append.  See UsefulOutBuf_InsertByte() for details. This does the same with the insertion point at the end of the valid data. |

```c
static inline void UsefulOutBuf_AppendByte ( UsefulOutBuf * pUOutBuf , uint8_t byte )
```

Append a byte to the `UsefulOutBuf`

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendByte`](../document.lm2#L13668):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendByte(input_pUOutBuf input_byte)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2199)

Source: [UsefulBuf.h:1161](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1161) · [UsefulBuf.h:1170](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1170)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendByte](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1170)


<a id="method-capi_628d1844a1850c99"></a>
## `UsefulOutBuf_AppendData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `pBytes` | `const_void_ptr` | [in] Pointer to bytes to append. |
| `uLen` | `size_t` | [in] Length of `pBytes` to append.  See UsefulOutBuf_InsertData() for details. This does the same with the insertion point at the end of the valid data. |

```c
static inline void UsefulOutBuf_AppendData ( UsefulOutBuf * pUOutBuf , const void * pBytes , size_t uLen )
```

Append bytes to the `UsefulOutBuf`.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendData`](../document.lm2#L13462):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendData(input_pUOutBuf input_pBytes input_uLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2179)

Source: [UsefulBuf.h:1136](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1136) · [UsefulBuf.h:1146](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendData](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1146)


<a id="method-capi_43b50ed29bf0b49d"></a>
## `UsefulOutBuf_AppendDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `d` | `double` | [in] `double` to append.  See UsefulOutBuf_InsertDouble() for details. This does the same with the insertion point at the end of the valid data.  The double will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendDouble ( UsefulOutBuf * pUOutBuf , double d )
```

Append a `double` to the `UsefulOutBuf`

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendDouble`](../document.lm2#L13492):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendDouble(input_pUOutBuf input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2234)

Source: [UsefulBuf.h:1235](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1235) · [UsefulBuf.h:1246](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1246)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1246)


<a id="method-capi_92ff907c5b7ee3e9"></a>
## `UsefulOutBuf_AppendFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `f` | `float` | [in] `float` to append.  See UsefulOutBuf_InsertFloat() for details. This does the same with the insertion point at the end of the valid data.  The float will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendFloat ( UsefulOutBuf * pUOutBuf , float f )
```

Append a `float` to the `UsefulOutBuf`

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendFloat`](../document.lm2#L13521):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendFloat(input_pUOutBuf input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2227)

Source: [UsefulBuf.h:1220](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1220) · [UsefulBuf.h:1231](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1231)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1231)


<a id="method-capi_135389ac075ec40d"></a>
## `UsefulOutBuf_AppendString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `szString` | `const_char_ptr` | [in] NULL-terminated string to append. |

```c
static inline void UsefulOutBuf_AppendString ( UsefulOutBuf * pUOutBuf , const char * szString )
```

Append a NULL-terminated string to the `UsefulOutBuf`

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendString`](../document.lm2#L13416):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendString(input_pUOutBuf input_szString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2188)

Source: [UsefulBuf.h:1151](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1151) · [UsefulBuf.h:1157](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1157)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1157)


<a id="method-capi_020a5200f25c469d"></a>
## `UsefulOutBuf_AppendUint16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger16` | `uint16_t` | [in] Integer to append.  See UsefulOutBuf_InsertUint16() for details. This does the same with the insertion point at the end of the valid data.  The integer will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendUint16 ( UsefulOutBuf * pUOutBuf , uint16_t uInteger16 )
```

Append an integer to the `UsefulOutBuf`

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendUint16`](../document.lm2#L13579):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendUint16(input_pUOutBuf input_uInteger16)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2206)

Source: [UsefulBuf.h:1174](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1174) · [UsefulBuf.h:1185](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1185)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendUint16](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1185)


<a id="method-capi_a5e96707dee58d99"></a>
## `UsefulOutBuf_AppendUint32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger32` | `uint32_t` | [in] Integer to append.  See UsefulOutBuf_InsertUint32() for details. This does the same with the insertion point at the end of the valid data.  The integer will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendUint32 ( UsefulOutBuf * pUOutBuf , uint32_t uInteger32 )
```

Append an integer to the `UsefulOutBuf`

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendUint32`](../document.lm2#L13609):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendUint32(input_pUOutBuf input_uInteger32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2212)

Source: [UsefulBuf.h:1189](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1189) · [UsefulBuf.h:1200](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1200)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendUint32](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1200)


<a id="method-capi_43f3c6950eea39d3"></a>
## `UsefulOutBuf_AppendUint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger64` | `uint64_t` | [in] Integer to append.  See UsefulOutBuf_InsertUint64() for details. This does the same with the insertion point at the end of the valid data.  The integer will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendUint64 ( UsefulOutBuf * pUOutBuf , uint64_t uInteger64 )
```

Append an integer to the `UsefulOutBuf`

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendUint64`](../document.lm2#L13639):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendUint64(input_pUOutBuf input_uInteger64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2219)

Source: [UsefulBuf.h:1204](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1204) · [UsefulBuf.h:1215](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendUint64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1215)


<a id="method-capi_878181554c338cce"></a>
## `UsefulOutBuf_AppendUsefulBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `NewData` | `UsefulBufC` | [in] The `UsefulBuf` with the bytes to append.  See UsefulOutBuf_InsertUsefulBuf() for details. This does the same with the insertion point at the end of the valid data. |

```c
static inline void UsefulOutBuf_AppendUsefulBuf ( UsefulOutBuf * pUOutBuf , UsefulBufC NewData )
```

Append a `UsefulBuf` into the `UsefulOutBuf`.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendUsefulBuf`](../document.lm2#L13390):**

```lm2
document\binary\qcbor\UsefulOutBuf_AppendUsefulBuf(input_pUOutBuf input_NewData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2171)

Source: [UsefulBuf.h:1123](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1123) · [UsefulBuf.h:1132](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1132)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AppendUsefulBuf](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1132)


<a id="method-capi_d9044b9d41ffac7d"></a>
## `UsefulOutBuf_AtStart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `int`.

```c
static inline int UsefulOutBuf_AtStart ( UsefulOutBuf * pUOutBuf )
```

Returns whether any data has been added to the `UsefulOutBuf`.

**Result:** 1 if output position is at start, 0 if not.

**Call shape [`UsefulOutBuf_AtStart`](../document.lm2#L14202):**

```lm2
document\binary\qcbor\UsefulOutBuf_AtStart(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1991)

Source: [UsefulBuf.h:942](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L942) · [UsefulBuf.h:949](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L949)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_AtStart](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L949)


<a id="method-capi_d9d6ac398d215cb9"></a>
## `UsefulOutBuf_CopyOut`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `Dest` | `UsefulBuf` | [out] The destination buffer to copy into. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_CopyOut ( UsefulOutBuf * pUOutBuf , UsefulBuf Dest )
```

Copies the valid data into a supplied buffer

Public function -- see UsefulBuf.h

Copy out the data accumulated in to the output buffer.

**Result:** Pointer and length of copied data or `NULLUsefulBufC`
if it will not fit in the `Dest` buffer or the error
state was entered.

This is the same as UsefulOutBuf_OutUBuf() except it copies the
data to `Dest.`

**Call shape [`UsefulOutBuf_CopyOut`](../document.lm2#L13363):**

```lm2
document\binary\qcbor\UsefulOutBuf_CopyOut(input_pUOutBuf input_Dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-407)

Source: [UsefulBuf.c:402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L402) · [UsefulBuf.h:1379](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1379) · [UsefulBuf.h:1392](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_CopyOut](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1392)


<a id="method-capi_3013db0c49bfb591"></a>
## `UsefulOutBuf_GetEndPosition`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `size_t`.

```c
static inline size_t UsefulOutBuf_GetEndPosition ( UsefulOutBuf * pUOutBuf )
```

Returns position of end of data in the `UsefulOutBuf`.

**Result:** position of end of data.

On a freshly initialized `UsefulOutBuf` with no data added, this
will return 0. After 10 bytes have been added, it will return 10
and so on.

Generally, there is no need to call this for most uses of @ref
UsefulOutBuf.

**Call shape [`UsefulOutBuf_GetEndPosition`](../document.lm2#L14234):**

```lm2
document\binary\qcbor\UsefulOutBuf_GetEndPosition(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1985)

Source: [UsefulBuf.h:925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L925) · [UsefulBuf.h:939](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_GetEndPosition](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L939)


<a id="method-capi_3e8da9021385465d"></a>
## `UsefulOutBuf_GetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `int`.

```c
static inline int UsefulOutBuf_GetError ( UsefulOutBuf * pUOutBuf )
```

Returns the current error status.

**Result:** 0 if all OK, 1 on error.

This returns the error status since a call to either
UsefulOutBuf_Reset() of UsefulOutBuf_Init().  Once a `UsefulOutBuf`
goes into the error state, it will stay until one of those
functions is called.

Possible error conditions are:
- bytes to be inserted will not fit
- insertion point is out of buffer or past valid data
- current position is off end of buffer (probably corrupted or uninitialized)
- detect corruption / uninitialized by bad magic number

**Call shape [`UsefulOutBuf_GetError`](../document.lm2#L14213):**

```lm2
document\binary\qcbor\UsefulOutBuf_GetError(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2242)

Source: [UsefulBuf.h:1251](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1251) · [UsefulBuf.h:1269](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1269)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_GetError](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1269)


<a id="method-capi_10d674f84e16eeaa"></a>
## `UsefulOutBuf_GetOutPlace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulOutBuf_GetOutPlace ( UsefulOutBuf * pUOutBuf )
```

Returns pointer and length of the output buffer not yet used.

**Result:** pointer and length of output buffer not used.

This is an escape that allows the caller to write directly
to the output buffer without any checks. This doesn't
change the output buffer or state. It just returns a pointer
and length of the bytes remaining.

This is useful to avoid having the bytes to be added all
in a contiguous buffer. Its use can save memory. A good
example is in the COSE encrypt implementation where
the output of the symmetric cipher can go directly
into the output buffer, rather than having to go into
an intermediate buffer.

See UsefulOutBuf_Advance() which is used to tell
UsefulOutBuf how much was written.

Warning: this bypasses the buffer safety provided by
UsefulOutBuf!

**Call shape [`UsefulOutBuf_GetOutPlace`](../document.lm2#L14172):**

```lm2
document\binary\qcbor\UsefulOutBuf_GetOutPlace(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2266)

Source: [UsefulBuf.h:1314](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1314) · [UsefulBuf.h:1340](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1340)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_GetOutPlace](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1340)


<a id="method-capi_06369861423ea7f4"></a>
## `UsefulOutBuf_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [out] The `UsefulOutBuf` to initialize. |
| `Storage` | `UsefulBuf` | [in] Buffer to output into.  This initializes the `UsefulOutBuf` with storage, sets the current position to the beginning of the buffer and clears the error state.  See `SizeCalculateUsefulBuf` for instructions on how to initialize a `UsefulOutBuf` to calculate the size that would be output without actually outputting.  This must be called before the `UsefulOutBuf` is used. |

```c
void UsefulOutBuf_Init ( UsefulOutBuf * pUOutBuf , UsefulBuf Storage )
```

Initialize and supply the actual output buffer.

Public function -- see UsefulBuf.h

Code Reviewers: THIS FUNCTION DOES POINTER MATH

**Native result:** `void`.

**Call shape [`UsefulOutBuf_Init`](../document.lm2#L13377):**

```lm2
document\binary\qcbor\UsefulOutBuf_Init(input_pUOutBuf input_Storage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-162)

Source: [UsefulBuf.c:157](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L157) · [UsefulBuf.h:879](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L879) · [UsefulBuf.h:895](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_Init](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L895)


<a id="method-capi_f169a66743292d86"></a>
## `UsefulOutBuf_InsertByte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the UsefulOutBuf. |
| `byte` | `uint8_t` | [in] Bytes to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a single byte is to be inserted. |

```c
static inline void UsefulOutBuf_InsertByte ( UsefulOutBuf * pUOutBuf , uint8_t byte , size_t uPos )
```

Insert a byte into the `UsefulOutBuf`.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertByte`](../document.lm2#L13683):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertByte(input_pUOutBuf input_byte input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2019)

Source: [UsefulBuf.h:1021](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1021) · [UsefulBuf.h:1031](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1031)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertByte](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1031)


<a id="method-capi_aac6a6d14cfea7cc"></a>
## `UsefulOutBuf_InsertData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `pBytes` | `const_void_ptr` | [in] Pointer to the bytes to insert |
| `uLen` | `size_t` | [in] Length of the bytes to insert |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a pointer and length is passed in rather than an |

```c
static inline void UsefulOutBuf_InsertData ( UsefulOutBuf * pUOutBuf , const void * pBytes , size_t uLen , size_t uPos )
```

Insert a data buffer into the `UsefulOutBuf`.

UsefulBufC.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertData`](../document.lm2#L13479):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertData(input_pUOutBuf input_pBytes input_uLen input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1997)

Source: [UsefulBuf.h:991](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L991) · [UsefulBuf.h:1003](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1003)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertData](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1003)


<a id="method-capi_a9bb2aaad58365c0"></a>
## `UsefulOutBuf_InsertDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `d` | `double` | [in] `double`  to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a `double` is to be inserted.  The `double` will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertDouble ( UsefulOutBuf * pUOutBuf , double d , size_t uPos )
```

Insert a `double` into the `UsefulOutBuf`.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertDouble`](../document.lm2#L13508):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertDouble(input_pUOutBuf input_d input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2162)

Source: [UsefulBuf.h:1105](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1105) · [UsefulBuf.h:1117](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1117)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1117)


<a id="method-capi_6c88abef91a03ab9"></a>
## `UsefulOutBuf_InsertFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `f` | `float` | [in] `float` to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a `float` is to be inserted.  The `float` will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertFloat ( UsefulOutBuf * pUOutBuf , float f , size_t uPos )
```

Insert a `float` into the `UsefulOutBuf`.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertFloat`](../document.lm2#L13537):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertFloat(input_pUOutBuf input_f input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2154)

Source: [UsefulBuf.h:1088](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1088) · [UsefulBuf.h:1100](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1100)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1100)


<a id="method-capi_2aaf62a764bd359c"></a>
## `UsefulOutBuf_InsertString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `szString` | `const_char_ptr` | [in] NULL-terminated string to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert. |

```c
static inline void UsefulOutBuf_InsertString ( UsefulOutBuf * pUOutBuf , const char * szString , size_t uPos )
```

Insert a NULL-terminated string into the UsefulOutBuf.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertString`](../document.lm2#L13430):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertString(input_pUOutBuf input_szString input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2007)

Source: [UsefulBuf.h:1009](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1009) · [UsefulBuf.h:1016](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1016)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1016)


<a id="method-capi_623b83dc39a1f833"></a>
## `UsefulOutBuf_InsertUint16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger16` | `uint16_t` | [in] Integer to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a two-byte integer is to be inserted.  The integer will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertUint16 ( UsefulOutBuf * pUOutBuf , uint16_t uInteger16 , size_t uPos )
```

Insert a 16-bit integer into the `UsefulOutBuf`.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertUint16`](../document.lm2#L13595):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertUint16(input_pUOutBuf input_uInteger16 input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2027)

Source: [UsefulBuf.h:1036](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1036) · [UsefulBuf.h:1048](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1048)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertUint16](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1048)


<a id="method-capi_b33894a3c4c3c0b3"></a>
## `UsefulOutBuf_InsertUint32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger32` | `uint32_t` | [in] Integer to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a four-byte integer is to be inserted.  The integer will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertUint32 ( UsefulOutBuf * pUOutBuf , uint32_t uInteger32 , size_t uPos )
```

Insert a 32-bit integer into the `UsefulOutBuf`.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertUint32`](../document.lm2#L13625):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertUint32(input_pUOutBuf input_uInteger32 input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2059)

Source: [UsefulBuf.h:1053](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1053) · [UsefulBuf.h:1065](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1065)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertUint32](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1065)


<a id="method-capi_931f2cbf7894f92a"></a>
## `UsefulOutBuf_InsertUint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger64` | `uint64_t` | [in] Integer to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being an eight-byte integer is to be inserted.  The integer will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertUint64 ( UsefulOutBuf * pUOutBuf , uint64_t uInteger64 , size_t uPos )
```

Insert a 64-bit integer into the `UsefulOutBuf`.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertUint64`](../document.lm2#L13655):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertUint64(input_pUOutBuf input_uInteger64 input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2093)

Source: [UsefulBuf.h:1070](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1070) · [UsefulBuf.h:1082](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1082)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertUint64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1082)


<a id="method-capi_a6ae11544afc013f"></a>
## `UsefulOutBuf_InsertUsefulBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `NewData` | `UsefulBufC` | [in] The bytes to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert. |

```c
void UsefulOutBuf_InsertUsefulBuf ( UsefulOutBuf * pUOutBuf , UsefulBufC NewData , size_t uPos )
```

Inserts bytes into the `UsefulOutBuf`.

NewData is the pointer and length for the bytes to be added to
the output buffer. There must be room in the output buffer for all
of `NewData` or an error will occur.

The insertion point must be between 0 and the current valid
data. If not, an error will occur. Appending data to the output
buffer is achieved by inserting at the end of the valid data. This
can be retrieved by calling UsefulOutBuf_GetEndPosition().

When insertion is performed, the bytes between the insertion point
and the end of data previously added to the output buffer are slid
to the right to make room for the new data.

Overlapping buffers are OK. `NewData` can point to data in the
output buffer.

NewData.len may be 0 in which case nothing will be inserted.

If an error occurs, an error state is set in the @ref
UsefulOutBuf. No error is returned.  All subsequent attempts to add
data will do nothing.

The intended use is that all additions are made without checking
for an error. The error will be taken into account when
UsefulOutBuf_OutUBuf() returns `NullUsefulBufC.`
UsefulOutBuf_GetError() can also be called to check for an error.

Public function -- see UsefulBuf.h

The core of UsefulOutBuf -- put some bytes in the buffer without writing off
the end of it.

Code Reviewers: THIS FUNCTION DOES POINTER MATH

This function inserts the source buffer, NewData, into the destination
buffer, me->UB.ptr.

Destination is represented as:
me->UB.ptr -- start of the buffer
me->UB.len -- size of the buffer UB.ptr
me->data_len -- length of value data in UB

Source is data:
NewData.ptr -- start of source buffer
NewData.len -- length of source buffer

Insertion point:
uInsertionPos.

Steps:

0. Corruption checks on UsefulOutBuf

1. Figure out if the new data will fit or not

2. Is insertion position in the range of valid data?

3. If insertion point is not at the end, slide data to the right of the
insertion point to the right

4. Put the new data in at the insertion position.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertUsefulBuf`](../document.lm2#L13404):**

```lm2
document\binary\qcbor\UsefulOutBuf_InsertUsefulBuf(input_pUOutBuf input_NewData input_uPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-224)

Source: [UsefulBuf.c:187](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L187) · [UsefulBuf.h:952](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L952) · [UsefulBuf.h:986](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L986)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_InsertUsefulBuf](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L986)


<a id="method-capi_18ecc524cbac5131"></a>
## `UsefulOutBuf_IsBufferNULL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf` |

**LMX result type:** `int`.

```c
static inline int UsefulOutBuf_IsBufferNULL ( UsefulOutBuf * pUOutBuf )
```

Returns 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

**Result:** 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

Giving a `NULL` output buffer to UsefulOutBuf_Init() is used when
just calculating the length of the encoded data.

**Call shape [`UsefulOutBuf_IsBufferNULL`](../document.lm2#L14221):**

```lm2
document\binary\qcbor\UsefulOutBuf_IsBufferNULL(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2260)

Source: [UsefulBuf.h:1301](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1301) · [UsefulBuf.h:1311](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1311)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_IsBufferNULL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1311)


<a id="method-capi_810db30a2202313c"></a>
## `UsefulOutBuf_OutUBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_OutUBuf ( UsefulOutBuf * pUOutBuf )
```

Returns the resulting valid data in a UsefulOutBuf

NULLUsefulBufC if there was an error adding data.

The storage for the returned data is the `Storage` parameter
passed to UsefulOutBuf_Init(). See also UsefulOutBuf_CopyOut().

This can be called anytime and many times to get intermediate
results. It doesn't change the data or reset the current position,
so further data can be added.

Public function -- see UsefulBuf.h

**Result:** The valid data in `UsefulOutBuf` or

**Call shape [`UsefulOutBuf_OutUBuf`](../document.lm2#L14191):**

```lm2
document\binary\qcbor\UsefulOutBuf_OutUBuf(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-387)

Source: [UsefulBuf.c:384](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L384) · [UsefulBuf.h:1361](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1361) · [UsefulBuf.h:1376](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1376)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_OutUBuf](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1376)


<a id="method-capi_cd1f87281ac2aeb8"></a>
## `UsefulOutBuf_Reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`  This sets the amount of data in the output buffer to none and clears the error state.  The output buffer is still the same one and size as from the UsefulOutBuf_Init() call.  This doesn't zero the data, just resets to 0 bytes of valid data. |

```c
static inline void UsefulOutBuf_Reset ( UsefulOutBuf * pUOutBuf )
```

Reset a `UsefulOutBuf` for re use.

**Native result:** `void`.

**Call shape [`UsefulOutBuf_Reset`](../document.lm2#L14253):**

```lm2
document\binary\qcbor\UsefulOutBuf_Reset(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1978)

Source: [UsefulBuf.h:909](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L909) · [UsefulBuf.h:922](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L922)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_Reset](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L922)


<a id="method-capi_7a331a9f0c70b06c"></a>
## `UsefulOutBuf_RetrieveOutputStorage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] The encoding context. |

**LMX result type:** `UsefulBuf`.

```c
static UsefulBuf UsefulOutBuf_RetrieveOutputStorage ( UsefulOutBuf * pUOutBuf )
```

Retrieve the storage buffer passed in to UsefulOutBuf_Init().

**Result:** The output storage buffer passed to UsefulOutBuf_Init().

This doesn't give any information about how much has been encoded
or the error state. It just returns the exact `UsefulOutBuf` given
to UsefulOutBuf_Init().

**Call shape [`UsefulOutBuf_RetrieveOutputStorage`](../document.lm2#L14180):**

```lm2
document\binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2281)

Source: [UsefulBuf.h:1411](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1411) · [UsefulBuf.h:1422](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1422)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_RetrieveOutputStorage](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1422)


<a id="method-capi_6c47d7af4008f724"></a>
## `UsefulOutBuf_RoomLeft`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `size_t`.

```c
static inline size_t UsefulOutBuf_RoomLeft ( UsefulOutBuf * pUOutBuf )
```

Returns number of bytes unused used in the output buffer.

**Result:** Number of unused bytes or zero.

Because of the error handling strategy and checks in
UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
this.

**Call shape [`UsefulOutBuf_RoomLeft`](../document.lm2#L14242):**

```lm2
document\binary\qcbor\UsefulOutBuf_RoomLeft(input_pUOutBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2248)

Source: [UsefulBuf.h:1272](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1272) · [UsefulBuf.h:1283](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1283)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_RoomLeft](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1283)


<a id="method-capi_51f10a6b22e2793d"></a>
## `UsefulOutBuf_SubString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uStart` | `const_size_t` | [in] Offset of start of substring. |
| `uLen` | `const_size_t` | [in] Length of substring.  This is the same as UsefulOutBuf_OutUBuf(), but returns a substring. `NULLUsefulBufC` is returned if the requested substring is off the end of the output bytes or if in error state. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_SubString ( UsefulOutBuf * pUOutBuf , const size_t uStart , const size_t uLen )
```

Return a substring of the output data.

Public function -- see UsefulBuf.h

Code Reviewers: THIS FUNCTION DOES POINTER MATH

**Native result:** `UsefulBufC`.

**Call shape [`UsefulOutBuf_SubString`](../document.lm2#L13447):**

```lm2
document\binary\qcbor\UsefulOutBuf_SubString(input_pUOutBuf input_uStart input_uLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [UsefulBuf.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-422)

Source: [UsefulBuf.c:417](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L417) · [UsefulBuf.h:1395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1395) · [UsefulBuf.h:1406](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1406)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_SubString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1406)


<a id="method-capi_03a3139762255a69"></a>
## `UsefulOutBuf_WillItFit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf` |
| `uLen` | `size_t` | [in] Number of bytes for which to check |

**LMX result type:** `int`.

```c
static inline int UsefulOutBuf_WillItFit ( UsefulOutBuf * pUOutBuf , size_t uLen )
```

Returns 1 if some number of bytes will fit in the `UsefulOutBuf`.

**Result:** 1 if `uLen` bytes will fit, 0 if not.

Because of the error handling strategy and checks in
UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
this.

**Call shape [`UsefulOutBuf_WillItFit`](../document.lm2#L13565):**

```lm2
document\binary\qcbor\UsefulOutBuf_WillItFit(input_pUOutBuf input_uLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [UsefulBuf.h:2254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2254)

Source: [UsefulBuf.h:1286](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1286) · [UsefulBuf.h:1298](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1298)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_WillItFit](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1298)


<a id="method-capi_613a46034d7a217c"></a>
## `qcbor_err_to_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uErr` | `QCBORError` | [in] The error code. |

**LMX result type:** `const_char_ptr`.

```c
const char * qcbor_err_to_str ( QCBORError uErr )
```

Get string describing an error code.

**Result:** NULL-terminated string describing error or "Unidentified
error" if the error is not known.

This is not thread-safe because it uses a static buffer
for formatting, but this is only a diagnostic and the only
consequence is the wrong description.

**Call shape [`qcbor_err_to_str`](../document.lm2#L8349):**

```lm2
document\binary\qcbor\qcbor_err_to_str(input_uErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qcbor_err_to_str.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_err_to_str.c&lang=en#line-22)

Source: [qcbor_common.h:570](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_common.h#L570) · [qcbor_common.h:583](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_common.h#L583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)
