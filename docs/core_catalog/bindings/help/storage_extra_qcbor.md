# storage_extra:qcbor — method reference

Pinned source version: `1.7.0 header/CMake version at pinned snapshot`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `QCBORDecode_GetNthTag`

Read hexadecimal CBOR bytes `D9 03 E8 01` with `QCBORDecode_GetNext`. The last byte encodes the integer 1. Retrieve its first tag separately.

```lm2
FirstTag:
    context :@document.binary\qcbor\QCBORDecodeContext
    const: item :@document.binary\qcbor\QCBORItem
    return: uint64_t
    run:
        index :uint32_t 0
        return: document.binary\qcbor\QCBORDecode_GetNthTag(context item index)
```

The tag number is 1000. An application can use the tag to decide how to interpret the number.

[`QCBORDecode_GetNthTag`](#method-capi_d5ae757195ca7bc1)

## Practical examples

- [Write and read a CBOR array with QCBOR](#scenario-more_data_qcbor_array)

## Function examples

[`QCBOREncode_FinishGetSize`](#worked-capi_a540d99b5d4e2cfc) · [`QCBOREncode_OpenMapIndefiniteLength`](#worked-capi_f5c16c4e87434922) · [`UsefulBuf_FindBytes`](#worked-capi_23e430ef57d7f276) · [`UsefulInputBuf_BytesUnconsumed`](#worked-capi_1ff3f3cbafe681ee)

[`UsefulInputBuf_GetBufferLength`](#worked-capi_1c6121a2b0dd5203) · [`UsefulInputBuf_GetBytes`](#worked-capi_2af1126e5036cbb9)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_68f759436cc20ed5"></a>
## `QCBORDecode_EndCheck`

Tell whether cursor is at end of the input.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_EndCheck ( QCBORDecodeContext * pCtx )
```

**Result:** Error code possibly indicating end of input.

This returns the same as QCBORDecode_GetError() except that @ref
QCBOR_ERR_NO_MORE_ITEMS is returned if the travseral cursor is at
the end of the CBOR input bytes (not the end of an entered array or
map).

**Call shape [`QCBORDecode_EndCheck`](../document.lm2#L13901):**

```lm2
document.binary\qcbor\QCBORDecode_EndCheck(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3218)

Source: [qcbor_decode.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3214) · [qcbor_decode.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1113) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892) · [qcbor_decode.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1126) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_a6c23271a94b39e4"></a>
## `QCBORDecode_EnterArray`

Enter an array for decoding in bounded mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItem` | `@QCBORItem` | [out] The optionally returned QCBORItem that has the label and tags for the array. May be `NULL` (and usually is).  This enters an array for decoding in bounded mode. The items in the array are decoded in order the same as when not in bounded mode, but the decoding will not proceed past the end or the array.  The typical way to iterate over items in an array is to call QCBORDecode_VGetNext() until QCBORDecode_GetError() returns |

```c
static void QCBORDecode_EnterArray ( QCBORDecodeContext * pCtx , QCBORItem * pItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterArray`](../document.lm2#L10369):**

```lm2
document.binary\qcbor\QCBORDecode_EnterArray(input_pCtx input_pItem)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2256) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

Source: [qcbor_spiffy_decode.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-650) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358) · [qcbor_spiffy_decode.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-705) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_84785822a1b275a1"></a>
## `QCBORDecode_EnterArrayFromMapN`

Public function, see header qcbor/qcbor_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uLabel` | `int64_t` | Integer key selecting the CBOR map entry to decode. † |

```c
void QCBORDecode_EnterArrayFromMapN ( QCBORDecodeContext * pMe , int64_t uLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterArrayFromMapN`](../document.lm2#L9778):**

```lm2
document.binary\qcbor\QCBORDecode_EnterArrayFromMapN(input_pMe input_uLabel)
```

**C implementation:** [qcbor_decode.c:4116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4116)

Source: [qcbor_decode.c:4112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4112) · [qcbor_spiffy_decode.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-708) · [LMX adapter: document.lm2:9771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9771) · [qcbor_decode.c:4112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4112)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_72788ab6dad08ce3"></a>
## `QCBORDecode_EnterArrayFromMapSZ`

Public function, see header qcbor/qcbor_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
void QCBORDecode_EnterArrayFromMapSZ ( QCBORDecodeContext * pMe , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterArrayFromMapSZ`](../document.lm2#L9234):**

```lm2
document.binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(input_pMe input_szLabel)
```

**C implementation:** [qcbor_decode.c:4131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4131)

Source: [qcbor_decode.c:4127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4127) · [qcbor_spiffy_decode.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-711) · [LMX adapter: document.lm2:9227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9227)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_2928f73f1a1cb071"></a>
## `QCBORDecode_EnterBstrWrapped`

Decode some byte-string wrapped CBOR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pBstr` | `@UsefulBufC` | [out] Pointer and length of byte-string wrapped CBOR (optional).  This is for use on some CBOR that has been wrapped in a byte string. There are several ways that this can occur.  First is tag 24 and tag 63. Tag 24 wraps a single CBOR data item and 63 a CBOR sequence.  This implementation doesn't distinguish between the two (it would be more code and doesn't seem important).  The `Tag`-Usage discussion on the tag requirement applies here just the same as any other tag.  In other cases, CBOR is wrapped in a byte string, but it is identified as CBOR by other means. The contents of a COSE payload are one example of that. They can be identified by the COSE content type, or they can be identified as CBOR indirectly by the protocol that uses COSE. for example, if a blob of CBOR is identified as a CWT, then the COSE payload is CBOR.  To enter into CBOR of this type use the `QCBOR_TAG_REQUIREMENT_NOT_A_TAG` as the \c uTagRequirement argument.  Note that byte string wrapped CBOR can also be decoded by getting the byte string with QCBORDecode_GetItem() or QCBORDecode_GetByteString() and feeding it into another instance of QCBORDecode. Doing it with this function has the advantage of using less memory as another instance of QCBORDecode is not necessary.  When the wrapped CBOR is entered with this function, the pre-order traversal and such are bounded to the wrapped CBOR. QCBORDecode_ExitBstrWrapped() must be called to resume processing CBOR outside the wrapped CBOR.  This does not work on indefinite-length strings. The error `QCBOR_ERR_CANNOT_ENTER_ALLOCATED_STRING` will be set.  If `pBstr` is not `NULL` the pointer and length of the wrapped CBOR will be returned. This is usually not needed, but sometimes useful, particularly in the case of verifying signed data like the COSE payload. This is usually the pointer and length of the data is that is hashed or MACed.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See also QCBORDecode_ExitBstrWrapped(), QCBORDecode_EnterMap() and QCBORDecode_EnterArray(). |

```c
void QCBORDecode_EnterBstrWrapped ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pBstr )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterBstrWrapped`](../document.lm2#L10926):**

```lm2
document.binary\qcbor\QCBORDecode_EnterBstrWrapped(input_pCtx input_uTagRequirement input_pBstr)
```

**C implementation:** [qcbor_decode.c:4451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4451)

Source: [qcbor_spiffy_decode.h:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1950) · [LMX adapter: document.lm2:10899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10899) · [qcbor_spiffy_decode.h:2002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2002) · [LMX adapter: document.lm2:10899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10899)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBORDecode_EnterBstrWrappedFromMapN`](../document.lm2#L10135):**

```lm2
document.binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(input_pCtx input_nLabel input_uTagRequirement input_pBstr)
```

**C implementation:** [qcbor_decode.c:4467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4467)

Source: [qcbor_spiffy_decode.h:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2007) · [LMX adapter: document.lm2:10125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10125)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_b37ed48811b60e79"></a>
## `QCBORDecode_EnterBstrWrappedFromMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pBstr` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_EnterBstrWrappedFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pBstr )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterBstrWrappedFromMapSZ`](../document.lm2#L9584):**

```lm2
document.binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pBstr)
```

**C implementation:** [qcbor_decode.c:4483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4483)

Source: [qcbor_spiffy_decode.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2013) · [LMX adapter: document.lm2:9574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9574)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_68d6dd2a23e4c6ca"></a>
## `QCBORDecode_EnterMap`

Enter a map for decoding and searching.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItem` | `@QCBORItem` | [out] The optionally returned QCBORItem that has the label and tags for the map. May be `NULL` (and usually is).  The next item in the CBOR input must be map or this sets an error.  This puts the decoder in bounded mode which narrows decoding to the map entered and enables getting items by label.  All items in the map must be well-formed to be able to search it by label because a full traversal is done for each search. If not, the search will retun an error for the item that is not well-formed. This will be the first non-well-formed item which may not be the item with the label that is the target of the search.  Nested maps can be decoded like this by entering each map in turn.  Call QCBORDecode_ExitMap() to exit the current map decoding level. When all map decoding layers are exited then bounded mode is fully exited.  While in bounded mode, QCBORDecode_GetNext() works as usual on the map and the traversal cursor is maintained. It starts out at the first item in the map just entered. Attempts to get items off the end of the map will give error `QCBOR_ERR_NO_MORE_ITEMS` rather going to the next item after the map as it would when not in bounded mode.  It is possible to mix use of the traversal cursor with the fetching of items in a map by label with the caveat that fetching non-aggregate items by label behaves differently from entering subordinate aggregate items by label.  See dicussion in `SpiffyDecode`.  Exiting leaves the traversal cursor at the data item following the last entry in the map or at the end of the input CBOR if there nothing after the map.  Entering and Exiting a map is a way to skip over an entire map and its contents. After QCBORDecode_ExitMap(), the traversal cursor will be at the first item after the map.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See also QCBORDecode_EnterArray() and QCBORDecode_EnterBstrWrapped().  Entering and exiting any nested combination of maps, arrays and bstr-wrapped CBOR is supported up to the maximum of `QCBOR_MAX_ARRAY_NESTING`.  See also QCBORDecode_GetMap(). |

```c
static void QCBORDecode_EnterMap ( QCBORDecodeContext * pCtx , QCBORItem * pItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterMap`](../document.lm2#L10395):**

```lm2
document.binary\qcbor\QCBORDecode_EnterMap(input_pCtx input_pItem)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2251) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

Source: [qcbor_spiffy_decode.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-796) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358) · [qcbor_spiffy_decode.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-851) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_aac9a0f6db3def5a"></a>
## `QCBORDecode_EnterMapFromMapN`

Public function, see header qcbor/qcbor_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |

```c
void QCBORDecode_EnterMapFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterMapFromMapN`](../document.lm2#L9755):**

```lm2
document.binary\qcbor\QCBORDecode_EnterMapFromMapN(input_pCtx input_nLabel)
```

**C implementation:** [qcbor_decode.c:4079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4079)

Source: [qcbor_decode.c:4075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4075) · [qcbor_spiffy_decode.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-854) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_6879d6e6fc80f44e"></a>
## `QCBORDecode_EnterMapFromMapSZ`

Public function, see header qcbor/qcbor_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
void QCBORDecode_EnterMapFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_EnterMapFromMapSZ`](../document.lm2#L9211):**

```lm2
document.binary\qcbor\QCBORDecode_EnterMapFromMapSZ(input_pCtx input_szLabel)
```

**C implementation:** [qcbor_decode.c:4096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4096)

Source: [qcbor_decode.c:4092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4092) · [qcbor_spiffy_decode.h:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-857) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_0aca1ce275336039"></a>
## `QCBORDecode_ExitArray`

Exit an array that has been enetered.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  An array must have been entered for this to succeed.  The items in the array that was entered do not have to have been consumed for this to succeed.  This sets the traversal cursor to the item after the array that was exited.  This will result in an error if any item in the array is not well formed (since all items in the array must be decoded to find its end), or there are not enough items in the array. |

```c
static void QCBORDecode_ExitArray ( QCBORDecodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_ExitArray`](../document.lm2#L13974):**

```lm2
document.binary\qcbor\QCBORDecode_ExitArray(input_pCtx)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2262) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

Source: [qcbor_spiffy_decode.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-714) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-732) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_e5e2233ceb82b1b7"></a>
## `QCBORDecode_ExitBstrWrapped`

Exit some bstr-wrapped CBOR has been enetered.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  Bstr-wrapped CBOR must have been entered for this to succeed.  The items in the wrapped CBOR that was entered do not have to have been consumed for this to succeed.  The this sets the traversal cursor to the item after the byte string that was exited. |

```c
void QCBORDecode_ExitBstrWrapped ( QCBORDecodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_ExitBstrWrapped`](../document.lm2#L13982):**

```lm2
document.binary\qcbor\QCBORDecode_ExitBstrWrapped(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:4499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4499)

Source: [qcbor_decode.c:4495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4495) · [qcbor_spiffy_decode.h:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2019) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2033) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_1d9b3ce434185c7f"></a>
## `QCBORDecode_ExitMap`

Exit a map that has been enetered.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  A map must have been entered for this to succeed.  The items in the map that was entered do not have to have been consumed for this to succeed.  This sets the traversal cursor to the item after the map that was exited.  This will result in an error if any item in the map is not well formed (since all items in the map must be decoded to find its end), or there are not enough items in the map. |

```c
static void QCBORDecode_ExitMap ( QCBORDecodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_ExitMap`](../document.lm2#L13992):**

```lm2
document.binary\qcbor\QCBORDecode_ExitMap(input_pCtx)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2268) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

Source: [qcbor_spiffy_decode.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-860) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-878) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_c46dc32f0a97fc64"></a>
## `QCBORDecode_Finish`

Check that a decode completed successfully.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The context to check. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_Finish ( QCBORDecodeContext * pCtx )
```

**Result:** The internal tracked decode error or `QCBOR_SUCCESS`.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

This should always be called at the end of a decode to determine if
it completed successfully.  For some protocols, checking the return
value here may be the only error check necessary.

This returns the internal tracked error if the decoder is in the
error state, the same one returned by QCBORDecode_GetError().  This
performs final checks at the end of the decode, and may also return

**Call shape [`QCBORDecode_Finish`](../document.lm2#L13912):**

```lm2
document.binary\qcbor\QCBORDecode_Finish(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:2885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2885)

Source: [qcbor_decode.c:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2881) · [qcbor_decode.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1189) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892) · [qcbor_decode.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1228) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_437e63fdca1688e8"></a>
## `QCBORDecode_GetAndResetError`

Get and reset the decoding error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |

**LMX result type:** `QCBORError`.

```c
static QCBORError QCBORDecode_GetAndResetError ( QCBORDecodeContext * pCtx )
```

**Result:** The decoding error.

This returns the same as QCBORDecode_GetError() and also resets the
error state to `QCBOR_SUCCESS`.

**Call shape [`QCBORDecode_GetAndResetError`](../document.lm2#L13920):**

```lm2
document.binary\qcbor\QCBORDecode_GetAndResetError(input_pCtx)
```

**Implementation in header:** [qcbor_decode.h:1662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1662) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

Source: [qcbor_decode.h:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1304) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892) · [qcbor_decode.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1314) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_9fd894c50f7b67a4"></a>
## `QCBORDecode_GetArray`

Get the encoded bytes that make up an array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItem` | `@QCBORItem` | [out] Place to return the item. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Place to return pointer and length of the array.  The next item to decode must be an array.  The encoded bytes of the array will be returned. They can be decoded by another decoder instance. |

```c
static void QCBORDecode_GetArray ( QCBORDecodeContext * pCtx , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetArray`](../document.lm2#L10452):**

```lm2
document.binary\qcbor\QCBORDecode_GetArray(input_pCtx input_pItem input_pEncodedCBOR)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2291) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441)

Source: [qcbor_spiffy_decode.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-736) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441) · [qcbor_spiffy_decode.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-779) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetArrayFromMapN`](../document.lm2#L9810):**

```lm2
document.binary\qcbor\QCBORDecode_GetArrayFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2300) · [LMX adapter: document.lm2:9800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9800)

Source: [qcbor_spiffy_decode.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-784) · [LMX adapter: document.lm2:9800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9800)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_106eec530b745175"></a>
## `QCBORDecode_GetArrayFromMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pEncodedCBOR` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetArrayFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetArrayFromMapSZ`](../document.lm2#L9266):**

```lm2
document.binary\qcbor\QCBORDecode_GetArrayFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2316) · [LMX adapter: document.lm2:9256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9256)

Source: [qcbor_spiffy_decode.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-790) · [LMX adapter: document.lm2:9256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9256)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_48275e1d7760fb04"></a>
## `QCBORDecode_GetB64`

Decode the next item as base64 encoded text.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pB64Text` | `@UsefulBufC` | [out] The decoded base64 text.  This decodes a standard CBOR base64 tag, integer tag number of 34, or encoded CBOR that is not a tag, that is base64 encoded bytes encoded in a text string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  Note that this does not actually remove the base64 encoding.  See also `CBOR_TAG_B64`, QCBOREncode_AddB64Text() and |

```c
static void QCBORDecode_GetB64 ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64`](../document.lm2#L10883):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64(input_pCtx input_uTagRequirement input_pB64Text)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_BASE64.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2817) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870)

Source: [qcbor_spiffy_decode.h:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1751) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870) · [qcbor_spiffy_decode.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1772) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetB64InMapN`](../document.lm2#L10113):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64InMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2832) · [LMX adapter: document.lm2:10103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10103)

Source: [qcbor_spiffy_decode.h:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1777) · [LMX adapter: document.lm2:10103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10103)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_b341e277a9e0c08c"></a>
## `QCBORDecode_GetB64InMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pB64Text` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetB64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64InMapSZ`](../document.lm2#L9562):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64InMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2848) · [LMX adapter: document.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9552)

Source: [qcbor_spiffy_decode.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1783) · [LMX adapter: document.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9552)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_8ec51c10b8f23db6"></a>
## `QCBORDecode_GetB64URL`

Decode the next item as base64URL encoded text.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pB64Text` | `@UsefulBufC` | [out] The decoded base64 text.  This decodes a standard CBOR base64url tag, integer tag number of 33, or encoded CBOR that is not a tag, that is base64url encoded bytes encoded in a text string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  Note that this does not actually remove the base64url encoding.  See also `CBOR_TAG_B64URL`, QCBOREncode_AddTB64URLText() and |

```c
static void QCBORDecode_GetB64URL ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64URL`](../document.lm2#L10895):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64URL(input_pCtx input_uTagRequirement input_pB64Text)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_BASE64URL.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2864) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870)

Source: [qcbor_spiffy_decode.h:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1788) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870) · [qcbor_spiffy_decode.h:1809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1809) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetB64URLInMapN`](../document.lm2#L10121):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64URLInMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2879) · [LMX adapter: document.lm2:10103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10103)

Source: [qcbor_spiffy_decode.h:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1814) · [LMX adapter: document.lm2:10103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10103)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_b53fb4b2bbd70442"></a>
## `QCBORDecode_GetB64URLInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pB64Text` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetB64URLInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetB64URLInMapSZ`](../document.lm2#L9570):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64URLInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2895) · [LMX adapter: document.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9552)

Source: [qcbor_spiffy_decode.h:1820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1820) · [LMX adapter: document.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9552)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_c235b44fb7f0aa02"></a>
## `QCBORDecode_GetBigFloat`

Decode the next item as a big float.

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloat`](../document.lm2#L11100):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloat(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7191)

Source: [qcbor_spiffy_decode.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1612) · [LMX adapter: document.lm2:11083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11083) · [qcbor_spiffy_decode.h:1640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1640) · [LMX adapter: document.lm2:11083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11083)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_649f8d0f0917d253"></a>
## `QCBORDecode_GetBigFloatBig`

Decode the next item as a big float with a big number mantissa.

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloatBig`](../document.lm2#L10811):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_BIGFLOAT and QCBORDecode_GetBigFloat().

</details>

**C implementation:** [qcbor_decode.c:7277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7277)

Source: [qcbor_spiffy_decode.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1660) · [LMX adapter: document.lm2:10792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10792) · [qcbor_spiffy_decode.h:1686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1686) · [LMX adapter: document.lm2:10792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10792)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetBigFloatBigInMapN`](../document.lm2#L10062):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7309)

Source: [qcbor_spiffy_decode.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1694) · [LMX adapter: document.lm2:10045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10045)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_a74b2b12c64faf8e"></a>
## `QCBORDecode_GetBigFloatBigInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MantissaBuffer` | `UsefulBuf` | Buffer view pairing a data address with its length. † |
| `pMantissa` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbMantissaIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |
| `pnExponent` | `@int64_t` | Receives the base-2 exponent of the decoded bigfloat value. † |

```c
void QCBORDecode_GetBigFloatBigInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloatBigInMapSZ`](../document.lm2#L9519):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7342)

Source: [qcbor_spiffy_decode.h:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1703) · [LMX adapter: document.lm2:9502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9502)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetBigFloatInMapN`](../document.lm2#L10279):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7219)

Source: [qcbor_spiffy_decode.h:1646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1646) · [LMX adapter: document.lm2:10268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10268)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_2a9603369b985c79"></a>
## `QCBORDecode_GetBigFloatInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnMantissa` | `@int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `pnExponent` | `@int64_t` | Receives the base-2 exponent of the decoded bigfloat value. † |

```c
void QCBORDecode_GetBigFloatInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBigFloatInMapSZ`](../document.lm2#L9728):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7248)

Source: [qcbor_spiffy_decode.h:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1653) · [LMX adapter: document.lm2:9717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9717)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_3aed8a430d485ca3"></a>
## `QCBORDecode_GetBignum`

Decode the next item as a big number.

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBignum`](../document.lm2#L11037):**

```lm2
document.binary\qcbor\QCBORDecode_GetBignum(input_pCtx input_uTagRequirement input_pValue input_pbIsNegative)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:4957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4957)

Source: [qcbor_spiffy_decode.h:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1402) · [LMX adapter: document.lm2:11025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11025) · [qcbor_spiffy_decode.h:1451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1451) · [LMX adapter: document.lm2:11025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11025)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetBignumInMapN`](../document.lm2#L10232):**

```lm2
document.binary\qcbor\QCBORDecode_GetBignumInMapN(input_pCtx input_nLabel input_uTagRequirement input_pValue input_pbIsNegative)
```

**C implementation:** [qcbor_decode.c:4979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4979)

Source: [qcbor_spiffy_decode.h:1457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1457) · [LMX adapter: document.lm2:10220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10220)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_d7edbfc5536ee5b3"></a>
## `QCBORDecode_GetBignumInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pValue` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |

```c
void QCBORDecode_GetBignumInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pValue , bool * pbIsNegative )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBignumInMapSZ`](../document.lm2#L9681):**

```lm2
document.binary\qcbor\QCBORDecode_GetBignumInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pValue input_pbIsNegative)
```

**C implementation:** [qcbor_decode.c:5002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5002)

Source: [qcbor_spiffy_decode.h:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1464) · [LMX adapter: document.lm2:9669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9669)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_87927bc4249dc322"></a>
## `QCBORDecode_GetBinaryUUID`

Decode the next item as a UUID.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pUUID` | `@UsefulBufC` | [out] The decoded UUID  This decodes a standard CBOR UUID tag, integer tag number of 37, or encoded CBOR that is not a tag, that is a UUID encoded in a byte string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_BIN_UUID`, QCBOREncode_AddTBinaryUUID() and |

```c
static void QCBORDecode_GetBinaryUUID ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pUUID )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBinaryUUID`](../document.lm2#L11001):**

```lm2
document.binary\qcbor\QCBORDecode_GetBinaryUUID(input_pCtx input_uTagRequirement input_pUUID)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_UUID.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3021) · [LMX adapter: document.lm2:10989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10989)

Source: [qcbor_spiffy_decode.h:1913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1913) · [LMX adapter: document.lm2:10989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10989) · [qcbor_spiffy_decode.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1932) · [LMX adapter: document.lm2:10989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10989)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetBinaryUUIDInMapN`](../document.lm2#L10199):**

```lm2
document.binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(input_pCtx input_nLabel input_uTagRequirement input_pUUID)
```

**Implementation in header:** [qcbor_spiffy_decode.h:3036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3036) · [LMX adapter: document.lm2:10189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10189)

Source: [qcbor_spiffy_decode.h:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1937) · [LMX adapter: document.lm2:10189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10189)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_5cdc575c2bfcd25f"></a>
## `QCBORDecode_GetBinaryUUIDInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pUUID` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetBinaryUUIDInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pUUID )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBinaryUUIDInMapSZ`](../document.lm2#L9648):**

```lm2
document.binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pUUID)
```

**Implementation in header:** [qcbor_spiffy_decode.h:3052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3052) · [LMX adapter: document.lm2:9638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9638)

Source: [qcbor_spiffy_decode.h:1943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1943) · [LMX adapter: document.lm2:9638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9638)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_27686f8d5cf74f40"></a>
## `QCBORDecode_GetBool`

Decode the next item as a Boolean.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pbBool` | `@native_bool` | [out] The decoded byte string.  The CBOR item to decode must be either the CBOR simple value (CBOR type 7) `true` or `false.`  Please see `Decode`-Errors-Overview "Decode Errors Overview". If the CBOR item to decode is not true or false the @ref QCBOR_ERR_UNEXPECTED_TYPE error is set. |

```c
void QCBORDecode_GetBool ( QCBORDecodeContext * pCtx , bool * pbBool )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBool`](../document.lm2#L10599):**

```lm2
document.binary\qcbor\QCBORDecode_GetBool(input_pCtx input_pbBool)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:4567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4567)

Source: [qcbor_decode.c:4563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4563) · [qcbor_spiffy_decode.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1127) · [LMX adapter: document.lm2:10590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10590) · [qcbor_spiffy_decode.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1141) · [LMX adapter: document.lm2:10590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10590)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetBoolInMapN`](../document.lm2#L9883):**

```lm2
document.binary\qcbor\QCBORDecode_GetBoolInMapN(input_pCtx input_nLabel input_pbBool)
```

**C implementation:** [qcbor_decode.c:4579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4579)

Source: [qcbor_spiffy_decode.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1144) · [LMX adapter: document.lm2:9875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9875)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_a7f35d7f0e950820"></a>
## `QCBORDecode_GetBoolInMapSZ`

Public function, see header qcbor/qcbor_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `pbBool` | `@native_bool` | Receives the decoded CBOR Boolean value. † |

```c
void QCBORDecode_GetBoolInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , bool * pbBool )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetBoolInMapSZ`](../document.lm2#L9340):**

```lm2
document.binary\qcbor\QCBORDecode_GetBoolInMapSZ(input_pCtx input_szLabel input_pbBool)
```

**C implementation:** [qcbor_decode.c:4593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4593)

Source: [qcbor_decode.c:4589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4589) · [qcbor_spiffy_decode.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1149) · [LMX adapter: document.lm2:9331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9331) · [qcbor_decode.c:4589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4589)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_cef7cbad33ab23d6"></a>
## `QCBORDecode_GetByteString`

Decode the next item as a byte string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pBytes` | `@UsefulBufC` | [out] The decoded byte string.  The CBOR item to decode must be a byte string, CBOR type 2.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  If the CBOR item to decode is not a byte string, the |

```c
static void QCBORDecode_GetByteString ( QCBORDecodeContext * pCtx , UsefulBufC * pBytes )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetByteString`](../document.lm2#L10491):**

```lm2
document.binary\qcbor\QCBORDecode_GetByteString(input_pCtx input_pBytes)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_UNEXPECTED_TYPE error is set.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2527) · [LMX adapter: document.lm2:10482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10482)

Source: [qcbor_spiffy_decode.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-460) · [LMX adapter: document.lm2:10482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10482) · [qcbor_spiffy_decode.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-474) · [LMX adapter: document.lm2:10482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10482)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetByteStringInMapN`](../document.lm2#L9831):**

```lm2
document.binary\qcbor\QCBORDecode_GetByteStringInMapN(input_pCtx input_nLabel input_pBytes)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2541) · [LMX adapter: document.lm2:9823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9823)

Source: [qcbor_spiffy_decode.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-478) · [LMX adapter: document.lm2:9823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9823)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_e2b4c2e5e0bbe7f0"></a>
## `QCBORDecode_GetByteStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `pBytes` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetByteStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , UsefulBufC * pBytes )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetByteStringInMapSZ`](../document.lm2#L9287):**

```lm2
document.binary\qcbor\QCBORDecode_GetByteStringInMapSZ(input_pCtx input_szLabel input_pBytes)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2555) · [LMX adapter: document.lm2:9279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9279)

Source: [qcbor_spiffy_decode.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-483) · [LMX adapter: document.lm2:9279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9279)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_112f698b009792ed"></a>
## `QCBORDecode_GetDateString`

Decode the next item as a date string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pDateString` | `@UsefulBufC` | [out] The decoded date.  This decodes the standard CBOR date/time string tag, integer tag number of 0, or encoded CBOR that is not a tag, but borrows the date string content format.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_DATE_STRING`, QCBOREncode_AddDateString() and |

```c
static void QCBORDecode_GetDateString ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDateString`](../document.lm2#L10942):**

```lm2
document.binary\qcbor\QCBORDecode_GetDateString(input_pCtx input_uTagRequirement input_pDateString)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_DATE_STRING.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2673) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930)

Source: [qcbor_spiffy_decode.h:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1230) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930) · [qcbor_spiffy_decode.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1249) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetDateStringInMapN`](../document.lm2#L10149):**

```lm2
document.binary\qcbor\QCBORDecode_GetDateStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2688) · [LMX adapter: document.lm2:10139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10139)

Source: [qcbor_spiffy_decode.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1254) · [LMX adapter: document.lm2:10139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10139)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_c867b9752a83652e"></a>
## `QCBORDecode_GetDateStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pDateString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetDateStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDateStringInMapSZ`](../document.lm2#L9598):**

```lm2
document.binary\qcbor\QCBORDecode_GetDateStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2704) · [LMX adapter: document.lm2:9588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9588)

Source: [qcbor_spiffy_decode.h:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1260) · [LMX adapter: document.lm2:9588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9588)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_1844462dfbdf800a"></a>
## `QCBORDecode_GetDaysString`

Decode the next item as a date-only string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pDateString` | `@UsefulBufC` | [out] The decoded date.  This decodes the CBOR date-only string tag, integer tag number of 1004, or encoded CBOR that is not a tag, but borrows the date-only string content format. An example of the format is "1985-04-12".  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_DAYS_STRING`, QCBOREncode_AddDaysString() and |

```c
static void QCBORDecode_GetDaysString ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDaysString`](../document.lm2#L10953):**

```lm2
document.binary\qcbor\QCBORDecode_GetDaysString(input_pCtx input_uTagRequirement input_pDateString)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_DAYS_STRING.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2720) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930)

Source: [qcbor_spiffy_decode.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1266) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930) · [qcbor_spiffy_decode.h:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1285) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetDaysStringInMapN`](../document.lm2#L10157):**

```lm2
document.binary\qcbor\QCBORDecode_GetDaysStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2735) · [LMX adapter: document.lm2:10139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10139)

Source: [qcbor_spiffy_decode.h:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1290) · [LMX adapter: document.lm2:10139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10139)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_6b38df4a184f64e1"></a>
## `QCBORDecode_GetDaysStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pDateString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetDaysStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDaysStringInMapSZ`](../document.lm2#L9606):**

```lm2
document.binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2751) · [LMX adapter: document.lm2:9588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9588)

Source: [qcbor_spiffy_decode.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1296) · [LMX adapter: document.lm2:9588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9588)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_1cd7f8e99f6b4afb"></a>
## `QCBORDecode_GetDecimalFraction`

Decode the next item as a decimal fraction.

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFraction`](../document.lm2#L11116):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFraction(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:7006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7006)

Source: [qcbor_spiffy_decode.h:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1474) · [LMX adapter: document.lm2:11083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11083) · [qcbor_spiffy_decode.h:1521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1521) · [LMX adapter: document.lm2:11083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11083)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_674286e72af02209"></a>
## `QCBORDecode_GetDecimalFractionBig`

Decode the next item as a decimal fraction with a big number mantissa.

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFractionBig`](../document.lm2#L10835):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7092)

Source: [qcbor_spiffy_decode.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1541) · [LMX adapter: document.lm2:10792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10792) · [qcbor_spiffy_decode.h:1586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1586) · [LMX adapter: document.lm2:10792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10792)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetDecimalFractionBigInMapN`](../document.lm2#L10082):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pbMantissaIsNegative input_pbIsNegative input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7124)

Source: [qcbor_spiffy_decode.h:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1594) · [LMX adapter: document.lm2:10066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10066)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_99f1713232cc2a93"></a>
## `QCBORDecode_GetDecimalFractionBigInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MantissaBuffer` | `UsefulBuf` | Buffer view pairing a data address with its length. † |
| `pMantissa` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbMantissaIsNegative` | `@native_bool` | Receives whether the decoded arbitrary-precision integer or mantissa has negative sign. † |
| `pnExponent` | `@int64_t` | Receives the base-10 exponent of the decoded decimal fraction. † |

```c
void QCBORDecode_GetDecimalFractionBigInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFractionBigInMapSZ`](../document.lm2#L9531):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7158)

Source: [qcbor_spiffy_decode.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1603) · [LMX adapter: document.lm2:9502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9502)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetDecimalFractionInMapN`](../document.lm2#L10288):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7034)

Source: [qcbor_spiffy_decode.h:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1527) · [LMX adapter: document.lm2:10268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10268)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_48aee0961251bbd0"></a>
## `QCBORDecode_GetDecimalFractionInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnMantissa` | `@int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `pnExponent` | `@int64_t` | Receives the base-10 exponent of the decoded decimal fraction. † |

```c
void QCBORDecode_GetDecimalFractionInMapSZ ( QCBORDecodeContext * pMe , const char * szLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDecimalFractionInMapSZ`](../document.lm2#L9743):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(input_pMe input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

**C implementation:** [qcbor_decode.c:7063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7063)

Source: [qcbor_spiffy_decode.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1534) · [LMX adapter: document.lm2:9732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9732)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_e27c798bae766011"></a>
## `QCBORDecode_GetDouble`

Decode next item into a double floating-point value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pValue` | `@double` | [out] The returned floating-point value.  The CBOR data item to decode must be a half-precision, single-precision or double-precision floating-point value. If not |

```c
static void QCBORDecode_GetDouble ( QCBORDecodeContext * pCtx , double * pValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDouble`](../document.lm2#L10571):**

```lm2
document.binary\qcbor\QCBORDecode_GetDouble(input_pCtx input_pValue)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_UNEXPECTED_TYPE is set.

If floating-point HW use is disabled this will set
QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
encountered. If half-precision support is disabled, this will set
QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number
is encountered.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

See also QCBORDecode_GetDoubleConvert() and
QCBORDecode_GetDoubleConvertAll().

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2494) · [LMX adapter: document.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10563)

Source: [qcbor_spiffy_decode.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-521) · [LMX adapter: document.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10563) · [qcbor_spiffy_decode.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-543) · [LMX adapter: document.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10563)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_2722a07809cd7d6a"></a>
## `QCBORDecode_GetDoubleConvert`

Decode next item into a double floating-point with basic conversion.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `pdValue` | `@double` | [out] The returned floating-point value.  This will decode CBOR integer and floating-point numbers, returning them as a double floating-point number. This function supports |

```c
static void QCBORDecode_GetDoubleConvert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvert`](../document.lm2#L10663):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvert(input_pCtx input_uConvertTypes input_pdValue)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2457) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653)

Source: [qcbor_spiffy_decode.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-557) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653) · [qcbor_spiffy_decode.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-589) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_fbc597a058dd8249"></a>
## `QCBORDecode_GetDoubleConvertAll`

Decode next item as a double floating-point value with conversion.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `pdValue` | `@double` | [out] The returned floating-point value.  This is the same as QCBORDecode_GetDoubleConvert() but supports many more conversions at the cost of linking in more object code. The conversion types supported are `QCBOR_CONVERT_TYPE_XINT64`, |

```c
void QCBORDecode_GetDoubleConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvertAll`](../document.lm2#L10673):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertAll(input_pCtx input_uConvertTypes input_pdValue)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_CONVERT_TYPE_FLOAT, `QCBOR_CONVERT_TYPE_BIG_NUM`,
QCBOR_CONVERT_TYPE_DECIMAL_FRACTION and
QCBOR_CONVERT_TYPE_BIGFLOAT.

Big numbers, decimal fractions and big floats that are too small or
too large to be reprented as a double floating-point number will be
returned as plus or minus zero or infinity rather than setting an
under or overflow error.

There is often loss of precision in the conversion.

See also QCBORDecode_GetDoubleConvert() and QCBORDecode_GetDoubleConvert().

</details>

**C implementation:** [qcbor_decode.c:6606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6606)

Source: [qcbor_spiffy_decode.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-606) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653) · [qcbor_spiffy_decode.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-630) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetDoubleConvertAllInMapN`](../document.lm2#L9926):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
```

**C implementation:** [qcbor_decode.c:6635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6635)

Source: [qcbor_spiffy_decode.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-635) · [LMX adapter: document.lm2:9916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9916)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_811c49839eea803e"></a>
## `QCBORDecode_GetDoubleConvertAllInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
void QCBORDecode_GetDoubleConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvertAllInMapSZ`](../document.lm2#L9383):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
```

**C implementation:** [qcbor_decode.c:6668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6668)

Source: [qcbor_spiffy_decode.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-641) · [LMX adapter: document.lm2:9373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetDoubleConvertInMapN`](../document.lm2#L9934):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2466) · [LMX adapter: document.lm2:9916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9916)

Source: [qcbor_spiffy_decode.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-594) · [LMX adapter: document.lm2:9916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9916)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_db27994ce0e48d67"></a>
## `QCBORDecode_GetDoubleConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
static void QCBORDecode_GetDoubleConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleConvertInMapSZ`](../document.lm2#L9391):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2480) · [LMX adapter: document.lm2:9373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

Source: [qcbor_spiffy_decode.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-600) · [LMX adapter: document.lm2:9373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetDoubleInMapN`](../document.lm2#L9856):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleInMapN(input_pCtx input_nLabel input_pdValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2500) · [LMX adapter: document.lm2:9848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9848)

Source: [qcbor_spiffy_decode.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-547) · [LMX adapter: document.lm2:9848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9848)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_3b67c2aa9cc2be09"></a>
## `QCBORDecode_GetDoubleInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |

```c
static void QCBORDecode_GetDoubleInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , double * pdValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetDoubleInMapSZ`](../document.lm2#L9312):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleInMapSZ(input_pCtx input_szLabel input_pdValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2511) · [LMX adapter: document.lm2:9304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9304)

Source: [qcbor_spiffy_decode.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-552) · [LMX adapter: document.lm2:9304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9304)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_40416f53ff21db76"></a>
## `QCBORDecode_GetEpochDate`

Decode the next item as an epoch date.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnTime` | `@int64_t` | [out] The decoded epoch date.  This decodes the standard CBOR epoch date/time tag, integer tag number of 1. This will also decode any integer or floating-point number as an epoch date (a tag 1 epoch date is just an integer or floating-point number).  This will set `QCBOR_ERR_DATE_OVERFLOW` if the input integer will not fit in an `int64_t.` Note that an `int64_t` can represent a range of over 500 billion years with one second resolution.  Floating-point dates are always returned as an `int64_t.` The fractional part is discarded.  If the input is a floating-point date and the QCBOR library is compiled with some or all floating-point features disabled, the following errors will be set.  If the input is half-precision and half-precision is disabled `QCBOR_ERR_HALF_PRECISION_DISABLED` is set. This function needs hardware floating-point to convert the floating-point value to an integer so if HW floating point is disabled `QCBOR_ERR_HW_FLOAT_DISABLED` is set. If all floating-point is disabled then `QCBOR_ERR_ALL_FLOAT_DISABLED` is set.  A previous version of this function would return |

```c
void QCBORDecode_GetEpochDate ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnTime )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDate`](../document.lm2#L11078):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDate(input_pCtx input_uTagRequirement input_pnTime)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4747)

Source: [qcbor_decode.c:4743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4743) · [qcbor_spiffy_decode.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1302) · [LMX adapter: document.lm2:11059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11059) · [qcbor_spiffy_decode.h:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1346) · [LMX adapter: document.lm2:11059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11059)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_02a1ddd2f526091c"></a>
## `QCBORDecode_GetEpochDateInMapN`

Public function, see header qcbor/qcbor_spiffy_decode.h file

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDateInMapN`](../document.lm2#L10263):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDateInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnTime)
```

**C implementation:** [qcbor_decode.c:4761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4761)

Source: [qcbor_decode.c:4757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4757) · [qcbor_spiffy_decode.h:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1351) · [LMX adapter: document.lm2:10252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10252) · [qcbor_decode.c:4757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4757)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_0fa4bd328b692ff6"></a>
## `QCBORDecode_GetEpochDateInMapSZ`

Public function, see header qcbor/qcbor_spiffy_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnTime` | `@int64_t` | Receives the epoch date value as a count of seconds since 1970-01-01 UTC. † |

```c
void QCBORDecode_GetEpochDateInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnTime )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDateInMapSZ`](../document.lm2#L9712):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnTime)
```

**C implementation:** [qcbor_decode.c:4776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4776)

Source: [qcbor_decode.c:4772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4772) · [qcbor_spiffy_decode.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1357) · [LMX adapter: document.lm2:9701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9701) · [qcbor_decode.c:4772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4772)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_5fc43eeaea282276"></a>
## `QCBORDecode_GetEpochDays`

Decode the next item as an days-count epoch date.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnDays` | `@int64_t` | [out] The decoded epoch date.  This decodes the CBOR epoch date tag, integer tag number of 100, or encoded CBOR that is not a tag, but borrows the content format. The date is the number of days (not number of seconds) before or after Jan 1, 1970.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_DAYS_EPOCH`, QCBOREncode_AddTDaysEpoch() and |

```c
void QCBORDecode_GetEpochDays ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnDays )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDays`](../document.lm2#L11055):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDays(input_pCtx input_uTagRequirement input_pnDays)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_DAYS_EPOCH.

Public function, see header qcbor/qcbor_decode.h

</details>

**C implementation:** [qcbor_decode.c:4843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4843)

Source: [qcbor_decode.c:4839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4839) · [qcbor_spiffy_decode.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1363) · [LMX adapter: document.lm2:11042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11042) · [qcbor_spiffy_decode.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1383) · [LMX adapter: document.lm2:11042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11042)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_db441bd5632fbb0b"></a>
## `QCBORDecode_GetEpochDaysInMapN`

Public function, see header qcbor/qcbor_decode.h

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDaysInMapN`](../document.lm2#L10248):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDaysInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnDays)
```

**C implementation:** [qcbor_decode.c:4857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4857)

Source: [qcbor_decode.c:4853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4853) · [qcbor_spiffy_decode.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1388) · [LMX adapter: document.lm2:10237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10237) · [qcbor_decode.c:4853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4853)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_f5f5771a986bcb2d"></a>
## `QCBORDecode_GetEpochDaysInMapSZ`

Public function, see header qcbor/qcbor_decode.h

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pnDays` | `@int64_t` | Receives the epoch date as a count of days relative to 1970-01-01. † |

```c
void QCBORDecode_GetEpochDaysInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnDays )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetEpochDaysInMapSZ`](../document.lm2#L9697):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnDays)
```

**C implementation:** [qcbor_decode.c:4872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4872)

Source: [qcbor_decode.c:4868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4868) · [qcbor_spiffy_decode.h:1394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1394) · [LMX adapter: document.lm2:9686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9686) · [qcbor_decode.c:4868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4868)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_d98dfc818f786412"></a>
## `QCBORDecode_GetError`

Get the decoding error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |

**LMX result type:** `QCBORError`.

```c
static QCBORError QCBORDecode_GetError ( QCBORDecodeContext * pCtx )
```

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

**Call shape [`QCBORDecode_GetError`](../document.lm2#L13935):**

```lm2
document.binary\qcbor\QCBORDecode_GetError(input_pCtx)
```

**Implementation in header:** [qcbor_decode.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1656) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

Source: [qcbor_decode.h:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1273) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892) · [qcbor_decode.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1301) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_9d8eceb67b66215c"></a>
## `QCBORDecode_GetInt64`

Decode next item into a signed 64-bit integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pnValue` | `@int64_t` | [out] The returned 64-bit signed integer.  The CBOR data item to decode must be a positive or negative integer (CBOR major type 0 or 1). If not `QCBOR_ERR_UNEXPECTED_TYPE` is set.  If the CBOR integer is either too large or too small to fit in an int64_t, the error `QCBOR_ERR_INT_OVERFLOW` or |

```c
static void QCBORDecode_GetInt64 ( QCBORDecodeContext * pCtx , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64`](../document.lm2#L10585):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64(input_pCtx input_pnValue)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW is set.  Note that type 0
unsigned integers can be larger than will fit in an int64_t and
type 1 negative integers can be smaller than will fit in an
int64_t.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

See also QCBORDecode_GetUInt64(), QCBORDecode_GetInt64Convert(),
QCBORDecode_GetInt64ConvertAll() and QCBORDecode_GetDoubleConvert()

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2424) · [LMX adapter: document.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10576)

Source: [qcbor_spiffy_decode.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-209) · [LMX adapter: document.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10576) · [qcbor_spiffy_decode.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-231) · [LMX adapter: document.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10576)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_970e70b4591166b4"></a>
## `QCBORDecode_GetInt64Convert`

Decode next item into a signed 64-bit integer with basic conversions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `pnValue` | `@int64_t` | [out] The returned 64-bit signed integer. |

```c
static void QCBORDecode_GetInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64Convert`](../document.lm2#L10703):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2387) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694)

Source: [qcbor_spiffy_decode.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-245) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694) · [qcbor_spiffy_decode.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-283) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_ff1b8edb11b428be"></a>
## `QCBORDecode_GetInt64ConvertAll`

Decode next item into a signed 64-bit integer with conversions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `pnValue` | `@int64_t` | [out] The returned 64-bit signed integer.  This is the same as QCBORDecode_GetInt64Convert() but additionally supports conversion from positive and negative bignums, decimal fractions and big floats, including decimal fractions and big floats that use bignums. The conversion types supported are |

```c
void QCBORDecode_GetInt64ConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64ConvertAll`](../document.lm2#L10714):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertAll(input_pCtx input_uConvertTypes input_pnValue)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:5800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5800)

Source: [qcbor_spiffy_decode.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-300) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694) · [qcbor_spiffy_decode.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-338) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetInt64ConvertAllInMapN`](../document.lm2#L9968):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
```

**C implementation:** [qcbor_decode.c:5828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5828)

Source: [qcbor_spiffy_decode.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-343) · [LMX adapter: document.lm2:9957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9957)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_ec5424325926d34e"></a>
## `QCBORDecode_GetInt64ConvertAllInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
void QCBORDecode_GetInt64ConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64ConvertAllInMapSZ`](../document.lm2#L9425):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
```

**C implementation:** [qcbor_decode.c:5861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5861)

Source: [qcbor_spiffy_decode.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-349) · [LMX adapter: document.lm2:9414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9414)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetInt64ConvertInMapN`](../document.lm2#L9977):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2396) · [LMX adapter: document.lm2:9957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9957)

Source: [qcbor_spiffy_decode.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-288) · [LMX adapter: document.lm2:9957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9957)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_fadd33cdeb17846d"></a>
## `QCBORDecode_GetInt64ConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64ConvertInMapSZ`](../document.lm2#L9434):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2410) · [LMX adapter: document.lm2:9414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9414)

Source: [qcbor_spiffy_decode.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-294) · [LMX adapter: document.lm2:9414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9414)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetInt64InMapN`](../document.lm2#L9870):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64InMapN(input_pCtx input_nLabel input_pnValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2430) · [LMX adapter: document.lm2:9861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9861)

Source: [qcbor_spiffy_decode.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-235) · [LMX adapter: document.lm2:9861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9861)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_cd03128b56f6de1f"></a>
## `QCBORDecode_GetInt64InMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `pnValue` | `@int64_t` | Receives the decoded signed integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetInt64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , int64_t * pnValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetInt64InMapSZ`](../document.lm2#L9326):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64InMapSZ(input_pCtx input_szLabel input_pnValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2441) · [LMX adapter: document.lm2:9317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9317)

Source: [qcbor_spiffy_decode.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-240) · [LMX adapter: document.lm2:9317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9317)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_01056ac818259299"></a>
## `QCBORDecode_GetItemInMapN`

Get an item in map by label and type.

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetItemInMapN`](../document.lm2#L10098):**

```lm2
document.binary\qcbor\QCBORDecode_GetItemInMapN(input_pCtx input_nLabel input_uQcborType input_pItem)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:3535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3535)

Source: [qcbor_decode.c:3531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3531) · [qcbor_spiffy_decode.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-966) · [LMX adapter: document.lm2:10087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10087) · [qcbor_spiffy_decode.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1001) · [LMX adapter: document.lm2:10087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10087)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_b66ba4262de31122"></a>
## `QCBORDecode_GetItemInMapSZ`

Public function, see header qcbor/qcbor_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uQcborType` | `uint8_t` | Expected QCBOR item/container type used to validate the selected decoded item. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_GetItemInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uQcborType , QCBORItem * pItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetItemInMapSZ`](../document.lm2#L9547):**

```lm2
document.binary\qcbor\QCBORDecode_GetItemInMapSZ(input_pCtx input_szLabel input_uQcborType input_pItem)
```

**C implementation:** [qcbor_decode.c:3574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3574)

Source: [qcbor_decode.c:3570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3570) · [qcbor_spiffy_decode.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1007) · [LMX adapter: document.lm2:9536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9536) · [qcbor_decode.c:3570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3570)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_a9f0d8abb54d91b2"></a>
## `QCBORDecode_GetItemsInMap`

Get multiple labeled items from a CBOR map efficiently.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItemList` | `@QCBORItem` | [in,out] On input, the items to search for. On output, the returned items. |

```c
void QCBORDecode_GetItemsInMap ( QCBORDecodeContext * pCtx , QCBORItem * pItemList )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetItemsInMap`](../document.lm2#L10354):**

```lm2
document.binary\qcbor\QCBORDecode_GetItemsInMap(input_pCtx input_pItemList)
```

<details>
<summary>Details from the library documentation</summary>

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

sa: QCBORDecode_GetItemInMapN(), QCBORDecode_GetItemInMapSZ() and
QCBORDecode_GetItemsInMapWithCallback().

</details>

**C implementation:** [qcbor_decode.c:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3986)

Source: [qcbor_decode.c:3982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3982) · [qcbor_spiffy_decode.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1013) · [LMX adapter: document.lm2:10347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10347) · [qcbor_spiffy_decode.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1072) · [LMX adapter: document.lm2:10347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10347)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_3b10f3f342b58df9"></a>
## `QCBORDecode_GetItemsInMapWithCallback`

Get a group of labeled items all at once from a map with a callback.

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetItemsInMapWithCallback`](../document.lm2#L10477):**

```lm2
document.binary\qcbor\QCBORDecode_GetItemsInMapWithCallback(input_pCtx input_pItemList input_pCallbackCtx input_pfCB)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:3996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3996)

Source: [qcbor_decode.c:3992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3992) · [qcbor_spiffy_decode.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1094) · [LMX adapter: document.lm2:10466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10466) · [qcbor_spiffy_decode.h:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1119) · [LMX adapter: document.lm2:10466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10466)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_4b045a9ddc743e7a"></a>
## `QCBORDecode_GetMIMEMessage`

Decode the next item as a MIME message.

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

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMIMEMessage`](../document.lm2#L11021):**

```lm2
document.binary\qcbor\QCBORDecode_GetMIMEMessage(input_pCtx input_uTagRequirement input_pMessage input_pbIsTag257)
```

<details>
<summary>Details from the library documentation</summary>

true. The difference between the two is that tag 36 is utf8 and
tag 257 is a byte string that can carry binary MIME. QCBOR
processes them exactly the same. Possibly the difference can be
ignored.  NULL can be passed to have no value returned.

See also `CBOR_TAG_MIME`, `CBOR_TAG_BINARY_MIME`,
QCBOREncode_AddTMIMEData(), `QCBOR_TYPE_MIME` and
QCBOR_TYPE_BINARY_MIME.

This does no translation of line endings. See QCBOREncode_AddText()
for a discussion of line endings in CBOR.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2960) · [LMX adapter: document.lm2:11006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11006)

Source: [qcbor_spiffy_decode.h:1861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1861) · [LMX adapter: document.lm2:11006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11006) · [qcbor_spiffy_decode.h:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1893) · [LMX adapter: document.lm2:11006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11006)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetMIMEMessageInMapN`](../document.lm2#L10216):**

```lm2
document.binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(input_pCtx input_nLabel input_uTagRequirement input_pMessage input_pbIsTag257)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2984) · [LMX adapter: document.lm2:10204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10204)

Source: [qcbor_spiffy_decode.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1899) · [LMX adapter: document.lm2:10204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10204)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_89e0775921dbb7e4"></a>
## `QCBORDecode_GetMIMEMessageInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pMessage` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsTag257` | `@native_bool` | Receives whether the MIME message uses CBOR tag 257 rather than the text MIME tag. † |

```c
static void QCBORDecode_GetMIMEMessageInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pMessage , bool * pbIsTag257 )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMIMEMessageInMapSZ`](../document.lm2#L9665):**

```lm2
document.binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pMessage input_pbIsTag257)
```

**Implementation in header:** [qcbor_spiffy_decode.h:3002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3002) · [LMX adapter: document.lm2:9653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9653)

Source: [qcbor_spiffy_decode.h:1907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1907) · [LMX adapter: document.lm2:9653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9653)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_3033a66d80253bbf"></a>
## `QCBORDecode_GetMap`

Get the bytes that make up a map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pItem` | `@QCBORItem` | [out] Place to return the item. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Place to return pointer and length of the map.  The next item to decode must be a map.  The encoded bytes of the map will be returned. They can be decoded by another decoder instance. |

```c
static void QCBORDecode_GetMap ( QCBORDecodeContext * pCtx , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMap`](../document.lm2#L10461):**

```lm2
document.binary\qcbor\QCBORDecode_GetMap(input_pCtx input_pItem input_pEncodedCBOR)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2338) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441)

Source: [qcbor_spiffy_decode.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-881) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441) · [qcbor_spiffy_decode.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-925) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetMapFromMapN`](../document.lm2#L9818):**

```lm2
document.binary\qcbor\QCBORDecode_GetMapFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2347) · [LMX adapter: document.lm2:9800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9800)

Source: [qcbor_spiffy_decode.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-930) · [LMX adapter: document.lm2:9800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9800)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_d5e71383d045ac66"></a>
## `QCBORDecode_GetMapFromMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pEncodedCBOR` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetMapFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetMapFromMapSZ`](../document.lm2#L9274):**

```lm2
document.binary\qcbor\QCBORDecode_GetMapFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2363) · [LMX adapter: document.lm2:9256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9256)

Source: [qcbor_spiffy_decode.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-936) · [LMX adapter: document.lm2:9256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9256)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_b0a224d1ec3e7b28"></a>
## `QCBORDecode_GetNext`

Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_GetNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Result:** See error table of decoding errors set by QCBORDecode_VGetNext().

This is the same as QCBORDecode_VGetNext() except it
doesn't set the internal decoding error and will attempt to decode
even if the decoder is in the error state.

**Call shape [`QCBORDecode_GetNext`](../document.lm2#L10304):**

```lm2
document.binary\qcbor\QCBORDecode_GetNext(input_pCtx input_pDecodedItem)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:2705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2705)

Source: [qcbor_decode.c:2701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2701) · [qcbor_decode.h:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-982) · [LMX adapter: document.lm2:10293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10293) · [qcbor_decode.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-996) · [LMX adapter: document.lm2:10293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10293)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_cb8e2c52bfe288b2"></a>
## `QCBORDecode_GetNextWithTags`

Deprecated -- Gets the next item including full list of tags for item.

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

**Call shape [`QCBORDecode_GetNextWithTags`](../document.lm2#L10436):**

```lm2
document.binary\qcbor\QCBORDecode_GetNextWithTags(input_pCtx input_pDecodedItem input_pTagList)
```

<details>
<summary>Details from the library documentation</summary>

QCBORTagListOut.

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:2783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2783)

Source: [qcbor_decode.c:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2779) · [qcbor_decode.h:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1587) · [LMX adapter: document.lm2:10416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10416) · [qcbor_decode.h:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1622) · [LMX adapter: document.lm2:10416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10416)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_d5ae757195ca7bc1"></a>
## `QCBORDecode_GetNthTag`

Returns the tag numbers for an item.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pItem` | `const: @QCBORItem` | [in] The CBOR item to get the tag for. |
| `uIndex` | `uint32_t` | [in] The index of the tag to get. |

**LMX result type:** `uint64_t`.

```c
uint64_t QCBORDecode_GetNthTag ( QCBORDecodeContext * pCtx , const QCBORItem * pItem , uint32_t uIndex )
```

**Result:** The nth tag number or CBOR_TAG_INVALID64.

When QCBOR decodes an item that is a tag, it will fully decode tags
it is able to. Tags that it is unable to process are put in a list
in the QCBORItem.

Tags nest. Here the tag with index 0 has the data item as its content. The
tag with index 1 has the tag at index 0 has its content and so forth.

Deep tag nesting is rare so this implementation imposes a limit of

**Call shape [`QCBORDecode_GetNthTag`](../document.lm2#L10523):**

```lm2
document.binary\qcbor\QCBORDecode_GetNthTag(input_pCtx input_pItem input_uIndex)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:2902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2902)

Source: [qcbor_decode.c:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2898) · [qcbor_decode.h:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1129) · [LMX adapter: document.lm2:10509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10509) · [qcbor_decode.h:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1163) · [LMX adapter: document.lm2:10509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10509)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_cc95a573f602c605"></a>
## `QCBORDecode_GetNthTagOfLast`

Returns the tag numbers for last-decoded item.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `const: @QCBORDecodeContext` | [in] The decoder context. |
| `uIndex` | `uint32_t` | [in] The index of the tag to get. |

**LMX result type:** `uint64_t`.

```c
uint64_t QCBORDecode_GetNthTagOfLast ( const QCBORDecodeContext * pCtx , uint32_t uIndex )
```

**Result:** The nth tag number or CBOR_TAG_INVALID64.

This returns tags of the most recently decoded item.  See
QCBORDecode_GetNthTag(). This is particularly of use for spiffy
decode functions that don't return a `QCBORItem`.

This does not work for QCBORDecode_GetNext(),
QCBORDecode_PeekNext(), QCBORDecode_VPeekNext() or
QCBORDecode_VGetNextConsume() but these all return a

**Call shape [`QCBORDecode_GetNthTagOfLast`](../document.lm2#L13870):**

```lm2
document.binary\qcbor\QCBORDecode_GetNthTagOfLast(input_pCtx input_uIndex)
```

<details>
<summary>Details from the library documentation</summary>

QCBORItem, so it is not necessary.

If a decoding error is set, then this returns CBOR_TAG_INVALID64.

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:2929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2929)

Source: [qcbor_decode.c:2925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2925) · [qcbor_decode.h:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1166) · [LMX adapter: document.lm2:13858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13858) · [qcbor_decode.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1186) · [LMX adapter: document.lm2:13858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13858)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_db2cb44ee7e57ee0"></a>
## `QCBORDecode_GetNull`

Decode the next item as a null.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  The CBOR item to decode must be the CBOR simple value (CBOR type 7) |

```c
static void QCBORDecode_GetNull ( QCBORDecodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetNull`](../document.lm2#L13999):**

```lm2
document.binary\qcbor\QCBORDecode_GetNull(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

null. The reason to call this is to see if an error is returned
or not indicating whether the item is a CBOR null. If it is not
then the `QCBOR_ERR_UNEXPECTED_TYPE` error is set.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2617) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

Source: [qcbor_spiffy_decode.h:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1154) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1165) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetNullInMapN`](../document.lm2#L9761):**

```lm2
document.binary\qcbor\QCBORDecode_GetNullInMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2628) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

Source: [qcbor_spiffy_decode.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1168) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_f5bd69e163543174"></a>
## `QCBORDecode_GetNullInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBORDecode_GetNullInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetNullInMapSZ`](../document.lm2#L9217):**

```lm2
document.binary\qcbor\QCBORDecode_GetNullInMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2636) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

Source: [qcbor_spiffy_decode.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1172) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_9032818cd0eabe55"></a>
## `QCBORDecode_GetRegex`

Decode the next item as a regular expression.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pRegex` | `@UsefulBufC` | [out] The decoded regular expression.  This decodes a standard CBOR regex tag, integer tag number of 35, or encoded CBOR that is not a tag, that is a PERL-compatible regular expression encoded in a text string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_REGEX`, QCBOREncode_AddTRegex() and |

```c
static void QCBORDecode_GetRegex ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pRegex )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetRegex`](../document.lm2#L10969):**

```lm2
document.binary\qcbor\QCBORDecode_GetRegex(input_pCtx input_uTagRequirement input_pRegex)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_REGEX.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2912) · [LMX adapter: document.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10957)

Source: [qcbor_spiffy_decode.h:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1825) · [LMX adapter: document.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10957) · [qcbor_spiffy_decode.h:1844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1844) · [LMX adapter: document.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10957)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetRegexInMapN`](../document.lm2#L10171):**

```lm2
document.binary\qcbor\QCBORDecode_GetRegexInMapN(input_pCtx input_nLabel input_uTagRequirement input_pRegex)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2927) · [LMX adapter: document.lm2:10161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10161)

Source: [qcbor_spiffy_decode.h:1849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1849) · [LMX adapter: document.lm2:10161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10161)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_a140aa3aab0ab591"></a>
## `QCBORDecode_GetRegexInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pRegex` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetRegexInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pRegex )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetRegexInMapSZ`](../document.lm2#L9620):**

```lm2
document.binary\qcbor\QCBORDecode_GetRegexInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pRegex)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2943) · [LMX adapter: document.lm2:9610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9610)

Source: [qcbor_spiffy_decode.h:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1855) · [LMX adapter: document.lm2:9610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9610)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_9fda14ebdc9eacf6"></a>
## `QCBORDecode_GetSimple`

Decode the next item as a CBOR simple value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `puSimpleValue` | `@uint8_t` | [out] The simplle value returned.  The purpose of this is to get a CBOR simple value other than a Boolean, NULL or "undefined", but this works on all simple values. See QCBOREncode_AddSimple() for more details on simple values in general.  See QCBORDecode_GetBool(), QCBORDecode_GetNull(), QCBORDecode_GetUndefined() for the preferred way of getting those simple values. |

```c
void QCBORDecode_GetSimple ( QCBORDecodeContext * pCtx , uint8_t * puSimpleValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetSimple`](../document.lm2#L10648):**

```lm2
document.binary\qcbor\QCBORDecode_GetSimple(input_pCtx input_puSimpleValue)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:4657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4657)

Source: [qcbor_decode.c:4653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4653) · [qcbor_spiffy_decode.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1199) · [LMX adapter: document.lm2:10638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10638) · [qcbor_spiffy_decode.h:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1215) · [LMX adapter: document.lm2:10638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10638)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_04e2d4372bf0581d"></a>
## `QCBORDecode_GetSimpleInMapN`

Public function, see header qcbor/qcbor_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `puSimpleValue` | `@uint8_t` | Receives the CBOR simple-value code. † |

```c
void QCBORDecode_GetSimpleInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t * puSimpleValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetSimpleInMapN`](../document.lm2#L9911):**

```lm2
document.binary\qcbor\QCBORDecode_GetSimpleInMapN(input_pCtx input_nLabel input_puSimpleValue)
```

**C implementation:** [qcbor_decode.c:4668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4668)

Source: [qcbor_decode.c:4664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4664) · [qcbor_spiffy_decode.h:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1218) · [LMX adapter: document.lm2:9902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9902) · [qcbor_decode.c:4664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4664)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_7b6bcef90ca90c5c"></a>
## `QCBORDecode_GetSimpleInMapSZ`

Public function, see header qcbor/qcbor_decode.h file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `puSimpleValue` | `@uint8_t` | Receives the CBOR simple-value code. † |

```c
void QCBORDecode_GetSimpleInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t * puSimpleValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetSimpleInMapSZ`](../document.lm2#L9368):**

```lm2
document.binary\qcbor\QCBORDecode_GetSimpleInMapSZ(input_pCtx input_szLabel input_puSimpleValue)
```

**C implementation:** [qcbor_decode.c:4681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4681)

Source: [qcbor_decode.c:4677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4677) · [qcbor_spiffy_decode.h:1223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1223) · [LMX adapter: document.lm2:9359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9359) · [qcbor_decode.c:4677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4677)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_c752c68d97cb1a7c"></a>
## `QCBORDecode_GetTextString`

Decode the next item as a text string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pText` | `@UsefulBufC` | [out] The decoded byte string.  The CBOR item to decode must be a text string, CBOR type 3.  Please see `Decode`-Errors-Overview "Decode Errors Overview". It the CBOR item to decode is not a text string, the |

```c
static void QCBORDecode_GetTextString ( QCBORDecodeContext * pCtx , UsefulBufC * pText )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetTextString`](../document.lm2#L10504):**

```lm2
document.binary\qcbor\QCBORDecode_GetTextString(input_pCtx input_pText)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_UNEXPECTED_TYPE error is set.

This does no translation of line endings. See QCBOREncode_AddText()
for a discussion of line endings in CBOR.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2571) · [LMX adapter: document.lm2:10495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10495)

Source: [qcbor_spiffy_decode.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-488) · [LMX adapter: document.lm2:10495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10495) · [qcbor_spiffy_decode.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-504) · [LMX adapter: document.lm2:10495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10495)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetTextStringInMapN`](../document.lm2#L9843):**

```lm2
document.binary\qcbor\QCBORDecode_GetTextStringInMapN(input_pCtx input_nLabel input_pText)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2585) · [LMX adapter: document.lm2:9835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9835)

Source: [qcbor_spiffy_decode.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-508) · [LMX adapter: document.lm2:9835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9835)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_2560018ff2cb1db7"></a>
## `QCBORDecode_GetTextStringInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `pText` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetTextStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , UsefulBufC * pText )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetTextStringInMapSZ`](../document.lm2#L9299):**

```lm2
document.binary\qcbor\QCBORDecode_GetTextStringInMapSZ(input_pCtx input_szLabel input_pText)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2602) · [LMX adapter: document.lm2:9291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9291)

Source: [qcbor_spiffy_decode.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-513) · [LMX adapter: document.lm2:9291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9291)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_51538dae0c49d0db"></a>
## `QCBORDecode_GetUInt64`

Decode next item into an unsigned 64-bit integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `puValue` | `@uint64_t` | [out] The returned 64-bit unsigned integer.  This is the same as QCBORDecode_GetInt64(), but returns an unsigned integer and thus can only decode CBOR positive integers. |

```c
static void QCBORDecode_GetUInt64 ( QCBORDecodeContext * pCtx , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64`](../document.lm2#L10633):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64(input_pCtx input_puValue)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_NUMBER_SIGN_CONVERSION is set if the input is a negative
integer.

Please see `Decode`-Errors-Overview "Decode Errors Overview".

See also QCBORDecode_GetUInt64Convert() and QCBORDecode_GetUInt64ConvertAll().

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2222) · [LMX adapter: document.lm2:10625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10625)

Source: [qcbor_spiffy_decode.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-355) · [LMX adapter: document.lm2:10625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10625) · [qcbor_spiffy_decode.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-371) · [LMX adapter: document.lm2:10625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10625)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_801c46144f508163"></a>
## `QCBORDecode_GetUInt64Convert`

Decode next item as an unsigned 64-bit integer with basic conversions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `puValue` | `@uint64_t` | [out] The returned 64-bit unsigned integer.  This is the same as QCBORDecode_GetInt64Convert(), but returns an unsigned integer and thus sets `QCBOR_ERR_NUMBER_SIGN_CONVERSION` if the value to be decoded is negatve.  If floating-point HW use is disabled this will set |

```c
static void QCBORDecode_GetUInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64Convert`](../document.lm2#L10747):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
encountered. If half-precision support is disabled, this will set
QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number
is encountered.

If floating-point usage is disabled this will set
QCBOR_ERR_ALL_FLOAT_DISABLED if a floating point value is
encountered.

See also QCBORDecode_GetUInt64Convert() and
QCBORDecode_GetUInt64ConvertAll().

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2185) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735)

Source: [qcbor_spiffy_decode.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-385) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735) · [qcbor_spiffy_decode.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-410) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_ec2820adcacffe4e"></a>
## `QCBORDecode_GetUInt64ConvertAll`

Decode next item into an unsigned 64-bit integer with conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uConvertTypes` | `uint32_t` | [in] The integer conversion options. |
| `puValue` | `@uint64_t` | [out] The returned 64-bit unsigned integer.  This is the same as QCBORDecode_GetInt64ConvertAll(), but returns an unsigned integer and thus sets `QCBOR_ERR_NUMBER_SIGN_CONVERSION` if the value to be decoded is negatve.  See also QCBORDecode_GetUInt64() and QCBORDecode_GetUInt64Convert(). |

```c
void QCBORDecode_GetUInt64ConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64ConvertAll`](../document.lm2#L10758):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertAll(input_pCtx input_uConvertTypes input_puValue)
```

**C implementation:** [qcbor_decode.c:6195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6195)

Source: [qcbor_spiffy_decode.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-427) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735) · [qcbor_spiffy_decode.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-441) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetUInt64ConvertAllInMapN`](../document.lm2#L10012):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
```

**C implementation:** [qcbor_decode.c:6223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6223)

Source: [qcbor_spiffy_decode.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-446) · [LMX adapter: document.lm2:10001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10001)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_9ad6ff6216da4f4d"></a>
## `QCBORDecode_GetUInt64ConvertAllInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
void QCBORDecode_GetUInt64ConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64ConvertAllInMapSZ`](../document.lm2#L9469):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
```

**C implementation:** [qcbor_decode.c:6256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6256)

Source: [qcbor_spiffy_decode.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-452) · [LMX adapter: document.lm2:9458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9458)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetUInt64ConvertInMapN`](../document.lm2#L10021):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2194) · [LMX adapter: document.lm2:10001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10001)

Source: [qcbor_spiffy_decode.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-415) · [LMX adapter: document.lm2:10001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10001)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_da46b3f11f7aa5ed"></a>
## `QCBORDecode_GetUInt64ConvertInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetUInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64ConvertInMapSZ`](../document.lm2#L9478):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2208) · [LMX adapter: document.lm2:9458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9458)

Source: [qcbor_spiffy_decode.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-421) · [LMX adapter: document.lm2:9458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9458)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetUInt64InMapN`](../document.lm2#L9897):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64InMapN(input_pCtx input_nLabel input_puValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2228) · [LMX adapter: document.lm2:9888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9888)

Source: [qcbor_spiffy_decode.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-375) · [LMX adapter: document.lm2:9888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9888)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_563fe7284d056dfe"></a>
## `QCBORDecode_GetUInt64InMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |

```c
static void QCBORDecode_GetUInt64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint64_t * puValue )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUInt64InMapSZ`](../document.lm2#L9354):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64InMapSZ(input_pCtx input_szLabel input_puValue)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2239) · [LMX adapter: document.lm2:9345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9345)

Source: [qcbor_spiffy_decode.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-380) · [LMX adapter: document.lm2:9345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9345)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_c29ae75e9a8d8d5a"></a>
## `QCBORDecode_GetURI`

Decode the next item as a URI.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `uTagRequirement` | `uint8_t` | [in] One of `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pURI` | `@UsefulBufC` | [out] The decoded URI.  This decodes a standard CBOR URI tag, integer tag number of 32, or encoded CBOR that is not a tag, that is a URI encoded in a text string.  Please see `Decode`-Errors-Overview "Decode Errors Overview".  See `Tag`-Usage for discussion on tag requirements.  See also `CBOR_TAG_URI`, QCBOREncode_AddTURI() and |

```c
static void QCBORDecode_GetURI ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pURI )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetURI`](../document.lm2#L10985):**

```lm2
document.binary\qcbor\QCBORDecode_GetURI(input_pCtx input_uTagRequirement input_pURI)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_TYPE_URI.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2769) · [LMX adapter: document.lm2:10973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10973)

Source: [qcbor_spiffy_decode.h:1715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1715) · [LMX adapter: document.lm2:10973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10973) · [qcbor_spiffy_decode.h:1734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1734) · [LMX adapter: document.lm2:10973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10973)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetURIInMapN`](../document.lm2#L10185):**

```lm2
document.binary\qcbor\QCBORDecode_GetURIInMapN(input_pCtx input_nLabel input_uTagRequirement input_pURI)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2784) · [LMX adapter: document.lm2:10175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10175)

Source: [qcbor_spiffy_decode.h:1739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1739) · [LMX adapter: document.lm2:10175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10175)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_fb62d6ebba42dfff"></a>
## `QCBORDecode_GetURIInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pURI` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBORDecode_GetURIInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pURI )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetURIInMapSZ`](../document.lm2#L9634):**

```lm2
document.binary\qcbor\QCBORDecode_GetURIInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pURI)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2800) · [LMX adapter: document.lm2:9624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9624)

Source: [qcbor_spiffy_decode.h:1745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1745) · [LMX adapter: document.lm2:9624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9624)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_7d2eb9efd5c3f890"></a>
## `QCBORDecode_GetUndefined`

Decode the next item as a CBOR "undefined" item.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  The CBOR item to decode must be the CBOR simple value (CBOR type 7) |

```c
static void QCBORDecode_GetUndefined ( QCBORDecodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUndefined`](../document.lm2#L14006):**

```lm2
document.binary\qcbor\QCBORDecode_GetUndefined(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

undefined. The reason to call this is to see if an error is
returned or not indicating whether the item is a CBOR undefed
item. If it is not then the `QCBOR_ERR_UNEXPECTED_TYPE` error is
set.

</details>

**Implementation in header:** [qcbor_spiffy_decode.h:2644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2644) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

Source: [qcbor_spiffy_decode.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1176) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1188) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBORDecode_GetUndefinedInMapN`](../document.lm2#L9767):**

```lm2
document.binary\qcbor\QCBORDecode_GetUndefinedInMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2655) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

Source: [qcbor_spiffy_decode.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1191) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_26f242b70a10b3c6"></a>
## `QCBORDecode_GetUndefinedInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBORDecode_GetUndefinedInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_GetUndefinedInMapSZ`](../document.lm2#L9223):**

```lm2
document.binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_spiffy_decode.h:2663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2663) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

Source: [qcbor_spiffy_decode.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1195) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_65483e9b2ce7864a"></a>
## `QCBORDecode_Init`

Initialize the CBOR decoder context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The context to initialize. |
| `EncodedCBOR` | `UsefulBufC` | [in] The buffer with CBOR encoded bytes to be decoded. |
| `nMode` | `QCBORDecodeMode` | [in] See below and `QCBORDecodeMode`.  Initialize context for a pre-order traversal of the encoded CBOR tree.  Most CBOR decoding can be completed by calling this function to start and QCBORDecode_GetNext() in a loop.  If indefinite-length strings are to be decoded, then QCBORDecode_SetMemPool() or QCBORDecode_SetUpAllocator() must be called to set up a string allocator.  Three decoding modes are supported.  In normal mode, @ref QCBOR_DECODE_MODE_NORMAL, maps are decoded and strings and integers are accepted as map labels. If a label is other than these, the error `QCBOR_ERR_MAP_LABEL_TYPE` is returned by QCBORDecode_GetNext().  In strings-only mode, `QCBOR_DECODE_MODE_MAP_STRINGS_ONLY`, only text strings are accepted for map labels.  This lines up with CBOR that converts to JSON. The error `QCBOR_ERR_MAP_LABEL_TYPE` is returned by QCBORDecode_GetNext() if anything but a text string label is encountered.  In `QCBOR_DECODE_MODE_MAP_AS_ARRAY` maps are treated as special arrays.  They will be returned with special `uDataType` @ref QCBOR_TYPE_MAP_AS_ARRAY and `uCount`, the number of items, will be double what it would be for a normal map because the labels are also counted. This mode is useful for decoding CBOR that has labels that are not integers or text strings, but the caller must manage much of the map decoding. |

```c
void QCBORDecode_Init ( QCBORDecodeContext * pCtx , UsefulBufC EncodedCBOR , QCBORDecodeMode nMode )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Init`](../document.lm2#L9167):**

```lm2
document.binary\qcbor\QCBORDecode_Init(input_pCtx input_EncodedCBOR input_nMode)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header file

</details>

**C implementation:** [qcbor_decode.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-656)

Source: [qcbor_decode.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-652) · [qcbor_decode.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-666) · [LMX adapter: document.lm2:9146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9146) · [qcbor_decode.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-704) · [LMX adapter: document.lm2:9146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9146)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_f90a71f4dabd3f9b"></a>
## `QCBORDecode_IsNotWellFormedError`

Whether an error indicates non-well-formed CBOR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uErr` | `QCBORError` | [in] The QCBOR error code. |

**LMX result type:** `native_bool`.

```c
static bool QCBORDecode_IsNotWellFormedError ( QCBORError uErr )
```

**Result:** `true` if the error code indicates non-well-formed CBOR.

**Call shape [`QCBORDecode_IsNotWellFormedError`](../document.lm2#L8671):**

```lm2
document.binary\qcbor\QCBORDecode_IsNotWellFormedError(input_uErr)
```

**Implementation in header:** [qcbor_decode.h:1670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1670) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664)

Source: [qcbor_decode.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1317) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664) · [qcbor_decode.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1324) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_571879618416c0c7"></a>
## `QCBORDecode_IsTagged`

Deprecated -- Determine if a CBOR item is a particular tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pItem` | `const: @QCBORItem` | [in] The CBOR item to check. |
| `uTag` | `uint64_t` | [in] The tag to check, one of `CBOR_TAG_XXX`, for example, `CBOR_TAG_DATE_STRING`. |

**LMX result type:** `native_bool`.

```c
bool QCBORDecode_IsTagged ( QCBORDecodeContext * pCtx , const QCBORItem * pItem , uint64_t uTag )
```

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

**Call shape [`QCBORDecode_IsTagged`](../document.lm2#L10545):**

```lm2
document.binary\qcbor\QCBORDecode_IsTagged(input_pCtx input_pItem input_uTag)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2826)

Source: [qcbor_decode.c:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2822) · [qcbor_decode.h:1556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1556) · [LMX adapter: document.lm2:10528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10528) · [qcbor_decode.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1582) · [LMX adapter: document.lm2:10528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10528)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_7a39bb14e002db6a"></a>
## `QCBORDecode_IsUnrecoverableError`

Whether a decoding error is recoverable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uErr` | `QCBORError` | [in] The QCBOR error code. |

**LMX result type:** `native_bool`.

```c
static bool QCBORDecode_IsUnrecoverableError ( QCBORError uErr )
```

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

**Call shape [`QCBORDecode_IsUnrecoverableError`](../document.lm2#L8684):**

```lm2
document.binary\qcbor\QCBORDecode_IsUnrecoverableError(input_uErr)
```

<details>
<summary>Details from the library documentation</summary>

QCBORError.

</details>

**Implementation in header:** [qcbor_decode.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1681) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664)

Source: [qcbor_decode.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1327) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664) · [qcbor_decode.h:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1347) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_d951d800ddd3c79e"></a>
## `QCBORDecode_PartialFinish`

Return number of bytes consumed so far.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The context to check. |
| `puConsumed` | `@size_t` | [out] The number of bytes consumed so far. May be `NULL.` |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_PartialFinish ( QCBORDecodeContext * pCtx , size_t * puConsumed )
```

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

**Call shape [`QCBORDecode_PartialFinish`](../document.lm2#L10620):**

```lm2
document.binary\qcbor\QCBORDecode_PartialFinish(input_pCtx input_puConsumed)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:2853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2853)

Source: [qcbor_decode.c:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2849) · [qcbor_decode.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1231) · [LMX adapter: document.lm2:10604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10604) · [qcbor_decode.h:1257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1257) · [LMX adapter: document.lm2:10604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10604)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_f87265f93f97a317"></a>
## `QCBORDecode_PeekNext`

Get the next data item without consuming it without use of internal error state.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item.  This is the same as QCBORDecode_VPeekNext() except it doesn't set the internal decoding error and will attempt to decode even if the decoder is in the error state. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_PeekNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Native result:** `QCBORError`.

**Call shape [`QCBORDecode_PeekNext`](../document.lm2#L10312):**

```lm2
document.binary\qcbor\QCBORDecode_PeekNext(input_pCtx input_pDecodedItem)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:2721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2721)

Source: [qcbor_decode.c:2717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2717) · [qcbor_decode.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1052) · [LMX adapter: document.lm2:10293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10293) · [qcbor_decode.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1064) · [LMX adapter: document.lm2:10293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10293)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_5b008b01cfe3c1ed"></a>
## `QCBORDecode_Private_EnterBoundedMapOrArray`

Semi-private funcion used by public inline functions. See qcbor_decode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uType` | `uint8_t` | Expected QCBOR item/container type used to validate the selected decoded item. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_EnterBoundedMapOrArray ( QCBORDecodeContext * pCtx , uint8_t uType , QCBORItem * pItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_EnterBoundedMapOrArray`](../document.lm2#L10849):**

```lm2
document.binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(input_pCtx input_uType input_pItem)
```

**C implementation:** [qcbor_decode.c:4160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4160)

Source: [qcbor_spiffy_decode.h:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2068) · [LMX adapter: document.lm2:10840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10840) · [qcbor_spiffy_decode.h:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2070) · [LMX adapter: document.lm2:10840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10840) · [qcbor_spiffy_decode.h:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2068) · [LMX adapter: document.lm2:10840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10840)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_7a15f3ff18fbde70"></a>
## `QCBORDecode_Private_ExitBoundedMapOrArray`

Semi-private funcion used by public inline functions. See qcbor_decode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `uType` | `uint8_t` | Expected QCBOR item/container type used to validate the selected decoded item. † |

```c
void QCBORDecode_Private_ExitBoundedMapOrArray ( QCBORDecodeContext * pCtx , uint8_t uType )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_ExitBoundedMapOrArray`](../document.lm2#L10787):**

```lm2
document.binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(input_pCtx input_uType)
```

**C implementation:** [qcbor_decode.c:4299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4299)

Source: [qcbor_spiffy_decode.h:2074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2074) · [LMX adapter: document.lm2:10780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10780) · [qcbor_spiffy_decode.h:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2076) · [LMX adapter: document.lm2:10780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10780) · [qcbor_spiffy_decode.h:2074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2074) · [LMX adapter: document.lm2:10780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10780)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_56d2907f64f7d6f7"></a>
## `QCBORDecode_Private_GetArrayOrMap`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetArrayOrMap`](../document.lm2#L10865):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetArrayOrMap(input_pCtx input_uType input_pItem input_pEncodedCBOR)
```

**C implementation:** [qcbor_decode.c:3637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3637)

Source: [qcbor_spiffy_decode.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2274) · [LMX adapter: document.lm2:10854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10854) · [qcbor_spiffy_decode.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2276) · [LMX adapter: document.lm2:10854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10854) · [qcbor_spiffy_decode.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2274) · [LMX adapter: document.lm2:10854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10854)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_5664cafa407a243a"></a>
## `QCBORDecode_Private_GetDoubleConvert`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetDoubleConvert`](../document.lm2#L10689):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetDoubleConvert(input_pCtx input_uConvertTypes input_pValue input_pItem)
```

**C implementation:** [qcbor_decode.c:6376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6376)

Source: [qcbor_spiffy_decode.h:2105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2105) · [LMX adapter: document.lm2:10678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10678) · [qcbor_spiffy_decode.h:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2107) · [LMX adapter: document.lm2:10678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10678) · [qcbor_spiffy_decode.h:2105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2105) · [LMX adapter: document.lm2:10678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10678)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_f7b3fd051f9181b8"></a>
## `QCBORDecode_Private_GetDoubleConvertInMapN`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetDoubleConvertInMapN`](../document.lm2#L9952):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue input_pItem)
```

**C implementation:** [qcbor_decode.c:6404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6404)

Source: [qcbor_spiffy_decode.h:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2112) · [LMX adapter: document.lm2:9939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9939) · [qcbor_spiffy_decode.h:2114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2114) · [LMX adapter: document.lm2:9939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9939) · [qcbor_spiffy_decode.h:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2112) · [LMX adapter: document.lm2:9939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9939)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_eebb4071c7a5f6cc"></a>
## `QCBORDecode_Private_GetDoubleConvertInMapSZ`

Semi-private funcion used by public inline functions. See qcbor_decode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `pdValue` | `@double` | Receives the decoded floating-point numeric value as a double. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_GetDoubleConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue , QCBORItem * pItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetDoubleConvertInMapSZ`](../document.lm2#L9409):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue input_pItem)
```

**C implementation:** [qcbor_decode.c:6433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6433)

Source: [qcbor_spiffy_decode.h:2120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2120) · [LMX adapter: document.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9396) · [qcbor_spiffy_decode.h:2122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2122) · [LMX adapter: document.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9396) · [qcbor_spiffy_decode.h:2120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2120) · [LMX adapter: document.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9396)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_0522e8e7ca85bde7"></a>
## `QCBORDecode_Private_GetInt64Convert`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetInt64Convert`](../document.lm2#L10730):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue input_pItem)
```

<details>
<summary>Details from the library documentation</summary>

Almost-public method to decode a number and convert to int64_t (semi-private).

</details>

**C implementation:** [qcbor_decode.c:5590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5590)

Source: [qcbor_decode.c:5579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5579) · [qcbor_spiffy_decode.h:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2080) · [LMX adapter: document.lm2:10719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10719) · [qcbor_spiffy_decode.h:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2082) · [LMX adapter: document.lm2:10719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10719)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_1d18962b5ec167d0"></a>
## `QCBORDecode_Private_GetInt64ConvertInMapN`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetInt64ConvertInMapN`](../document.lm2#L9996):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue input_pItem)
```

<details>
<summary>Details from the library documentation</summary>

Almost-public method to decode a number and convert to int64_t (semi-private).

</details>

**C implementation:** [qcbor_decode.c:5617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5617)

Source: [qcbor_decode.c:5605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5605) · [qcbor_spiffy_decode.h:2087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2087) · [LMX adapter: document.lm2:9982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9982) · [qcbor_spiffy_decode.h:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2089) · [LMX adapter: document.lm2:9982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9982)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_f6d5c30954f1a357"></a>
## `QCBORDecode_Private_GetInt64ConvertInMapSZ`

Semi-private funcion used by public inline functions. See qcbor_decode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `szLabel` | `const: @char` | [in] Label to find in map. |
| `uConvertTypes` | `uint32_t` | [in] Bit mask list of conversion options. |
| `pnValue` | `@int64_t` | [out] Result of the conversion. |
| `pItem` | `@QCBORItem` | [in,out] Temporary space to store Item, returned item.  See QCBORDecode_GetInt64ConvertInMapSZ(). |

```c
void QCBORDecode_Private_GetInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue , QCBORItem * pItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetInt64ConvertInMapSZ`](../document.lm2#L9453):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue input_pItem)
```

<details>
<summary>Details from the library documentation</summary>

Almost-public method to decode a number and convert to int64_t (semi-private).

</details>

**C implementation:** [qcbor_decode.c:5645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5645)

Source: [qcbor_decode.c:5633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5633) · [qcbor_spiffy_decode.h:2095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2095) · [LMX adapter: document.lm2:9439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9439) · [qcbor_spiffy_decode.h:2097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2097) · [LMX adapter: document.lm2:9439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9439)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_302e9db6f3f24ce6"></a>
## `QCBORDecode_Private_GetMIME`

Semi-private funcion used by public inline functions. See qcbor_decode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `pItem` | `const: @QCBORItem` | Decoded CBOR item with its type, label and value. † |
| `pMessage` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |
| `pbIsTag257` | `@native_bool` | Receives whether the MIME message uses CBOR tag 257 rather than the text MIME tag. † |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBORDecode_Private_GetMIME ( uint8_t uTagRequirement , const QCBORItem * pItem , UsefulBufC * pMessage , bool * pbIsTag257 )
```

**Native result:** `QCBORError`.

**Call shape [`QCBORDecode_Private_GetMIME`](../document.lm2#L13887):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetMIME(input_uTagRequirement input_pItem input_pMessage input_pbIsTag257)
```

**C implementation:** [qcbor_decode.c:5035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5035)

Source: [qcbor_spiffy_decode.h:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2173) · [LMX adapter: document.lm2:13875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13875) · [qcbor_spiffy_decode.h:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2175) · [LMX adapter: document.lm2:13875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13875) · [qcbor_spiffy_decode.h:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2173) · [LMX adapter: document.lm2:13875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13875)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_f0cecab83943d12d"></a>
## `QCBORDecode_Private_GetTaggedString`

Semi-private funcion used by public inline functions. See qcbor_decode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `TagSpec` | `QCBOR_Private_TagSpec` | Accepted CBOR tag/type combinations for this tagged-string decoding operation. † |
| `pBstr` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_Private_GetTaggedString ( QCBORDecodeContext * pCtx , QCBOR_Private_TagSpec TagSpec , UsefulBufC * pBstr )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetTaggedString`](../document.lm2#L9141):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetTaggedString(input_pCtx input_TagSpec input_pBstr)
```

**C implementation:** [qcbor_decode.c:4888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4888)

Source: [qcbor_spiffy_decode.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2151) · [LMX adapter: document.lm2:9131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9131) · [qcbor_spiffy_decode.h:2153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2153) · [LMX adapter: document.lm2:9131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9131) · [qcbor_spiffy_decode.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2151) · [LMX adapter: document.lm2:9131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9131)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_c80661fbe60b893c"></a>
## `QCBORDecode_Private_GetTaggedStringInMapN`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetTaggedStringInMapN`](../document.lm2#L9795):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(input_pCtx input_nLabel input_TagSpec input_pString)
```

**C implementation:** [qcbor_decode.c:3944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3944)

Source: [qcbor_spiffy_decode.h:2158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2158) · [LMX adapter: document.lm2:9783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9783) · [qcbor_spiffy_decode.h:2160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2160) · [LMX adapter: document.lm2:9783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9783) · [qcbor_spiffy_decode.h:2158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2158) · [LMX adapter: document.lm2:9783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9783)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_2428de3807fdc886"></a>
## `QCBORDecode_Private_GetTaggedStringInMapSZ`

Semi-private funcion used by public inline functions. See qcbor_decode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `TagSpec` | `QCBOR_Private_TagSpec` | Accepted CBOR tag/type combinations for this tagged-string decoding operation. † |
| `pString` | `@UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBORDecode_Private_GetTaggedStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBOR_Private_TagSpec TagSpec , UsefulBufC * pString )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetTaggedStringInMapSZ`](../document.lm2#L9251):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(input_pCtx input_szLabel input_TagSpec input_pString)
```

**C implementation:** [qcbor_decode.c:3969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3969)

Source: [qcbor_spiffy_decode.h:2165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2165) · [LMX adapter: document.lm2:9239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9239) · [qcbor_spiffy_decode.h:2167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2167) · [LMX adapter: document.lm2:9239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9239) · [qcbor_spiffy_decode.h:2165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2165) · [LMX adapter: document.lm2:9239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9239)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_ae754ec887b38f9d"></a>
## `QCBORDecode_Private_GetUInt64Convert`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetUInt64Convert`](../document.lm2#L10775):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue input_pItem)
```

**C implementation:** [qcbor_decode.c:6000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6000)

Source: [qcbor_spiffy_decode.h:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2043) · [LMX adapter: document.lm2:10763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10763) · [qcbor_spiffy_decode.h:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2045) · [LMX adapter: document.lm2:10763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10763) · [qcbor_spiffy_decode.h:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2043) · [LMX adapter: document.lm2:10763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10763)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_b2b95ee9d6aa6758"></a>
## `QCBORDecode_Private_GetUInt64ConvertInMapN`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapN`](../document.lm2#L10040):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue input_pItem)
```

**C implementation:** [qcbor_decode.c:6028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6028)

Source: [qcbor_spiffy_decode.h:2051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2051) · [LMX adapter: document.lm2:10026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10026) · [qcbor_spiffy_decode.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2053) · [LMX adapter: document.lm2:10026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10026) · [qcbor_spiffy_decode.h:2051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2051) · [LMX adapter: document.lm2:10026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10026)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_3a96df8b7b7e60e0"></a>
## `QCBORDecode_Private_GetUInt64ConvertInMapSZ`

Semi-private funcion used by public inline functions. See qcbor_decode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | CBOR decoder context that tracks the encoded input and current decoding position. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uConvertTypes` | `uint32_t` | Flags selecting the allowed numeric conversions. † |
| `puValue` | `@uint64_t` | Receives the decoded unsigned integer value, after any conversion requested by this decoder operation. † |
| `pItem` | `@QCBORItem` | Decoded CBOR item with its type, label and value. † |

```c
void QCBORDecode_Private_GetUInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue , QCBORItem * pItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../document.lm2#L9497):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue input_pItem)
```

**C implementation:** [qcbor_decode.c:6057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6057)

Source: [qcbor_spiffy_decode.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2060) · [LMX adapter: document.lm2:9483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9483) · [qcbor_spiffy_decode.h:2062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2062) · [LMX adapter: document.lm2:9483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9483) · [qcbor_spiffy_decode.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2060) · [LMX adapter: document.lm2:9483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9483)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_8203417f995bc9ca"></a>
## `QCBORDecode_Private_SearchAndGetArrayOrMap`

Semi-private funcion used by public inline functions. See qcbor_decode.c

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

**Native result:** `void`.

**Call shape [`QCBORDecode_Private_SearchAndGetArrayOrMap`](../document.lm2#L10411):**

```lm2
document.binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(input_pCtx input_pTarget input_pItem input_pEncodedCBOR)
```

<details>
<summary>Details from the library documentation</summary>

Semi-private. Get pointer, length and item count of an array or map.

</details>

**C implementation:** [qcbor_decode.c:3736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3736)

Source: [qcbor_decode.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3725) · [qcbor_spiffy_decode.h:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2282) · [LMX adapter: document.lm2:10400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10400) · [qcbor_spiffy_decode.h:2284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2284) · [LMX adapter: document.lm2:10400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10400)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_76ff5b7be265bff9"></a>
## `QCBORDecode_RetrieveUndecodedInput`

Retrieve the undecoded input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |

**LMX result type:** `UsefulBufC`.

```c
static UsefulBufC QCBORDecode_RetrieveUndecodedInput ( QCBORDecodeContext * pCtx )
```

**Result:** The input that was given to QCBORDecode_Init().

A simple convenience method, should it be useful to get the original input back.

**Call shape [`QCBORDecode_RetrieveUndecodedInput`](../document.lm2#L13947):**

```lm2
document.binary\qcbor\QCBORDecode_RetrieveUndecodedInput(input_pCtx)
```

**Implementation in header:** [qcbor_decode.h:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1650) · [LMX adapter: document.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13939)

Source: [qcbor_decode.h:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1260) · [LMX adapter: document.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13939) · [qcbor_decode.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1270) · [LMX adapter: document.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13939)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_ccbcbd1666b2789f"></a>
## `QCBORDecode_Rewind`

Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context.  If an array, map or wrapping byte string has been entered this sets the traversal cursor to its beginning. If several arrays, maps or byte strings have been entered, this sets the traversal cursor to the beginning of the one most recently entered.  If no map or array has been entered, this resets the traversal cursor to the beginning of the input CBOR.  This also resets the error state. |

```c
void QCBORDecode_Rewind ( QCBORDecodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_Rewind`](../document.lm2#L14016):**

```lm2
document.binary\qcbor\QCBORDecode_Rewind(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:3263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3263)

Source: [qcbor_decode.c:3259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3259) · [qcbor_spiffy_decode.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-942) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-959) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_0167fbf710a5c6d6"></a>
## `QCBORDecode_SetCallerConfiguredTagList`

Deprecated -- Configure list of caller-selected tags to be recognized.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decode context. |
| `pTagList` | `const: @QCBORTagListIn` | [out] Structure holding the list of tags to configure.  Tag handling has been revised and it is no longer ncessary to use this.  See QCBORDecode_GetNthTag(). |

```c
void QCBORDecode_SetCallerConfiguredTagList ( QCBORDecodeContext * pCtx , const QCBORTagListIn * pTagList )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_SetCallerConfiguredTagList`](../document.lm2#L10558):**

```lm2
document.binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(input_pCtx input_pTagList)
```

<details>
<summary>Details from the library documentation</summary>

Deprecated public function, see header file

</details>

**C implementation:** [qcbor_decode.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-698)

Source: [qcbor_decode.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-694) · [qcbor_decode.h:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1542) · [LMX adapter: document.lm2:10550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10550) · [qcbor_decode.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1552) · [LMX adapter: document.lm2:10550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10550)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_d11ccf369440d35e"></a>
## `QCBORDecode_SetError`

Manually set error condition, or set user-defined error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `uError` | `QCBORError` | [in] The error code to set.  Once set, none of the QCBORDecode methods will do anything and the error code set will stay until cleared with QCBORDecode_GetAndResetError().  A user-defined error can be set deep in some decoding layers to short-circuit further decoding and propagate up.  When the error condition is set, QCBORDecode_VGetNext() will always return an item with data and label type as `QCBOR_TYPE_NONE`.  The main intent of this is to set a user-defined error code in the range of `QCBOR_ERR_FIRST_USER_DEFINED` to |

```c
static void QCBORDecode_SetError ( QCBORDecodeContext * pCtx , QCBORError uError )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_SetError`](../document.lm2#L9103):**

```lm2
document.binary\qcbor\QCBORDecode_SetError(input_pCtx input_uError)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_LAST_USER_DEFINED, but it is OK to set QCBOR-defined
error codes too.

</details>

**Implementation in header:** [qcbor_decode.h:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1693) · [LMX adapter: document.lm2:9091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9091)

Source: [qcbor_decode.h:1350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1350) · [LMX adapter: document.lm2:9091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9091) · [qcbor_decode.h:1371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1371) · [LMX adapter: document.lm2:9091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9091)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_d264ed79f438c7c1"></a>
## `QCBORDecode_SetMemPool`

Set up the MemPool string allocator for indefinite-length strings.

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

**Call shape [`QCBORDecode_SetMemPool`](../document.lm2#L9199):**

```lm2
document.binary\qcbor\QCBORDecode_SetMemPool(input_pCtx input_MemPool input_bAllStrings)
```

<details>
<summary>Details from the library documentation</summary>

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:3105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3105)

Source: [qcbor_decode.c:3101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3101) · [qcbor_decode.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-707) · [LMX adapter: document.lm2:9172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9172) · [qcbor_decode.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-754) · [LMX adapter: document.lm2:9172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9172)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_825025ca7b5c0f11"></a>
## `QCBORDecode_SetUpAllocator`

Sets up a custom string allocator for indefinite-length strings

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

**Native result:** `void`.

**Call shape [`QCBORDecode_SetUpAllocator`](../document.lm2#L9126):**

```lm2
document.binary\qcbor\QCBORDecode_SetUpAllocator(input_pCtx input_pfAllocateFunction input_pAllocateContext input_bAllStrings)
```

<details>
<summary>Details from the library documentation</summary>

QCBORDecode_MakeMallocStringAllocator(). It will return a
function and pointer that can be given here as `pAllocatorFunction`
and `pAllocatorContext.` It uses standard `malloc`() so `free`()
must be called on all strings marked by `uDataAlloc` @c == `1` or
uLabelAlloc @c == `1` in `QCBORItem`. Note this is in a
separate GitHub repository.

Public function, see header file

</details>

**C implementation:** [qcbor_decode.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-680)

Source: [qcbor_decode.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-676) · [qcbor_decode.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-759) · [LMX adapter: document.lm2:9108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9108) · [qcbor_decode.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-793) · [LMX adapter: document.lm2:9108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9108)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_41e3bf8a693424ba"></a>
## `QCBORDecode_Tell`

Get the current traversal cursort offset in the input CBOR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |

**LMX result type:** `uint32_t`.

```c
static uint32_t QCBORDecode_Tell ( QCBORDecodeContext * pCtx )
```

**Result:** The traversal cursor offset or `UINT32_MAX.`

The position returned is always the start of the next item that
would be next decoded with QCBORDecode_VGetNext(). The cursor
returned may be at the end of the input in which case the next call
to QCBORDecode_VGetNext() will result in the @ref
QCBOR_ERR_NO_MORE_ITEMS. See also QCBORDecode_AtEnd().

If the decoder is in error state from previous decoding,

**Call shape [`QCBORDecode_Tell`](../document.lm2#L13961):**

```lm2
document.binary\qcbor\QCBORDecode_Tell(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_decode.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1639) · [LMX adapter: document.lm2:13951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13951)

Source: [qcbor_decode.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1067) · [LMX adapter: document.lm2:13951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13951) · [qcbor_decode.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1110) · [LMX adapter: document.lm2:13951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13951)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_0abfc7e49af93ae4"></a>
## `QCBORDecode_VGetNext`

Get the next item (integer, byte string, array...) in the preorder traversal of the CBOR tree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item. |

```c
void QCBORDecode_VGetNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Native result:** `void`.

**Upstream example:**

```c
Data Item           Nesting Level
integer                     0
byte string                 0
```

**Upstream example:**

```c
Data Item           Nesting Level
integer                     0
array with 2 items          0
   byte string              1
   byte string              1
integer                     0
```

**Call shape [`QCBORDecode_VGetNext`](../document.lm2#L10323):**

```lm2
document.binary\qcbor\QCBORDecode_VGetNext(input_pCtx input_pDecodedItem)
```

<details>
<summary>Details from the library documentation</summary>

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
breaks that close out indefinite-length arrays or maps.

This value
is needed to be able to understand the hierarchical structure. If
uNextNestLevel is not equal to `uNestLevel` the end of the
current map or array has been encountered. This works for both
definite and indefinite-length arrays so it is the best way to find the
end of a map or array.

Alternatively, for definite-length arrays,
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

</details>

**C implementation:** [qcbor_decode.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2766)

Source: [qcbor_decode.c:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2762) · [qcbor_decode.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-799) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316) · [qcbor_decode.h:979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-979) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_d45699224b6002f6"></a>
## `QCBORDecode_VGetNextConsume`

Get the next item, fully consuming it if it is a map or array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item. |

```c
void QCBORDecode_VGetNextConsume ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_VGetNextConsume`](../document.lm2#L10330):**

```lm2
document.binary\qcbor\QCBORDecode_VGetNextConsume(input_pCtx input_pDecodedItem)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_decode.c:3203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3203)

Source: [qcbor_decode.c:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3199) · [qcbor_decode.h:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-999) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316) · [qcbor_decode.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1022) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_a3fcb4a007d8fc69"></a>
## `QCBORDecode_VPeekNext`

Get the next data item without consuming it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] The decoder context. |
| `pDecodedItem` | `@QCBORItem` | [out] The decoded CBOR item.  This is the same as QCBORDecode_VGetNext() but does not consume the data item. This only looks ahead one item. Calling it repeatedly will just return the same item over and over.  This uses about 200 bytes of stack, far more than anything else here in qcbor_decode.h because it saves a copy of most of the decode context temporarily.  This is useful for looking ahead to determine the type of a data item to know which type-specific spiffy decode function to call or decoding protocols where the types of later data items depending on type of earlier ones.  The error must be retrieved with QCBORDecode_GetError() and checked to know the peek was successful before referencing the contents of |

```c
void QCBORDecode_VPeekNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Native result:** `void`.

**Call shape [`QCBORDecode_VPeekNext`](../document.lm2#L10343):**

```lm2
document.binary\qcbor\QCBORDecode_VPeekNext(input_pCtx input_pDecodedItem)
```

<details>
<summary>Details from the library documentation</summary>

pDecodedItem.

Public function, see header qcbor/qcbor_decode.h file

</details>

**C implementation:** [qcbor_decode.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2739)

Source: [qcbor_decode.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2735) · [qcbor_decode.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1025) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316) · [qcbor_decode.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1049) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_a616d2201b55f6ca"></a>
## `QCBOREncode_AddB64Text`

Use QCBOREncode_AddTB64Text() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64Text ( QCBOREncodeContext * pCtx , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64Text`](../document.lm2#L11158):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64Text(input_pCtx input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3750) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11151)

Source: [qcbor_encode.h:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2422) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11151) · [qcbor_encode.h:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2424) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11151)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_7ba1112261d1cc6d"></a>
## `QCBOREncode_AddB64TextToMap`

Use QCBOREncode_AddTB64TextToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64TextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64TextToMap`](../document.lm2#L11453):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64TextToMap(input_pCtx input_szLabel input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3756) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11444)

Source: [qcbor_encode.h:2426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2426) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11444) · [qcbor_encode.h:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2428) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11444)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_3b823661a0dadfe3"></a>
## `QCBOREncode_AddB64TextToMapN`

Use QCBOREncode_AddTB64TextToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64TextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64TextToMapN`](../document.lm2#L12356):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64TextToMapN(input_pCtx input_nLabel input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3764) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12347)

Source: [qcbor_encode.h:2430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2430) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12347) · [qcbor_encode.h:2432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2432) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12347)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_64240c88dd3bdd07"></a>
## `QCBOREncode_AddB64URLText`

Use QCBOREncode_AddTB64URLText() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64URLText ( QCBOREncodeContext * pCtx , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64URLText`](../document.lm2#L11165):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64URLText(input_pCtx input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3805) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11151)

Source: [qcbor_encode.h:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2434) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11151) · [qcbor_encode.h:2436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2436) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11151)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_121a34921b0888d9"></a>
## `QCBOREncode_AddB64URLTextToMap`

Use QCBOREncode_AddTB64URLTextToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64URLTextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64URLTextToMap`](../document.lm2#L11461):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64URLTextToMap(input_pCtx input_szLabel input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3811) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11444)

Source: [qcbor_encode.h:2438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2438) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11444) · [qcbor_encode.h:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2440) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11444)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_1c1b9df43a2c9bf8"></a>
## `QCBOREncode_AddB64URLTextToMapN`

Use QCBOREncode_AddTB64URLTextToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddB64URLTextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddB64URLTextToMapN`](../document.lm2#L12364):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64URLTextToMapN(input_pCtx input_nLabel input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3822) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12347)

Source: [qcbor_encode.h:2444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2444) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12347) · [qcbor_encode.h:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2446) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12347)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_8c3310b3d1c98fb6"></a>
## `QCBOREncode_AddBigFloat`

Use QCBOREncode_AddTBigFloat() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloat ( QCBOREncodeContext * pCtx , int64_t nMantissa , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloat`](../document.lm2#L12629):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloat(input_pCtx input_nMantissa input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3527) · [LMX adapter: document.lm2:12621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12621)

Source: [qcbor_encode.h:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2366) · [LMX adapter: document.lm2:12621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12621) · [qcbor_encode.h:2368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2368) · [LMX adapter: document.lm2:12621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12621)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_8db36298ed9b31f1"></a>
## `QCBOREncode_AddBigFloatBigNum`

Use QCBOREncode_AddTBigFloatBigNum() instead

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatBigNum`](../document.lm2#L11321):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3620) · [LMX adapter: document.lm2:11310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11310)

Source: [qcbor_encode.h:2386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2386) · [LMX adapter: document.lm2:11310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11310) · [qcbor_encode.h:2388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2388) · [LMX adapter: document.lm2:11310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11310)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_37ca9dadc56ab263"></a>
## `QCBOREncode_AddBigFloatBigNumToMap`

Use QCBOREncode_AddTBigFloatBigNumToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloatBigNumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatBigNumToMap`](../document.lm2#L11631):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatBigNumToMap(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3632) · [LMX adapter: document.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11618)

Source: [qcbor_encode.h:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2393) · [LMX adapter: document.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11618) · [qcbor_encode.h:2395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2395) · [LMX adapter: document.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11618)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_8cc94a0cb03f6ac6"></a>
## `QCBOREncode_AddBigFloatBigNumToMapN`

Use QCBOREncode_AddTBigFloatBigNumToMapN() instead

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatBigNumToMapN`](../document.lm2#L12510):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3647) · [LMX adapter: document.lm2:12497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12497)

Source: [qcbor_encode.h:2401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2401) · [LMX adapter: document.lm2:12497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12497) · [qcbor_encode.h:2403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2403) · [LMX adapter: document.lm2:12497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12497)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_27d3ed680c38701d"></a>
## `QCBOREncode_AddBigFloatToMap`

Use QCBOREncode_AddTBigFloatToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddBigFloatToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nMantissa , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatToMap`](../document.lm2#L11819):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatToMap(input_pCtx input_szLabel input_nMantissa input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3538) · [LMX adapter: document.lm2:11809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11809)

Source: [qcbor_encode.h:2372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2372) · [LMX adapter: document.lm2:11809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11809) · [qcbor_encode.h:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2374) · [LMX adapter: document.lm2:11809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11809)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_2ddc351002304c94"></a>
## `QCBOREncode_AddBigFloatToMapN`

Use QCBOREncode_AddTBigFloatToMapN() instead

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBigFloatToMapN`](../document.lm2#L12656):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatToMapN(input_pCtx input_nLabel input_nMantissa input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3551) · [LMX adapter: document.lm2:12647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12647)

Source: [qcbor_encode.h:2379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2379) · [LMX adapter: document.lm2:12647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12647) · [qcbor_encode.h:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2381) · [LMX adapter: document.lm2:12647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12647)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_b3c4a47ced47db59"></a>
## `QCBOREncode_AddBinaryUUID`

Use QCBOREncode_AddTBinaryUUID() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBinaryUUID ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBinaryUUID`](../document.lm2#L11194):**

```lm2
document.binary\qcbor\QCBOREncode_AddBinaryUUID(input_pCtx input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3149) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187)

Source: [qcbor_encode.h:2280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2280) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187) · [qcbor_encode.h:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2282) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_f96b159b6b25f8b2"></a>
## `QCBOREncode_AddBinaryUUIDToMap`

Use QCBOREncode_AddTBinaryUUIDToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBinaryUUIDToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBinaryUUIDToMap`](../document.lm2#L11495):**

```lm2
document.binary\qcbor\QCBOREncode_AddBinaryUUIDToMap(input_pCtx input_szLabel input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3155) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486)

Source: [qcbor_encode.h:2284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2284) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486) · [qcbor_encode.h:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2286) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_fdfa761053be03b3"></a>
## `QCBOREncode_AddBinaryUUIDToMapN`

Use QCBOREncode_AddTBinaryUUIDToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBinaryUUIDToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBinaryUUIDToMapN`](../document.lm2#L12398):**

```lm2
document.binary\qcbor\QCBOREncode_AddBinaryUUIDToMapN(input_pCtx input_nLabel input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3163) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12389)

Source: [qcbor_encode.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2288) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12389) · [qcbor_encode.h:2290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2290) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12389)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_8163573b9a7410f4"></a>
## `QCBOREncode_AddBool`

Add a standard Boolean.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the Boolean to. |
| `b` | `native_bool` | [in] true or false from @c <stdbool.h>.  Adds a Boolean value as CBOR major type 7.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddBool ( QCBOREncodeContext * pCtx , bool b )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBool`](../document.lm2#L12929):**

```lm2
document.binary\qcbor\QCBOREncode_AddBool(input_pCtx input_b)
```

**Implementation in header:** [qcbor_encode.h:4068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4068) · [LMX adapter: document.lm2:12921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12921)

Source: [qcbor_encode.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1540) · [LMX adapter: document.lm2:12921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12921) · [qcbor_encode.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1551) · [LMX adapter: document.lm2:12921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12921)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_0ed7036221e72333"></a>
## `QCBOREncode_AddBoolToMap`

Use QCBOREncode_AddBoolToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `b` | `native_bool` | Boolean value to add to the CBOR encoding. † |

```c
static void QCBOREncode_AddBoolToMap ( QCBOREncodeContext * pCtx , const char * szLabel , bool b )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBoolToMap`](../document.lm2#L11833):**

```lm2
document.binary\qcbor\QCBOREncode_AddBoolToMap(input_pCtx input_szLabel input_b)
```

**Implementation in header:** [qcbor_encode.h:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4085) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11824)

Source: [qcbor_encode.h:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2498) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11824) · [qcbor_encode.h:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2500) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11824)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddBoolToMapN`](../document.lm2#L12669):**

```lm2
document.binary\qcbor\QCBOREncode_AddBoolToMapN(input_pCtx input_nLabel input_b)
```

**Implementation in header:** [qcbor_encode.h:4091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4091) · [LMX adapter: document.lm2:12661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12661)

Source: [qcbor_encode.h:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1557) · [LMX adapter: document.lm2:12661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12661)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_0053932039d23dda"></a>
## `QCBOREncode_AddBoolToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `b` | `native_bool` | Boolean value to add to the CBOR encoding. † |

```c
static void QCBOREncode_AddBoolToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , bool b )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBoolToMapSZ`](../document.lm2#L11840):**

```lm2
document.binary\qcbor\QCBOREncode_AddBoolToMapSZ(input_pCtx input_szLabel input_b)
```

**Implementation in header:** [qcbor_encode.h:4078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4078) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11824)

Source: [qcbor_encode.h:1554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1554) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11824)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_123eb2a2fe9749e8"></a>
## `QCBOREncode_AddBytes`

Add a byte string to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the bytes to. |
| `Bytes` | `UsefulBufC` | [in] Pointer and length of the input data.  Simply adds the bytes to the encoded output as CBOR major type 2.  If called with `Bytes.len` equal to 0, an empty string will be added. When `Bytes.len` is 0, `Bytes.ptr` may be `NULL.`  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddBytes ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytes`](../document.lm2#L11203):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytes(input_pCtx input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3042) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187)

Source: [qcbor_encode.h:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-868) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187) · [qcbor_encode.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-882) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_da18987150e50bfc"></a>
## `QCBOREncode_AddBytesLenOnly`

Semi-private method to add only the type and length of a byte string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The context to initialize. |
| `Bytes` | `UsefulBufC` | [in] Pointer and length of the input data.  This will be removed in QCBOR 2.0. It was never a public function.  This is the same as QCBOREncode_AddBytes() except it only adds the CBOR encoding for the type and the length. It doesn't actually add the bytes. You can't actually produce correct CBOR with this and the rest of this API. It is only used for a special case where the valid CBOR is created manually by putting this type and length in and then adding the actual bytes. In particular, when only a hash of the encoded CBOR is needed, where the type and header are hashed separately and then the bytes is hashed. This makes it possible to implement COSE Sign1 with only one copy of the payload in the output buffer, rather than two, roughly cutting memory use in half.  This is only used for this odd case, but this is a supported tested function for QCBOR 1.0.  See also QCBOREncode_EncodeHead(). |

```c
static void QCBOREncode_AddBytesLenOnly ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesLenOnly`](../document.lm2#L11218):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesLenOnly(input_pCtx input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3092) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187)

Source: [qcbor_encode.h:2637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2637) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187) · [qcbor_encode.h:2662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2662) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11187)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_8da220cfb562480a"></a>
## `QCBOREncode_AddBytesLenOnlyToMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBytesLenOnlyToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesLenOnlyToMap`](../document.lm2#L11502):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesLenOnlyToMap(input_pCtx input_szLabel input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3099) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486)

Source: [qcbor_encode.h:2666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2666) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddBytesLenOnlyToMapN`](../document.lm2#L12405):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesLenOnlyToMapN(input_pCtx input_nLabel input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3108) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12389)

Source: [qcbor_encode.h:2671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2671) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12389)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_b183e9e1084f0b3a"></a>
## `QCBOREncode_AddBytesToMap`

Use QCBOREncode_AddBytesToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBytesToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesToMap`](../document.lm2#L11510):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesToMap(input_pCtx input_szLabel input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3058) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486)

Source: [qcbor_encode.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2276) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486) · [qcbor_encode.h:2278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2278) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddBytesToMapN`](../document.lm2#L12412):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesToMapN(input_pCtx input_nLabel input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3064) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12389)

Source: [qcbor_encode.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-888) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12389)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_f436095f1c2aca57"></a>
## `QCBOREncode_AddBytesToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddBytesToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddBytesToMapSZ`](../document.lm2#L11517):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesToMapSZ(input_pCtx input_szLabel input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3049) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486)

Source: [qcbor_encode.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-885) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11486)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_e7c7fa8af9fc6ed3"></a>
## `QCBOREncode_AddDateEpoch`

Use QCBOREncode_AddTDateEpoch() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpoch ( QCBOREncodeContext * pCtx , int64_t nDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateEpoch`](../document.lm2#L12269):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateEpoch(input_pCtx input_nDate)
```

**Implementation in header:** [qcbor_encode.h:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2984) · [LMX adapter: document.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12262)

Source: [qcbor_encode.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2264) · [LMX adapter: document.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12262) · [qcbor_encode.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2266) · [LMX adapter: document.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12262) · [qcbor_encode.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2264) · [LMX adapter: document.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12262)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_16382eae73da181b"></a>
## `QCBOREncode_AddDateEpochToMap`

Use QCBOREncode_AddTDateEpochToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpochToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateEpochToMap`](../document.lm2#L11770):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateEpochToMap(input_pCtx input_szLabel input_nDate)
```

**Implementation in header:** [qcbor_encode.h:2991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2991) · [LMX adapter: document.lm2:11761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11761)

Source: [qcbor_encode.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2268) · [LMX adapter: document.lm2:11761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11761) · [qcbor_encode.h:2270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2270) · [LMX adapter: document.lm2:11761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11761) · [qcbor_encode.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2268) · [LMX adapter: document.lm2:11761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11761)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_035901e701535699"></a>
## `QCBOREncode_AddDateEpochToMapN`

Use QCBOREncode_AddTDateEpochToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpochToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateEpochToMapN`](../document.lm2#L12594):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateEpochToMapN(input_pCtx input_nLabel input_nDate)
```

**Implementation in header:** [qcbor_encode.h:3000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3000) · [LMX adapter: document.lm2:12586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12586)

Source: [qcbor_encode.h:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2272) · [LMX adapter: document.lm2:12586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12586) · [qcbor_encode.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2274) · [LMX adapter: document.lm2:12586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12586) · [qcbor_encode.h:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2272) · [LMX adapter: document.lm2:12586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12586)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_552b731ae8681f2c"></a>
## `QCBOREncode_AddDateString`

Use QCBOREncode_AddTDateString() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szDate` | `const: @char` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddDateString ( QCBOREncodeContext * pCtx , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateString`](../document.lm2#L11333):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateString(input_pCtx input_szDate)
```

**Implementation in header:** [qcbor_encode.h:3972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3972) · [LMX adapter: document.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11326)

Source: [qcbor_encode.h:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2482) · [LMX adapter: document.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11326) · [qcbor_encode.h:2484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2484) · [LMX adapter: document.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11326)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_3fc331892ef1abe2"></a>
## `QCBOREncode_AddDateStringToMap`

Use QCBOREncode_AddTDateStringToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `szDate` | `const: @char` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddDateStringToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateStringToMap`](../document.lm2#L11644):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateStringToMap(input_pCtx input_szLabel input_szDate)
```

**Implementation in header:** [qcbor_encode.h:3978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3978) · [LMX adapter: document.lm2:11636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11636)

Source: [qcbor_encode.h:2486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2486) · [LMX adapter: document.lm2:11636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11636) · [qcbor_encode.h:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2488) · [LMX adapter: document.lm2:11636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11636)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_0344642129de2da8"></a>
## `QCBOREncode_AddDateStringToMapN`

Use QCBOREncode_AddTDateStringToMapN instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `szDate` | `const: @char` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddDateStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDateStringToMapN`](../document.lm2#L12524):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateStringToMapN(input_pCtx input_nLabel input_szDate)
```

**Implementation in header:** [qcbor_encode.h:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3986) · [LMX adapter: document.lm2:12515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12515)

Source: [qcbor_encode.h:2492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2492) · [LMX adapter: document.lm2:12515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12515) · [qcbor_encode.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2494) · [LMX adapter: document.lm2:12515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12515)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_de03b68b2e90f32d"></a>
## `QCBOREncode_AddDecimalFraction`

Use QCBOREncode_AddTDecimalFraction() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFraction ( QCBOREncodeContext * pCtx , int64_t nMantissa , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFraction`](../document.lm2#L12617):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFraction(input_pCtx input_nMantissa input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3346) · [LMX adapter: document.lm2:12609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12609)

Source: [qcbor_encode.h:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2323) · [LMX adapter: document.lm2:12609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12609) · [qcbor_encode.h:2325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2325) · [LMX adapter: document.lm2:12609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12609)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_67abd936248ab31a"></a>
## `QCBOREncode_AddDecimalFractionBigNum`

Use QCBOREncode_AddTDecimalFractionBigNum() instead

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionBigNum`](../document.lm2#L11306):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3438) · [LMX adapter: document.lm2:11295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11295)

Source: [qcbor_encode.h:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2343) · [LMX adapter: document.lm2:11295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11295) · [qcbor_encode.h:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2345) · [LMX adapter: document.lm2:11295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11295)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_3ce5209b9d31312a"></a>
## `QCBOREncode_AddDecimalFractionBigNumToMapN`

Use QCBOREncode_AddTDecimalFractionBigNumToMapN() instead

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionBigNumToMapN`](../document.lm2#L12493):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3466) · [LMX adapter: document.lm2:12480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12480)

Source: [qcbor_encode.h:2358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2358) · [LMX adapter: document.lm2:12480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12480) · [qcbor_encode.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2360) · [LMX adapter: document.lm2:12480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12480)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_44f8bfbd2287a318"></a>
## `QCBOREncode_AddDecimalFractionBigNumToMapSZ`

Use QCBOREncode_AddTDecimalFractionBigNumToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFractionBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../document.lm2#L11614):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3451) · [LMX adapter: document.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11601)

Source: [qcbor_encode.h:2350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2350) · [LMX adapter: document.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11601) · [qcbor_encode.h:2352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2352) · [LMX adapter: document.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11601)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_7a7cb70cfd82e704"></a>
## `QCBOREncode_AddDecimalFractionToMap`

Use QCBOREncode_AddTDecimalFractionToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddDecimalFractionToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nMantissa , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionToMap`](../document.lm2#L11805):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionToMap(input_pCtx input_szLabel input_nMantissa input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3357) · [LMX adapter: document.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11795)

Source: [qcbor_encode.h:2329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2329) · [LMX adapter: document.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11795) · [qcbor_encode.h:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2331) · [LMX adapter: document.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11795)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_b0ed83355d8a7fbf"></a>
## `QCBOREncode_AddDecimalFractionToMapN`

Use QCBOREncode_AddTDecimalFractionToMapN() instead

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDecimalFractionToMapN`](../document.lm2#L12643):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionToMapN(input_pCtx input_nLabel input_nMantissa input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3370) · [LMX adapter: document.lm2:12634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12634)

Source: [qcbor_encode.h:2336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2336) · [LMX adapter: document.lm2:12634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12634) · [qcbor_encode.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2338) · [LMX adapter: document.lm2:12634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12634)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_22e9f0f1c56f8760"></a>
## `QCBOREncode_AddDouble`

Add a double-precision floating-point number to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the double to. |
| `dNum` | `double` | [in] The double-precision number to add.  This encodes and outputs a double-precision floating-point number. CBOR major type 7 is used.  This implements preferred serialization, selectively encoding the double-precision floating-point number as either double-precision, single-precision or half-precision. Infinity, NaN and zero are always encoded as half-precision. If no precision will be lost in the conversion to half-precision, then it will be converted and encoded. If not and no precision will be lost in conversion to single-precision, then it will be converted and encoded. If not, then no conversion is performed, and it encoded as a double-precision.  Half-precision floating-point numbers take up two bytes, half that of single-precision, one quarter of double-precision. Preferred serialization can therefore reduce message size down to one quarter of the original if most of the values are zero, infinity or NaN.  When decoded, QCBOR returns these values as double-precision even if they were encoded as single or half-precision.  It is possible to disable preferred serialization when compiling QCBOR. In that case, this operates the same as QCBOREncode_AddDoubleNoPreferred().  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddDoubleNoPreferred(), QCBOREncode_AddFloat() and QCBOREncode_AddFloatNoPreferred() and `Floating`-Point. |

```c
static void QCBOREncode_AddDouble ( QCBOREncodeContext * pCtx , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDouble`](../document.lm2#L12224):**

```lm2
document.binary\qcbor\QCBOREncode_AddDouble(input_pCtx input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2831) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12204)

Source: [qcbor_encode.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-630) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12204) · [qcbor_encode.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-667) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12204)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_44f541a9cdb257ab"></a>
## `QCBOREncode_AddDoubleNoPreferred`

Add a double-precision floating-point number without preferred encoding.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the double to. |
| `dNum` | `double` | [in] The double-precision number to add.  This always outputs the number as a 64-bit double-precision. Preferred serialization is not used.  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddDouble(), QCBOREncode_AddFloat(), and QCBOREncode_AddFloatNoPreferred() and `Floating`-Point. |

```c
static void QCBOREncode_AddDoubleNoPreferred ( QCBOREncodeContext * pCtx , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleNoPreferred`](../document.lm2#L12233):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleNoPreferred(input_pCtx input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2814) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12204)

Source: [qcbor_encode.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-699) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12204) · [qcbor_encode.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-714) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12204)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_a50fb9c72b6b14b7"></a>
## `QCBOREncode_AddDoubleNoPreferredToMap`

Use QCBOREncode_AddDoubleNoPreferredToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleNoPreferredToMap ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleNoPreferredToMap`](../document.lm2#L11698):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMap(input_pCtx input_szLabel input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2909) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689)

Source: [qcbor_encode.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2255) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689) · [qcbor_encode.h:2257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2257) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689) · [qcbor_encode.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2255) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddDoubleNoPreferredToMapN`](../document.lm2#L12549):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapN(input_pCtx input_nLabel input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2915) · [LMX adapter: document.lm2:12541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12541)

Source: [qcbor_encode.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-720) · [LMX adapter: document.lm2:12541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12541)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_01747b87feefaf81"></a>
## `QCBOREncode_AddDoubleNoPreferredToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleNoPreferredToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleNoPreferredToMapSZ`](../document.lm2#L11705):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapSZ(input_pCtx input_szLabel input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2900) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689)

Source: [qcbor_encode.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-717) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_ad97eb14f1dd8dfc"></a>
## `QCBOREncode_AddDoubleToMap`

Use QCBOREncode_AddDoubleToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleToMap ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleToMap`](../document.lm2#L11713):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleToMap(input_pCtx input_szLabel input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2850) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689)

Source: [qcbor_encode.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2247) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689) · [qcbor_encode.h:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2249) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689) · [qcbor_encode.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2247) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddDoubleToMapN`](../document.lm2#L12556):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleToMapN(input_pCtx input_nLabel input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2856) · [LMX adapter: document.lm2:12541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12541)

Source: [qcbor_encode.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-673) · [LMX adapter: document.lm2:12541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12541)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_de62b74a3fea9251"></a>
## `QCBOREncode_AddDoubleToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `dNum` | `double` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddDoubleToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddDoubleToMapSZ`](../document.lm2#L11720):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleToMapSZ(input_pCtx input_szLabel input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2841) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689)

Source: [qcbor_encode.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-670) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11689)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_975fb575b95f18af"></a>
## `QCBOREncode_AddEncoded`

Add some already-encoded CBOR bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the already-encode CBOR to. |
| `Encoded` | `UsefulBufC` | [in] The already-encoded CBOR to add to the context.  The encoded CBOR being added must be fully conforming CBOR. It must be complete with no arrays or maps that are incomplete. it is OK for the raw CBOR added here to have indefinite lengths.  The raw CBOR added here is not checked in anyway. If it is not conforming or has open arrays or such, the final encoded CBOR will probably be wrong or not what was intended.  If the encoded CBOR being added here contains multiple items, they must be enclosed in a map or array. At the top level the raw CBOR must be a single data item. |

```c
void QCBOREncode_AddEncoded ( QCBOREncodeContext * pCtx , UsefulBufC Encoded )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddEncoded`](../document.lm2#L11234):**

```lm2
document.binary\qcbor\QCBOREncode_AddEncoded(input_pCtx input_Encoded)
```

**C implementation:** [qcbor_encode.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-635)

Source: [qcbor_encode.h:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1948) · [LMX adapter: document.lm2:11222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11222) · [qcbor_encode.h:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1967) · [LMX adapter: document.lm2:11222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11222)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_2a8f5b6a50d16cbb"></a>
## `QCBOREncode_AddEncodedToMap`

Use QCBOREncode_AddEncodedToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Encoded` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddEncodedToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Encoded )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddEncodedToMap`](../document.lm2#L11530):**

```lm2
document.binary\qcbor\QCBOREncode_AddEncodedToMap(input_pCtx input_szLabel input_Encoded)
```

**Implementation in header:** [qcbor_encode.h:4334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4334) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11521)

Source: [qcbor_encode.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2538) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11521) · [qcbor_encode.h:2540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2540) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11521)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddEncodedToMapN`](../document.lm2#L12424):**

```lm2
document.binary\qcbor\QCBOREncode_AddEncodedToMapN(input_pCtx input_nLabel input_Encoded)
```

**Implementation in header:** [qcbor_encode.h:4340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4340) · [LMX adapter: document.lm2:12416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12416)

Source: [qcbor_encode.h:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1973) · [LMX adapter: document.lm2:12416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12416)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_164ad9d8effa5cb0"></a>
## `QCBOREncode_AddEncodedToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Encoded` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddEncodedToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Encoded )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddEncodedToMapSZ`](../document.lm2#L11537):**

```lm2
document.binary\qcbor\QCBOREncode_AddEncodedToMapSZ(input_pCtx input_szLabel input_Encoded)
```

**Implementation in header:** [qcbor_encode.h:4325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4325) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11521)

Source: [qcbor_encode.h:1970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1970) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11521)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_599b14a0d22fed9c"></a>
## `QCBOREncode_AddFloat`

Add a single-precision floating-point number to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the single to. |
| `fNum` | `float` | [in] The single-precision number to add.  This is identical to QCBOREncode_AddDouble() except the input is single-precision. The preferred serialization output will be either single-precision or half-precision.  See also QCBOREncode_AddDouble(), QCBOREncode_AddDoubleNoPreferred(), and QCBOREncode_AddFloatNoPreferred() and `Floating`-Point. |

```c
static void QCBOREncode_AddFloat ( QCBOREncodeContext * pCtx , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloat`](../document.lm2#L12248):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloat(input_pCtx input_fNum)
```

**Implementation in header:** [qcbor_encode.h:2866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2866) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12238)

Source: [qcbor_encode.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-676) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12238) · [qcbor_encode.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-690) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12238)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_f8379f8076741be0"></a>
## `QCBOREncode_AddFloatNoPreferred`

Add a single-precision floating-point number without preferred encoding.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the double to. |
| `fNum` | `float` | [in] The single-precision number to add.  This always outputs the number as a 32-bit single-precision. Preferred serialization is not used.  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddDouble(), QCBOREncode_AddFloat(), and QCBOREncode_AddDoubleNoPreferred() and `Floating`-Point. |

```c
static void QCBOREncode_AddFloatNoPreferred ( QCBOREncodeContext * pCtx , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatNoPreferred`](../document.lm2#L12257):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatNoPreferred(input_pCtx input_fNum)
```

**Implementation in header:** [qcbor_encode.h:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2822) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12238)

Source: [qcbor_encode.h:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-723) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12238) · [qcbor_encode.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-738) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12238)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_93aa7cc12143f2de"></a>
## `QCBOREncode_AddFloatNoPreferredToMap`

Use QCBOREncode_AddFloatNoPreferredToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatNoPreferredToMap ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatNoPreferredToMap`](../document.lm2#L11734):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMap(input_pCtx input_szLabel input_fNum)
```

**Implementation in header:** [qcbor_encode.h:2933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2933) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725)

Source: [qcbor_encode.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2259) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725) · [qcbor_encode.h:2261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2261) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725) · [qcbor_encode.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2259) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddFloatNoPreferredToMapN`](../document.lm2#L12581):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapN(input_pCtx input_nLabel input_fNum)
```

**Implementation in header:** [qcbor_encode.h:2939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2939) · [LMX adapter: document.lm2:12573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12573)

Source: [qcbor_encode.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-744) · [LMX adapter: document.lm2:12573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12573)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_a95d01768ccc2e78"></a>
## `QCBOREncode_AddFloatNoPreferredToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatNoPreferredToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatNoPreferredToMapSZ`](../document.lm2#L11741):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapSZ(input_pCtx input_szLabel input_fNum)
```

**Implementation in header:** [qcbor_encode.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2924) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725)

Source: [qcbor_encode.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-741) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_19607bfd5af0e6f4"></a>
## `QCBOREncode_AddFloatToMap`

Use QCBOREncode_AddFloatToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatToMap ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatToMap`](../document.lm2#L11749):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatToMap(input_pCtx input_szLabel input_fNum)
```

**Implementation in header:** [qcbor_encode.h:2885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2885) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725)

Source: [qcbor_encode.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2251) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725) · [qcbor_encode.h:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2253) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725) · [qcbor_encode.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2251) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddFloatToMapN`](../document.lm2#L12569):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatToMapN(input_pCtx input_nLabel input_dNum)
```

**Implementation in header:** [qcbor_encode.h:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2891) · [LMX adapter: document.lm2:12561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12561)

Source: [qcbor_encode.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-696) · [LMX adapter: document.lm2:12561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12561)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_344730ac5fbda747"></a>
## `QCBOREncode_AddFloatToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `fNum` | `float` | Floating-point numeric value to encode as the CBOR item or map-entry value. † |

```c
static void QCBOREncode_AddFloatToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddFloatToMapSZ`](../document.lm2#L11756):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatToMapSZ(input_pCtx input_szLabel input_fNum)
```

**Implementation in header:** [qcbor_encode.h:2876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2876) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725)

Source: [qcbor_encode.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-693) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11725)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_7d4a38de93f55aba"></a>
## `QCBOREncode_AddInt64`

Add a signed 64-bit integer to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the integer to. |
| `nNum` | `int64_t` | [in] The integer to add.  The integer will be encoded and added to the CBOR output.  This function figures out the size and the sign and encodes in the correct minimal CBOR. Specifically, it will select CBOR major type 0 or 1 based on sign and will encode to 1, 2, 4 or 8 bytes depending on the value of the integer. Values less than 24 effectively encode to one byte because they are encoded in with the CBOR major type.  This is a neat and efficient characteristic of CBOR that can be taken advantage of when designing CBOR-based protocols. If integers like tags can be kept between -23 and 23 they will be encoded in one byte including the major type.  If you pass a smaller integer, like `int16_t` or a small value, like 100, the encoding will still be CBOR's most compact that can represent the value.  For example, CBOR always encodes the value 0 as one byte, 0x00. The representation as 0x00 includes identification of the type as an integer too as the major type for an integer is 0. See [RFC 8949 Appendix A] (https://www.rfc-editor.org/rfc/rfc8949.html#section-appendix.a) for more examples of CBOR encoding. This compact encoding is preferred serialization CBOR as per [RFC 8949 section 4.1] (https://www.rfc-editor.org/rfc/rfc8949.html#section-4.1)  There are no functions to add `int16_t` or `int32_t` because they are not necessary because this always encodes to the smallest number of bytes based on the value.  If the encoding context is in an error state, this will do nothing. If an error occurs when adding this integer, the internal error flag will be set, and the error will be returned when QCBOREncode_Finish() is called.  See also QCBOREncode_AddUInt64(). |

```c
void QCBOREncode_AddInt64 ( QCBOREncodeContext * pCtx , int64_t nNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddInt64`](../document.lm2#L12342):**

```lm2
document.binary\qcbor\QCBOREncode_AddInt64(input_pCtx input_nNum)
```

**C implementation:** [qcbor_encode.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-585)

Source: [qcbor_encode.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-489) · [LMX adapter: document.lm2:12319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12319) · [qcbor_encode.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-530) · [LMX adapter: document.lm2:12319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12319)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_780cfb63070e7bf0"></a>
## `QCBOREncode_AddInt64ToMap`

Use QCBOREncode_AddInt64ToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `nNum` | `int64_t` | Signed integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddInt64ToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddInt64ToMap`](../document.lm2#L11783):**

```lm2
document.binary\qcbor\QCBOREncode_AddInt64ToMap(input_pCtx input_szLabel input_nNum)
```

**Implementation in header:** [qcbor_encode.h:2693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2693) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11774)

Source: [qcbor_encode.h:2230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2230) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11774) · [qcbor_encode.h:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2232) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11774) · [qcbor_encode.h:2230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2230) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11774)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddInt64ToMapN`](../document.lm2#L12605):**

```lm2
document.binary\qcbor\QCBOREncode_AddInt64ToMapN(input_pCtx input_nLabel input_nNum)
```

**Implementation in header:** [qcbor_encode.h:2699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2699) · [LMX adapter: document.lm2:12598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12598)

Source: [qcbor_encode.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-536) · [LMX adapter: document.lm2:12598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12598)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_1557746cbd4a3ba4"></a>
## `QCBOREncode_AddInt64ToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `nNum` | `int64_t` | Signed integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddInt64ToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddInt64ToMapSZ`](../document.lm2#L11790):**

```lm2
document.binary\qcbor\QCBOREncode_AddInt64ToMapSZ(input_pCtx input_szLabel input_nNum)
```

**Implementation in header:** [qcbor_encode.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2684) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11774)

Source: [qcbor_encode.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-533) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11774)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_2825120695121111"></a>
## `QCBOREncode_AddMIMEData`

Use QCBOREncode_AddTMIMEData() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddMIMEData ( QCBOREncodeContext * pCtx , UsefulBufC MIMEData )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddMIMEData`](../document.lm2#L11245):**

```lm2
document.binary\qcbor\QCBOREncode_AddMIMEData(input_pCtx input_MIMEData)
```

**Implementation in header:** [qcbor_encode.h:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3918) · [LMX adapter: document.lm2:11238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11238)

Source: [qcbor_encode.h:2466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2466) · [LMX adapter: document.lm2:11238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11238) · [qcbor_encode.h:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2468) · [LMX adapter: document.lm2:11238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11238)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_6f8cc28fcd3defb0"></a>
## `QCBOREncode_AddMIMEDataToMap`

Use QCBOREncode_AddTMIMEDataToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddMIMEDataToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC MIMEData )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddMIMEDataToMap`](../document.lm2#L11550):**

```lm2
document.binary\qcbor\QCBOREncode_AddMIMEDataToMap(input_pCtx input_szLabel input_MIMEData)
```

**Implementation in header:** [qcbor_encode.h:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3924) · [LMX adapter: document.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11541)

Source: [qcbor_encode.h:2470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2470) · [LMX adapter: document.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11541) · [qcbor_encode.h:2472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2472) · [LMX adapter: document.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11541)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_fb5a5f99edd33a09"></a>
## `QCBOREncode_AddMIMEDataToMapN`

Use QCBOREncode_AddTMIMEDataToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddMIMEDataToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC MIMEData )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddMIMEDataToMapN`](../document.lm2#L12437):**

```lm2
document.binary\qcbor\QCBOREncode_AddMIMEDataToMapN(input_pCtx input_nLabel input_MIMEData)
```

**Implementation in header:** [qcbor_encode.h:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3932) · [LMX adapter: document.lm2:12428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12428)

Source: [qcbor_encode.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2476) · [LMX adapter: document.lm2:12428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12428) · [qcbor_encode.h:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2478) · [LMX adapter: document.lm2:12428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12428)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_50773885ba193c4d"></a>
## `QCBOREncode_AddNULL`

Add a NULL to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the NULL to.  Adds the NULL value as CBOR major type 7.  This NULL doesn't have any special meaning in CBOR such as a terminating value for a string or an empty value.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddNULL ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNULL`](../document.lm2#L14087):**

```lm2
document.binary\qcbor\QCBOREncode_AddNULL(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4099) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1560) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1573) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_7b0023d2366f2dfa"></a>
## `QCBOREncode_AddNULLToMap`

Use QCBOREncode_AddNULLToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddNULLToMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNULLToMap`](../document.lm2#L11344):**

```lm2
document.binary\qcbor\QCBOREncode_AddNULLToMap(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4112) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2502) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337) · [qcbor_encode.h:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2504) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddNULLToMapN`](../document.lm2#L12279):**

```lm2
document.binary\qcbor\QCBOREncode_AddNULLToMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_encode.h:4118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4118) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

Source: [qcbor_encode.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1579) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_2899ce3d63222ee0"></a>
## `QCBOREncode_AddNULLToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddNULLToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNULLToMapSZ`](../document.lm2#L11350):**

```lm2
document.binary\qcbor\QCBOREncode_AddNULLToMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4105) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1576) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_3ae51b14838e83af"></a>
## `QCBOREncode_AddNegativeBignum`

Use QCBOREncode_AddTNegativeBignum() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddNegativeBignum ( QCBOREncodeContext * pCtx , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNegativeBignum`](../document.lm2#L11176):**

```lm2
document.binary\qcbor\QCBOREncode_AddNegativeBignum(input_pCtx input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3266) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11169)

Source: [qcbor_encode.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2308) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11169) · [qcbor_encode.h:2310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2310) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11169)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_4b2b1b01655d335a"></a>
## `QCBOREncode_AddNegativeBignumToMap`

Use QCBOREncode_AddTNegativeBignumToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddNegativeBignumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNegativeBignumToMap`](../document.lm2#L11474):**

```lm2
document.binary\qcbor\QCBOREncode_AddNegativeBignumToMap(input_pCtx input_szLabel input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3272) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11465)

Source: [qcbor_encode.h:2312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2312) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11465) · [qcbor_encode.h:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2314) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11465)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_e11bb083eaaca0cf"></a>
## `QCBOREncode_AddNegativeBignumToMapN`

Use QCBOREncode_AddTNegativeBignumToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddNegativeBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddNegativeBignumToMapN`](../document.lm2#L12377):**

```lm2
document.binary\qcbor\QCBOREncode_AddNegativeBignumToMapN(input_pCtx input_nLabel input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3283) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12368)

Source: [qcbor_encode.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2316) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12368) · [qcbor_encode.h:2318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2318) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12368)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_e9d11a8d13690ba7"></a>
## `QCBOREncode_AddPositiveBignum`

Use QCBOREncode_AddTPositiveBignum() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddPositiveBignum ( QCBOREncodeContext * pCtx , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddPositiveBignum`](../document.lm2#L11183):**

```lm2
document.binary\qcbor\QCBOREncode_AddPositiveBignum(input_pCtx input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3206) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11169)

Source: [qcbor_encode.h:2292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2292) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11169) · [qcbor_encode.h:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2294) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11169)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_56f5c3d79d6014ae"></a>
## `QCBOREncode_AddPositiveBignumToMap`

QCBOREncode_AddTPositiveBignumToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddPositiveBignumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddPositiveBignumToMap`](../document.lm2#L11482):**

```lm2
document.binary\qcbor\QCBOREncode_AddPositiveBignumToMap(input_pCtx input_szLabel input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3212) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11465)

Source: [qcbor_encode.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2296) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11465) · [qcbor_encode.h:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2298) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11465)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_ec2badffec5df847"></a>
## `QCBOREncode_AddPositiveBignumToMapN`

Use QCBOREncode_AddTPositiveBignumToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddPositiveBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddPositiveBignumToMapN`](../document.lm2#L12385):**

```lm2
document.binary\qcbor\QCBOREncode_AddPositiveBignumToMapN(input_pCtx input_nLabel input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3223) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12368)

Source: [qcbor_encode.h:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2302) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12368) · [qcbor_encode.h:2304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2304) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12368)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_2f82fea169b5d45a"></a>
## `QCBOREncode_AddRegex`

Use QCBOREncode_AddTRegex() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddRegex ( QCBOREncodeContext * pCtx , UsefulBufC Regex )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddRegex`](../document.lm2#L11256):**

```lm2
document.binary\qcbor\QCBOREncode_AddRegex(input_pCtx input_Regex)
```

**Implementation in header:** [qcbor_encode.h:3863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3863) · [LMX adapter: document.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11249)

Source: [qcbor_encode.h:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2450) · [LMX adapter: document.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11249) · [qcbor_encode.h:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2452) · [LMX adapter: document.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11249)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_327e3989f317dfc0"></a>
## `QCBOREncode_AddRegexToMap`

Use QCBOREncode_AddTRegexToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddRegexToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Regex )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddRegexToMap`](../document.lm2#L11563):**

```lm2
document.binary\qcbor\QCBOREncode_AddRegexToMap(input_pCtx input_szLabel input_Regex)
```

**Implementation in header:** [qcbor_encode.h:3869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3869) · [LMX adapter: document.lm2:11554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11554)

Source: [qcbor_encode.h:2454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2454) · [LMX adapter: document.lm2:11554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11554) · [qcbor_encode.h:2456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2456) · [LMX adapter: document.lm2:11554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11554)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_a71ba1905f96956f"></a>
## `QCBOREncode_AddRegexToMapN`

Use QCBOREncode_AddTRegexToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddRegexToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Regex )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddRegexToMapN`](../document.lm2#L12450):**

```lm2
document.binary\qcbor\QCBOREncode_AddRegexToMapN(input_pCtx input_nLabel input_Regex)
```

**Implementation in header:** [qcbor_encode.h:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3877) · [LMX adapter: document.lm2:12441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12441)

Source: [qcbor_encode.h:2460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2460) · [LMX adapter: document.lm2:12441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12441) · [qcbor_encode.h:2462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2462) · [LMX adapter: document.lm2:12441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12441)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_ae049ff88c80597f"></a>
## `QCBOREncode_AddSZString`

Add a UTF-8 text string to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the text to. |
| `szString` | `const: @char` | [in] Null-terminated text to add.  This works the same as QCBOREncode_AddText(). |

```c
static void QCBOREncode_AddSZString ( QCBOREncodeContext * pCtx , const char * szString )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSZString`](../document.lm2#L11439):**

```lm2
document.binary\qcbor\QCBOREncode_AddSZString(input_pCtx input_szString)
```

**Implementation in header:** [qcbor_encode.h:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2772) · [LMX adapter: document.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11432)

Source: [qcbor_encode.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-611) · [LMX adapter: document.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11432) · [qcbor_encode.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-620) · [LMX adapter: document.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11432)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_054857e7d082c95e"></a>
## `QCBOREncode_AddSZStringToMap`

Use QCBOREncode_AddSZStringToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `szString` | `const: @char` | NUL-terminated UTF-8 text to encode as the CBOR string value. † |

```c
static void QCBOREncode_AddSZStringToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szString )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSZStringToMap`](../document.lm2#L11656):**

```lm2
document.binary\qcbor\QCBOREncode_AddSZStringToMap(input_pCtx input_szLabel input_szString)
```

**Implementation in header:** [qcbor_encode.h:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2787) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11648)

Source: [qcbor_encode.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2242) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11648) · [qcbor_encode.h:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2244) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11648) · [qcbor_encode.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2242) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11648)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_2e8210011507e0c3"></a>
## `QCBOREncode_AddSZStringToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `szString` | `const: @char` | NUL-terminated UTF-8 text to encode as the CBOR string value. † |

```c
static void QCBOREncode_AddSZStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , const char * szString )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSZStringToMapN`](../document.lm2#L12536):**

```lm2
document.binary\qcbor\QCBOREncode_AddSZStringToMapN(input_pCtx input_nLabel input_szString)
```

**Implementation in header:** [qcbor_encode.h:2793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2793) · [LMX adapter: document.lm2:12528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12528)

Source: [qcbor_encode.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-626) · [LMX adapter: document.lm2:12528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12528)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_65fc61bb01abb08c"></a>
## `QCBOREncode_AddSZStringToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `szString` | `const: @char` | NUL-terminated UTF-8 text to encode as the CBOR string value. † |

```c
static void QCBOREncode_AddSZStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szString )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSZStringToMapSZ`](../document.lm2#L11663):**

```lm2
document.binary\qcbor\QCBOREncode_AddSZStringToMapSZ(input_pCtx input_szLabel input_szString)
```

**Implementation in header:** [qcbor_encode.h:2778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2778) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11648)

Source: [qcbor_encode.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-623) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11648)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_11786bd6aa0f684a"></a>
## `QCBOREncode_AddSimple`

Add a simple value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encode context. |
| `uNum` | `const: uint8_t` | [in] The simple value.  QCBOREncode_AddBool(), QCBOREncode_AddUndef() and QCBOREncode_AddNull() are preferred to this for the simple values defined in RFC 8949, but this can be used for them too.  The main purpose of this is to add simple values beyond those in defined RFC 8949. Note that simple values must be registered with IANA. Those in the range of 0 to 19 must be standardized.  Those in the range of 32 to 255 do not require a standard, but must be publically specified. There is no range of values for proprietary use. See https://www.iana.org/assignments/cbor-simple-values/cbor-simple-values.xhtml |

```c
static void QCBOREncode_AddSimple ( QCBOREncodeContext * pCtx , const uint8_t uNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSimple`](../document.lm2#L12165):**

```lm2
document.binary\qcbor\QCBOREncode_AddSimple(input_pCtx input_uNum)
```

**Implementation in header:** [qcbor_encode.h:4027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4027) · [LMX adapter: document.lm2:12153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12153)

Source: [qcbor_encode.h:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1606) · [LMX adapter: document.lm2:12153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12153) · [qcbor_encode.h:1625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1625) · [LMX adapter: document.lm2:12153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12153)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_32bcf6e5b214ea13"></a>
## `QCBOREncode_AddSimpleToMap`

Use QCBOREncode_AddSimpleToMapSZ instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uSimple` | `const: uint8_t` | CBOR simple-value code to encode. † |

```c
static void QCBOREncode_AddSimpleToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const uint8_t uSimple )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSimpleToMap`](../document.lm2#L11677):**

```lm2
document.binary\qcbor\QCBOREncode_AddSimpleToMap(input_pCtx input_szLabel input_uSimple)
```

**Implementation in header:** [qcbor_encode.h:4050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4050) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11668)

Source: [qcbor_encode.h:2510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2510) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11668) · [qcbor_encode.h:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2512) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11668) · [qcbor_encode.h:2510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2510) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11668)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_bc99b056ae0b42f2"></a>
## `QCBOREncode_AddSimpleToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `const: int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uSimple` | `const: uint8_t` | CBOR simple-value code to encode. † |

```c
static void QCBOREncode_AddSimpleToMapN ( QCBOREncodeContext * pCtx , const int64_t nLabel , const uint8_t uSimple )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSimpleToMapN`](../document.lm2#L12134):**

```lm2
document.binary\qcbor\QCBOREncode_AddSimpleToMapN(input_pCtx input_nLabel input_uSimple)
```

**Implementation in header:** [qcbor_encode.h:4058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4058) · [LMX adapter: document.lm2:12126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12126)

Source: [qcbor_encode.h:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1633) · [LMX adapter: document.lm2:12126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12126)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_251619d97d4d44b1"></a>
## `QCBOREncode_AddSimpleToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uSimple` | `const: uint8_t` | CBOR simple-value code to encode. † |

```c
static void QCBOREncode_AddSimpleToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , const uint8_t uSimple )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddSimpleToMapSZ`](../document.lm2#L11684):**

```lm2
document.binary\qcbor\QCBOREncode_AddSimpleToMapSZ(input_pCtx input_szLabel input_uSimple)
```

**Implementation in header:** [qcbor_encode.h:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4041) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11668)

Source: [qcbor_encode.h:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1628) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11668)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_9c53e670c0032226"></a>
## `QCBOREncode_AddTB64Text`

Add Base64-encoded text to encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the base-64 text to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `B64Text` | `UsefulBufC` | [in] Pointer and length of the base-64 encoded text.  The text content is Base64 encoded data per [RFC 4648] (https://www.rfc-editor.org/rfc/rfc4648.html).  It is output as CBOR major type 3, a text string, with tag @ref CBOR_TAG_B64 indicating the text string is Base64 encoded. |

```c
static void QCBOREncode_AddTB64Text ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64Text`](../document.lm2#L13159):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64Text(input_pCtx input_uTagRequirement input_B64Text)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3719) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13148)

Source: [qcbor_encode.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1313) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13148) · [qcbor_encode.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1328) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13148)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTB64TextToMapN`](../document.lm2#L12710):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64TextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3740) · [LMX adapter: document.lm2:12700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12700)

Source: [qcbor_encode.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1339) · [LMX adapter: document.lm2:12700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12700)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_04a385c5d41c0474"></a>
## `QCBOREncode_AddTB64TextToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddTB64TextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64TextToMapSZ`](../document.lm2#L11889):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64TextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3730) · [LMX adapter: document.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11879)

Source: [qcbor_encode.h:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1333) · [LMX adapter: document.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11879)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_b4d69e1d64986e22"></a>
## `QCBOREncode_AddTB64URLText`

Add base64url encoded data to encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the base64url to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `B64Text` | `UsefulBufC` | [in] Pointer and length of the base64url encoded text.  The text content is base64URL encoded text as per [RFC 4648] (https://www.rfc-editor.org/rfc/rfc4648.html).  It is output as CBOR major type 3, a text string, with tag |

```c
static void QCBOREncode_AddTB64URLText ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64URLText`](../document.lm2#L13169):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64URLText(input_pCtx input_uTagRequirement input_B64Text)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.
CBOR_TAG_B64URL indicating the text string is a Base64url
encoded.

</details>

**Implementation in header:** [qcbor_encode.h:3774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3774) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13148)

Source: [qcbor_encode.h:1345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1345) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13148) · [qcbor_encode.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1361) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13148)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTB64URLTextToMapN`](../document.lm2#L12718):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64URLTextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3795) · [LMX adapter: document.lm2:12700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12700)

Source: [qcbor_encode.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1372) · [LMX adapter: document.lm2:12700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12700)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_4a268222c72eb58e"></a>
## `QCBOREncode_AddTB64URLTextToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `B64Text` | `UsefulBufC` | Base64 text carried by the tagged CBOR string. † |

```c
static void QCBOREncode_AddTB64URLTextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTB64URLTextToMapSZ`](../document.lm2#L11897):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64URLTextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
```

**Implementation in header:** [qcbor_encode.h:3785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3785) · [LMX adapter: document.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11879)

Source: [qcbor_encode.h:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1366) · [LMX adapter: document.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11879)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_b7ba66835d6933f7"></a>
## `QCBOREncode_AddTBigFloat`

Add a big floating-point number to the encoded output.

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloat`](../document.lm2#L13408):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloat(input_pCtx input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_encode.h:3485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3485) · [LMX adapter: document.lm2:13392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13392)

Source: [qcbor_encode.h:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1171) · [LMX adapter: document.lm2:13392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13392) · [qcbor_encode.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1209) · [LMX adapter: document.lm2:13392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13392)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_6ed93b9ce87ba9bb"></a>
## `QCBOREncode_AddTBigFloatBigNum`

Add a big floating-point number with a big number mantissa to the encoded output.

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloatBigNum`](../document.lm2#L13293):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3566) · [LMX adapter: document.lm2:13277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13277)

Source: [qcbor_encode.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1229) · [LMX adapter: document.lm2:13277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13277) · [qcbor_encode.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1251) · [LMX adapter: document.lm2:13277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13277)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTBigFloatBigNumToMapN`](../document.lm2#L12833):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3603) · [LMX adapter: document.lm2:12819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12819)

Source: [qcbor_encode.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1266) · [LMX adapter: document.lm2:12819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12819)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_eb006b3997d8ea59"></a>
## `QCBOREncode_AddTBigFloatBigNumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddTBigFloatBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloatBigNumToMapSZ`](../document.lm2#L12012):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3587) · [LMX adapter: document.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11998)

Source: [qcbor_encode.h:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1258) · [LMX adapter: document.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11998)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTBigFloatToMapN`](../document.lm2#L12916):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3516) · [LMX adapter: document.lm2:12905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12905)

Source: [qcbor_encode.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1222) · [LMX adapter: document.lm2:12905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12905)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_631048c2ebae9c9b"></a>
## `QCBOREncode_AddTBigFloatToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase2Exponent` | `int64_t` | Base-2 exponent of the CBOR big-float value. † |

```c
static void QCBOREncode_AddTBigFloatToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase2Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBigFloatToMapSZ`](../document.lm2#L12095):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

**Implementation in header:** [qcbor_encode.h:3505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3505) · [LMX adapter: document.lm2:12084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12084)

Source: [qcbor_encode.h:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1215) · [LMX adapter: document.lm2:12084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12084)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_3553f495834444ec"></a>
## `QCBOREncode_AddTBinaryUUID`

Add a binary UUID to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the UUID to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `Bytes` | `UsefulBufC` | [in] Pointer and length of the binary UUID.  A binary UUID as defined in [RFC 4122] (https://www.rfc-editor.org/rfc/rfc4122.html) is added to the output.  It is output as CBOR major type 2, a binary string, with tag @ref CBOR_TAG_BIN_UUID indicating the binary string is a UUID. |

```c
static void QCBOREncode_AddTBinaryUUID ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBinaryUUID`](../document.lm2#L13205):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBinaryUUID(input_pCtx input_uTagRequirement input_Bytes)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3118) · [LMX adapter: document.lm2:13194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13194)

Source: [qcbor_encode.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-954) · [LMX adapter: document.lm2:13194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13194) · [qcbor_encode.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-970) · [LMX adapter: document.lm2:13194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13194)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTBinaryUUIDToMapN`](../document.lm2#L12754):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapN(input_pCtx input_nLabel input_uTagRequirement input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3139) · [LMX adapter: document.lm2:12744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12744)

Source: [qcbor_encode.h:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-981) · [LMX adapter: document.lm2:12744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12744)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_0fd299e8e665ce3e"></a>
## `QCBOREncode_AddTBinaryUUIDToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTBinaryUUIDToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTBinaryUUIDToMapSZ`](../document.lm2#L11933):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Bytes)
```

**Implementation in header:** [qcbor_encode.h:3129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3129) · [LMX adapter: document.lm2:11923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11923)

Source: [qcbor_encode.h:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-975) · [LMX adapter: document.lm2:11923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11923)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_65e617a5631f727e"></a>
## `QCBOREncode_AddTDateEpoch`

Add an epoch-based date.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the date to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `nDate` | `int64_t` | [in] Number of seconds since 1970-01-01T00:00Z in UTC time.  As per RFC 8949 this is similar to UNIX/Linux/POSIX dates. This is the most compact way to specify a date and time in CBOR. Note that this is always UTC and does not include the time zone.  Use QCBOREncode_AddDateString() if you want to include the time zone.  The preferred integer serialization rules apply here so the date will be encoded in a minimal number of bytes. Until about the year 2106 these dates will encode in 6 bytes -- one byte for the tag, one byte for the type and 4 bytes for the integer. After that it will encode to 10 bytes.  Negative values are supported for dates before 1970.  If you care about leap-seconds and that level of accuracy, make sure the system you are running this code on does it correctly. This code just takes the value passed in.  This implementation cannot encode fractional seconds using float or double even though that is allowed by CBOR, but you can encode them if you want to by calling QCBOREncode_AddTag() and QCBOREncode_AddDouble().  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddTDaysEpoch(). |

```c
static void QCBOREncode_AddTDateEpoch ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateEpoch`](../document.lm2#L13351):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateEpoch(input_pCtx input_uTagRequirement input_nDate)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2953) · [LMX adapter: document.lm2:13332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13332)

Source: [qcbor_encode.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-775) · [LMX adapter: document.lm2:13332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13332) · [qcbor_encode.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-810) · [LMX adapter: document.lm2:13332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13332)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTDateEpochToMapN`](../document.lm2#L12871):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDate)
```

**Implementation in header:** [qcbor_encode.h:2974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2974) · [LMX adapter: document.lm2:12861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12861)

Source: [qcbor_encode.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-821) · [LMX adapter: document.lm2:12861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12861)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_8e2d4a933906cc86"></a>
## `QCBOREncode_AddTDateEpochToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nDate` | `int64_t` | Epoch date to encode, measured in seconds since 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddTDateEpochToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateEpochToMapSZ`](../document.lm2#L12050):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDate)
```

**Implementation in header:** [qcbor_encode.h:2964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2964) · [LMX adapter: document.lm2:12040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12040)

Source: [qcbor_encode.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-815) · [LMX adapter: document.lm2:12040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12040)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_ee6cb086fff05157"></a>
## `QCBOREncode_AddTDateString`

Add an RFC 3339 date string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the date to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `szDate` | `const: @char` | [in] Null-terminated string with date to add.  The string szDate should be in the form of [RFC 3339] (https://www.rfc-editor.org/rfc/rfc3339.html) as defined by section 3.3 in [RFC 4287] (https://www.rfc-editor.org/rfc/rfc4287.html). This is as described in section 3.4.1 in [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html#section3.1.4).  Note that this function doesn't validate the format of the date string at all. If you add an incorrect format date string, the generated CBOR will be incorrect and the receiver may not be able to handle it.  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddTDayString(). |

```c
static void QCBOREncode_AddTDateString ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateString`](../document.lm2#L13313):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateString(input_pCtx input_uTagRequirement input_szDate)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3941) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298)

Source: [qcbor_encode.h:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1456) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298) · [qcbor_encode.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1480) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_53f42ccb6e963166"></a>
## `QCBOREncode_AddTDateStringToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `szDate` | `const: @char` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddTDateStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateStringToMapN`](../document.lm2#L12848):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
```

**Implementation in header:** [qcbor_encode.h:3962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3962) · [LMX adapter: document.lm2:12838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12838)

Source: [qcbor_encode.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1491) · [LMX adapter: document.lm2:12838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12838)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_6f25c1a7900b4275"></a>
## `QCBOREncode_AddTDateStringToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `szDate` | `const: @char` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddTDateStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDateStringToMapSZ`](../document.lm2#L12027):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
```

**Implementation in header:** [qcbor_encode.h:3952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3952) · [LMX adapter: document.lm2:12017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12017)

Source: [qcbor_encode.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1485) · [LMX adapter: document.lm2:12017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12017)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_ebd59f7fcb0761ea"></a>
## `QCBOREncode_AddTDaysEpoch`

Add an epoch-based day-count date.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the date to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `nDays` | `int64_t` | [in] Number of days before or after 1970-01-0.  This date format is described in [RFC 8943] (https://www.rfc-editor.org/rfc/rfc8943.html).  The preferred integer serialization rules apply here so the date will be encoded in a minimal number of bytes. Until about the year 2149 these dates will encode in 4 bytes -- one byte for the tag, one byte for the type and 2 bytes for the integer.  See also QCBOREncode_AddTDateEpoch(). |

```c
static void QCBOREncode_AddTDaysEpoch ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nDays )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysEpoch`](../document.lm2#L13368):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysEpoch(input_pCtx input_uTagRequirement input_nDays)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3010) · [LMX adapter: document.lm2:13355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13355)

Source: [qcbor_encode.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-830) · [LMX adapter: document.lm2:13355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13355) · [qcbor_encode.h:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-849) · [LMX adapter: document.lm2:13355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13355)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTDaysEpochToMapN`](../document.lm2#L12885):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDays)
```

**Implementation in header:** [qcbor_encode.h:3031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3031) · [LMX adapter: document.lm2:12875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12875)

Source: [qcbor_encode.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-860) · [LMX adapter: document.lm2:12875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12875)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_9e8a656d658d3f65"></a>
## `QCBOREncode_AddTDaysEpochToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nDays` | `int64_t` | Epoch date to encode, measured in days relative to 1970-01-01. † |

```c
static void QCBOREncode_AddTDaysEpochToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nDays )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysEpochToMapSZ`](../document.lm2#L12064):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDays)
```

**Implementation in header:** [qcbor_encode.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3021) · [LMX adapter: document.lm2:12054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12054)

Source: [qcbor_encode.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-854) · [LMX adapter: document.lm2:12054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12054)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_f0a3b53923ac2f85"></a>
## `QCBOREncode_AddTDaysString`

Add a date-only string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the date to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `szDate` | `const: @char` | [in] Null-terminated string with date to add.  This date format is described in [RFC 8943] (https://www.rfc-editor.org/rfc/rfc8943.html), but that mainly references RFC 3339.  The string szDate must be in the forrm specified the ABNF for a full-date in [RFC 3339] (https://www.rfc-editor.org/rfc/rfc3339.html). Examples of this are "1985-04-12" and "1937-01-01".  The time and the time zone are never included.  Note that this function doesn't validate the format of the date string at all. If you add an incorrect format date string, the generated CBOR will be incorrect and the receiver may not be able to handle it.  Error handling is the same as QCBOREncode_AddInt64().  See also QCBOREncode_AddTDateString(). |

```c
static void QCBOREncode_AddTDaysString ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysString`](../document.lm2#L13327):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysString(input_pCtx input_uTagRequirement input_szDate)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3995) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298)

Source: [qcbor_encode.h:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1497) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298) · [qcbor_encode.h:1523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1523) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_2c5c1eb91c14e6ba"></a>
## `QCBOREncode_AddTDaysStringToMapN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `szDate` | `const: @char` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddTDaysStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysStringToMapN`](../document.lm2#L12856):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
```

**Implementation in header:** [qcbor_encode.h:4016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4016) · [LMX adapter: document.lm2:12838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12838)

Source: [qcbor_encode.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1534) · [LMX adapter: document.lm2:12838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12838)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_0544e969399f74e6"></a>
## `QCBOREncode_AddTDaysStringToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `szDate` | `const: @char` | Date/time text for the CBOR date string. † |

```c
static void QCBOREncode_AddTDaysStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , const char * szDate )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDaysStringToMapSZ`](../document.lm2#L12035):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
```

**Implementation in header:** [qcbor_encode.h:4006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4006) · [LMX adapter: document.lm2:12017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12017)

Source: [qcbor_encode.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1528) · [LMX adapter: document.lm2:12017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12017)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_5541db1b82b5e91a"></a>
## `QCBOREncode_AddTDecimalFraction`

Add a decimal fraction to the encoded output.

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFraction`](../document.lm2#L13388):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFraction(input_pCtx input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_encode.h:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3298) · [LMX adapter: document.lm2:13373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13373)

Source: [qcbor_encode.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1067) · [LMX adapter: document.lm2:13373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13373) · [qcbor_encode.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1108) · [LMX adapter: document.lm2:13373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13373)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_36cba87e48d12ce3"></a>
## `QCBOREncode_AddTDecimalFractionBigNum`

Add a decimal fraction with a big number mantissa to the encoded output.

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

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFractionBigNum`](../document.lm2#L13273):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3385) · [LMX adapter: document.lm2:13256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13256)

Source: [qcbor_encode.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1128) · [LMX adapter: document.lm2:13256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13256) · [qcbor_encode.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1149) · [LMX adapter: document.lm2:13256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13256)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTDecimalFractionBigNumToMapN`](../document.lm2#L12815):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3422) · [LMX adapter: document.lm2:12801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12801)

Source: [qcbor_encode.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1164) · [LMX adapter: document.lm2:12801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12801)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_d48f6656486f4ed6"></a>
## `QCBOREncode_AddTDecimalFractionBigNumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Mantissa` | `UsefulBufC` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `bIsNegative` | `native_bool` | Sign of the encoded or decoded large numeric value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddTDecimalFractionBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../document.lm2#L11994):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3406) · [LMX adapter: document.lm2:11980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11980)

Source: [qcbor_encode.h:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1156) · [LMX adapter: document.lm2:11980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11980)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTDecimalFractionToMapN`](../document.lm2#L12901):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3332) · [LMX adapter: document.lm2:12890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12890)

Source: [qcbor_encode.h:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1121) · [LMX adapter: document.lm2:12890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12890)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_00bb7e43f37c89d1"></a>
## `QCBOREncode_AddTDecimalFractionToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `nMantissa` | `int64_t` | Mantissa of the CBOR decimal fraction or big-float value. † |
| `nBase10Exponent` | `int64_t` | Base-10 exponent of the CBOR decimal fraction. † |

```c
static void QCBOREncode_AddTDecimalFractionToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase10Exponent )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTDecimalFractionToMapSZ`](../document.lm2#L12080):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

**Implementation in header:** [qcbor_encode.h:3318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3318) · [LMX adapter: document.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12069)

Source: [qcbor_encode.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1114) · [LMX adapter: document.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12069)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_f776ee8e2d65153d"></a>
## `QCBOREncode_AddTMIMEData`

MIME encoded data to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the MIME data to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `MIMEData` | `UsefulBufC` | [in] Pointer and length of the MIME data.  The text content is in MIME format per [RFC 2045] (https://www.rfc-editor.org/rfc/rfc2045.html) including the headers.  It is output as CBOR major type 2, a binary string, with tag |

```c
static void QCBOREncode_AddTMIMEData ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC MIMEData )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTMIMEData`](../document.lm2#L13220):**

```lm2
document.binary\qcbor\QCBOREncode_AddTMIMEData(input_pCtx input_uTagRequirement input_MIMEData)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_encode.h:3887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3887) · [LMX adapter: document.lm2:13209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13209)

Source: [qcbor_encode.h:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1410) · [LMX adapter: document.lm2:13209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13209) · [qcbor_encode.h:1439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1439) · [LMX adapter: document.lm2:13209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13209)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTMIMEDataToMapN`](../document.lm2#L12768):**

```lm2
document.binary\qcbor\QCBOREncode_AddTMIMEDataToMapN(input_pCtx input_nLabel input_uTagRequirement input_MIMEData)
```

**Implementation in header:** [qcbor_encode.h:3908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3908) · [LMX adapter: document.lm2:12758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12758)

Source: [qcbor_encode.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1450) · [LMX adapter: document.lm2:12758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12758)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_cc7195ca69a186e1"></a>
## `QCBOREncode_AddTMIMEDataToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `MIMEData` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTMIMEDataToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC MIMEData )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTMIMEDataToMapSZ`](../document.lm2#L11947):**

```lm2
document.binary\qcbor\QCBOREncode_AddTMIMEDataToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MIMEData)
```

**Implementation in header:** [qcbor_encode.h:3898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3898) · [LMX adapter: document.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11937)

Source: [qcbor_encode.h:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1444) · [LMX adapter: document.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11937)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_469a5eb2fc0558ed"></a>
## `QCBOREncode_AddTNegativeBignum`

Add a negative big number to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `BigNumber` | `UsefulBufC` | [in] Pointer and length of the big number. |

```c
static void QCBOREncode_AddTNegativeBignum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTNegativeBignum`](../document.lm2#L13182):**

```lm2
document.binary\qcbor\QCBOREncode_AddTNegativeBignum(input_pCtx input_uTagRequirement input_BigNumber)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_encode.h:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3235) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13173)

Source: [qcbor_encode.h:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1026) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13173) · [qcbor_encode.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1049) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13173)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTNegativeBignumToMapN`](../document.lm2#L12732):**

```lm2
document.binary\qcbor\QCBOREncode_AddTNegativeBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3256) · [LMX adapter: document.lm2:12722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12722)

Source: [qcbor_encode.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1060) · [LMX adapter: document.lm2:12722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12722)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_ea6b018e598b18a9"></a>
## `QCBOREncode_AddTNegativeBignumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddTNegativeBignumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTNegativeBignumToMapSZ`](../document.lm2#L11911):**

```lm2
document.binary\qcbor\QCBOREncode_AddTNegativeBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3246) · [LMX adapter: document.lm2:11901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11901)

Source: [qcbor_encode.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1054) · [LMX adapter: document.lm2:11901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11901)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_5c76516daae9f2c8"></a>
## `QCBOREncode_AddTPositiveBignum`

Add a positive big number to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `BigNumber` | `UsefulBufC` | [in] Pointer and length of the big number. |

```c
static void QCBOREncode_AddTPositiveBignum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTPositiveBignum`](../document.lm2#L13190):**

```lm2
document.binary\qcbor\QCBOREncode_AddTPositiveBignum(input_pCtx input_uTagRequirement input_BigNumber)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_encode.h:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3175) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13173)

Source: [qcbor_encode.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-987) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13173) · [qcbor_encode.h:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1009) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13173)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTPositiveBignumToMapN`](../document.lm2#L12740):**

```lm2
document.binary\qcbor\QCBOREncode_AddTPositiveBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3196) · [LMX adapter: document.lm2:12722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12722)

Source: [qcbor_encode.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1020) · [LMX adapter: document.lm2:12722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12722)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_acf9068428c074a6"></a>
## `QCBOREncode_AddTPositiveBignumToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `BigNumber` | `UsefulBufC` | Magnitude bytes of the CBOR large-integer value. † |

```c
static void QCBOREncode_AddTPositiveBignumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTPositiveBignumToMapSZ`](../document.lm2#L11919):**

```lm2
document.binary\qcbor\QCBOREncode_AddTPositiveBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
```

**Implementation in header:** [qcbor_encode.h:3186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3186) · [LMX adapter: document.lm2:11901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11901)

Source: [qcbor_encode.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1014) · [LMX adapter: document.lm2:11901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11901)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_aaa8ed91f7428828"></a>
## `QCBOREncode_AddTRegex`

Add Perl Compatible Regular Expression.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] Encoding context to add the regular expression to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `Regex` | `UsefulBufC` | [in] Pointer and length of the regular expression.  The text content is Perl Compatible Regular Expressions (PCRE) / JavaScript syntax [ECMA262].  It is output as CBOR major type 3, a text string, with tag @ref CBOR_TAG_REGEX indicating the text string is a regular expression. |

```c
static void QCBOREncode_AddTRegex ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Regex )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTRegex`](../document.lm2#L13235):**

```lm2
document.binary\qcbor\QCBOREncode_AddTRegex(input_pCtx input_uTagRequirement input_Regex)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3832) · [LMX adapter: document.lm2:13224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13224)

Source: [qcbor_encode.h:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1378) · [LMX adapter: document.lm2:13224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13224) · [qcbor_encode.h:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1393) · [LMX adapter: document.lm2:13224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13224)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTRegexToMapN`](../document.lm2#L12782):**

```lm2
document.binary\qcbor\QCBOREncode_AddTRegexToMapN(input_pCtx input_nLabel input_uTagRequirement input_Regex)
```

**Implementation in header:** [qcbor_encode.h:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3853) · [LMX adapter: document.lm2:12772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12772)

Source: [qcbor_encode.h:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1404) · [LMX adapter: document.lm2:12772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12772)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_5460369e61ce1a73"></a>
## `QCBOREncode_AddTRegexToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `Regex` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTRegexToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Regex )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTRegexToMapSZ`](../document.lm2#L11961):**

```lm2
document.binary\qcbor\QCBOREncode_AddTRegexToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Regex)
```

**Implementation in header:** [qcbor_encode.h:3843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3843) · [LMX adapter: document.lm2:11951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11951)

Source: [qcbor_encode.h:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1398) · [LMX adapter: document.lm2:11951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11951)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_cdd691ed25ea22df"></a>
## `QCBOREncode_AddTURI`

Add a text URI to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the URI to. |
| `uTagRequirement` | `uint8_t` | [in] Either `QCBOR_ENCODE_AS_TAG` or |
| `URI` | `UsefulBufC` | [in] Pointer and length of the URI.  The format of URI must be per [RFC 3986] (https://www.rfc-editor.org/rfc/rfc3986.html).  It is output as CBOR major type 3, a text string, with tag @ref CBOR_TAG_URI indicating the text string is a URI.  A URI in a NULL-terminated string, `szURI`, can be easily added with this code:  QCBOREncode_AddTURI(pCtx, QCBOR_ENCODE_AS_TAG, UsefulBuf_FromSZ(szURI)); |

```c
static void QCBOREncode_AddTURI ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC URI )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTURI`](../document.lm2#L13251):**

```lm2
document.binary\qcbor\QCBOREncode_AddTURI(input_pCtx input_uTagRequirement input_URI)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Implementation in header:** [qcbor_encode.h:3664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3664) · [LMX adapter: document.lm2:13239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13239)

Source: [qcbor_encode.h:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1276) · [LMX adapter: document.lm2:13239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13239) · [qcbor_encode.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1296) · [LMX adapter: document.lm2:13239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13239)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTURIToMapN`](../document.lm2#L12796):**

```lm2
document.binary\qcbor\QCBOREncode_AddTURIToMapN(input_pCtx input_nLabel input_uTagRequirement input_URI)
```

**Implementation in header:** [qcbor_encode.h:3685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3685) · [LMX adapter: document.lm2:12786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12786)

Source: [qcbor_encode.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1307) · [LMX adapter: document.lm2:12786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12786)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_d9d8366878588873"></a>
## `QCBOREncode_AddTURIToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uTagRequirement` | `uint8_t` | Policy for whether the CBOR semantic tag is required, allowed or prohibited. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTURIToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC URI )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTURIToMapSZ`](../document.lm2#L11975):**

```lm2
document.binary\qcbor\QCBOREncode_AddTURIToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_URI)
```

**Implementation in header:** [qcbor_encode.h:3675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3675) · [LMX adapter: document.lm2:11965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11965)

Source: [qcbor_encode.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1301) · [LMX adapter: document.lm2:11965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11965)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_9c30bd0346293e21"></a>
## `QCBOREncode_AddTag`

Add a tag number.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the tag to. |
| `uTag` | `uint64_t` | [in] The tag to add  This outputs a CBOR major type 6 item that tags the next data item that is output usually to indicate it is some new data type.  For many of the common standard tags, a function to encode data using it is provided and this is not needed. For example, QCBOREncode_AddTDateEpoch() already exists to output integers representing dates with the right tag.  The tag is applied to the next data item added to the encoded output. That data item that is to be tagged can be of any major CBOR type. Any number of tags can be added to a data item by calling this multiple times before the data item is added.  See `Tags`-Overview for discussion of creating new non-standard tags. See QCBORDecode_GetNext() for discussion of decoding custom tags. |

```c
static void QCBOREncode_AddTag ( QCBOREncodeContext * pCtx , uint64_t uTag )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTag`](../document.lm2#L13077):**

```lm2
document.binary\qcbor\QCBOREncode_AddTag(input_pCtx input_uTag)
```

**Implementation in header:** [qcbor_encode.h:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2803) · [LMX adapter: document.lm2:13063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13063)

Source: [qcbor_encode.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-748) · [LMX adapter: document.lm2:13063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13063) · [qcbor_encode.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-772) · [LMX adapter: document.lm2:13063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13063)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_03cbea4c681446d9"></a>
## `QCBOREncode_AddText`

Add a UTF-8 text string to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the text to. |
| `Text` | `UsefulBufC` | [in] Pointer and length of text to add.  The text passed in must be unencoded UTF-8 according to [RFC 3629] (https://www.rfc-editor.org/rfc/rfc3629.html). There is no NULL termination. The text is added as CBOR major type 3.  If called with `nBytesLen` equal to 0, an empty string will be added. When `nBytesLen` is 0, `pBytes` may be `NULL.`  Note that the restriction of the buffer length to a `uint32_t` is entirely intentional as this encoder is not capable of encoding lengths greater. This limit to 4GB for a text string should not be a problem.  Text lines in Internet protocols (on the wire) are delimited by either a CRLF or just an LF. Officially many protocols specify CRLF, but implementations often work with either. CBOR type 3 text can be either line ending, even a mixture of both.  Operating systems usually have a line end convention. Windows uses CRLF. Linux and MacOS use LF. Some applications on a given OS may work with either and some may not.  The majority of use cases and CBOR protocols using type 3 text will work with either line ending. However, some use cases or protocols may not work with either in which case translation to and/or from the local line end convention, typically that of the OS, is necessary.  QCBOR does no line ending translation for type 3 text when encoding and decoding.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddText ( QCBOREncodeContext * pCtx , UsefulBufC Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddText`](../document.lm2#L11279):**

```lm2
document.binary\qcbor\QCBOREncode_AddText(input_pCtx input_Text)
```

**Implementation in header:** [qcbor_encode.h:2741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2741) · [LMX adapter: document.lm2:11260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11260)

Source: [qcbor_encode.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-563) · [LMX adapter: document.lm2:11260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11260) · [qcbor_encode.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-602) · [LMX adapter: document.lm2:11260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11260)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_c0e5a0811fc63ad3"></a>
## `QCBOREncode_AddTextToMap`

Use QCBOREncode_AddTextToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Text` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTextToMap`](../document.lm2#L11576):**

```lm2
document.binary\qcbor\QCBOREncode_AddTextToMap(input_pCtx input_szLabel input_Text)
```

**Implementation in header:** [qcbor_encode.h:2756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2756) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11567)

Source: [qcbor_encode.h:2238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2238) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11567) · [qcbor_encode.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2240) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11567)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddTextToMapN`](../document.lm2#L12462):**

```lm2
document.binary\qcbor\QCBOREncode_AddTextToMapN(input_pCtx input_nLabel input_Text)
```

**Implementation in header:** [qcbor_encode.h:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2762) · [LMX adapter: document.lm2:12454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12454)

Source: [qcbor_encode.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-608) · [LMX adapter: document.lm2:12454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12454)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_4e8ea98c25ae7037"></a>
## `QCBOREncode_AddTextToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `Text` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddTextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Text )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddTextToMapSZ`](../document.lm2#L11583):**

```lm2
document.binary\qcbor\QCBOREncode_AddTextToMapSZ(input_pCtx input_szLabel input_Text)
```

**Implementation in header:** [qcbor_encode.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2747) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11567)

Source: [qcbor_encode.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-605) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11567)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_bfb5b767ddb4cd21"></a>
## `QCBOREncode_AddUInt64`

Add an unsigned 64-bit integer to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the integer to. |
| `uNum` | `uint64_t` | [in] The integer to add.  The integer will be encoded and added to the CBOR output.  The only reason so use this function is for integers larger than |

```c
static void QCBOREncode_AddUInt64 ( QCBOREncodeContext * pCtx , uint64_t uNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUInt64`](../document.lm2#L13059):**

```lm2
document.binary\qcbor\QCBOREncode_AddUInt64(input_pCtx input_uNum)
```

<details>
<summary>Details from the library documentation</summary>

INT64_MAX and smaller than `UINT64_MAX.` Otherwise
QCBOREncode_AddInt64() will work fine.

Error handling is the same as for QCBOREncode_AddInt64().

</details>

**Implementation in header:** [qcbor_encode.h:2709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2709) · [LMX adapter: document.lm2:13051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13051)

Source: [qcbor_encode.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-539) · [LMX adapter: document.lm2:13051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13051) · [qcbor_encode.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-554) · [LMX adapter: document.lm2:13051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13051)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_2a7477cfbf939be3"></a>
## `QCBOREncode_AddUInt64ToMap`

Use QCBOREncode_AddUInt64ToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uNum` | `uint64_t` | Unsigned integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddUInt64ToMap ( QCBOREncodeContext * pCtx , const char * szLabel , uint64_t uNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUInt64ToMap`](../document.lm2#L11867):**

```lm2
document.binary\qcbor\QCBOREncode_AddUInt64ToMap(input_pCtx input_szLabel input_uNum)
```

**Implementation in header:** [qcbor_encode.h:2725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2725) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11858)

Source: [qcbor_encode.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2234) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11858) · [qcbor_encode.h:2236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2236) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11858) · [qcbor_encode.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2234) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11858)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddUInt64ToMapN`](../document.lm2#L12695):**

```lm2
document.binary\qcbor\QCBOREncode_AddUInt64ToMapN(input_pCtx input_nLabel input_uNum)
```

**Implementation in header:** [qcbor_encode.h:2731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2731) · [LMX adapter: document.lm2:12687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12687)

Source: [qcbor_encode.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-560) · [LMX adapter: document.lm2:12687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12687)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_b096d533959ae064"></a>
## `QCBOREncode_AddUInt64ToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `uNum` | `uint64_t` | Unsigned integer value to encode as the CBOR map-entry value. † |

```c
static void QCBOREncode_AddUInt64ToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint64_t uNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUInt64ToMapSZ`](../document.lm2#L11874):**

```lm2
document.binary\qcbor\QCBOREncode_AddUInt64ToMapSZ(input_pCtx input_szLabel input_uNum)
```

**Implementation in header:** [qcbor_encode.h:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2716) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11858)

Source: [qcbor_encode.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-557) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11858)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_6c9e7ce7c1aacb3c"></a>
## `QCBOREncode_AddURI`

Use QCBOREncode_AddTURI() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddURI ( QCBOREncodeContext * pCtx , UsefulBufC URI )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddURI`](../document.lm2#L11290):**

```lm2
document.binary\qcbor\QCBOREncode_AddURI(input_pCtx input_URI)
```

**Implementation in header:** [qcbor_encode.h:3695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3695) · [LMX adapter: document.lm2:11283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11283)

Source: [qcbor_encode.h:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2410) · [LMX adapter: document.lm2:11283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11283) · [qcbor_encode.h:2412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2412) · [LMX adapter: document.lm2:11283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11283)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_12547a8e4ecf438f"></a>
## `QCBOREncode_AddURIToMap`

Use QCBOREncode_AddTURIToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddURIToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC URI )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddURIToMap`](../document.lm2#L11596):**

```lm2
document.binary\qcbor\QCBOREncode_AddURIToMap(input_pCtx input_szLabel input_URI)
```

**Implementation in header:** [qcbor_encode.h:3701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3701) · [LMX adapter: document.lm2:11587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11587)

Source: [qcbor_encode.h:2414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2414) · [LMX adapter: document.lm2:11587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11587) · [qcbor_encode.h:2416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2416) · [LMX adapter: document.lm2:11587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11587)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_dd9b9a85a45f2216"></a>
## `QCBOREncode_AddURIToMapN`

Use QCBOREncode_AddTURIToMapN() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `nLabel` | `int64_t` | Integer label selecting the entry in a CBOR map. † |
| `URI` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_AddURIToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC URI )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddURIToMapN`](../document.lm2#L12475):**

```lm2
document.binary\qcbor\QCBOREncode_AddURIToMapN(input_pCtx input_nLabel input_URI)
```

**Implementation in header:** [qcbor_encode.h:3709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3709) · [LMX adapter: document.lm2:12466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12466)

Source: [qcbor_encode.h:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2418) · [LMX adapter: document.lm2:12466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12466) · [qcbor_encode.h:2420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2420) · [LMX adapter: document.lm2:12466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12466)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_8cb5ac618d0d2da8"></a>
## `QCBOREncode_AddUndef`

Add an "undef" to the encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the "undef" to.  Adds the undef value as CBOR major type 7.  Note that this value will not translate to JSON.  "undef" doesn't have any special meaning in CBOR such as a terminating value for a string or an empty value.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddUndef ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUndef`](../document.lm2#L14096):**

```lm2
document.binary\qcbor\QCBOREncode_AddUndef(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4126) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1582) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1597) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_85a1eb30673ab3bf"></a>
## `QCBOREncode_AddUndefToMap`

Use QCBOREncode_AddUndefToMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddUndefToMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUndefToMap`](../document.lm2#L11357):**

```lm2
document.binary\qcbor\QCBOREncode_AddUndefToMap(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4139) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:2506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2506) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337) · [qcbor_encode.h:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2508) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_AddUndefToMapN`](../document.lm2#L12285):**

```lm2
document.binary\qcbor\QCBOREncode_AddUndefToMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_encode.h:4145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4145) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

Source: [qcbor_encode.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1603) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_084b8200a1c96fcd"></a>
## `QCBOREncode_AddUndefToMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_AddUndefToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_AddUndefToMapSZ`](../document.lm2#L11363):**

```lm2
document.binary\qcbor\QCBOREncode_AddUndefToMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4132) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:1600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1600) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_7c62738cdbecb7e2"></a>
## `QCBOREncode_BstrWrap`

Indicate start of encoded CBOR to be wrapped in a bstr.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the bstr-wrapped CBOR in.  All added encoded items between this call and a call to QCBOREncode_CloseBstrWrap2() will be wrapped in a bstr. They will appear in the final output as a byte string.  That byte string will contain encoded CBOR. This increases nesting level by one.  The typical use case is for encoded CBOR that is to be cryptographically hashed, as part of a [RFC 9052, COSE] (https://www.rfc-editor.org/rfc/rfc9052.html) implementation. The wrapping byte string is taken as input by the hash function (which is why it is returned by QCBOREncode_CloseBstrWrap2()).  It is also easy to recover on decoding with standard CBOR decoders.  Using QCBOREncode_BstrWrap() and QCBOREncode_CloseBstrWrap2() avoids having to encode the items first in one buffer (e.g., the COSE payload) and then add that buffer as a bstr to another encoding (e.g. the COSE to-be-signed bytes, the `Sig_structure`) potentially halving the memory needed.  CBOR by nature must be decoded item by item in order from the start.  By wrapping some CBOR in a byte string, the decoding of that wrapped CBOR can be skipped. This is another use of wrapping, perhaps because the CBOR is large and deeply nested. Perhaps APIs for handling one defined CBOR message that is being embedded in another only take input as a byte string. Perhaps the desire is to be able to decode the out layer even in the wrapped has errors. |

```c
static void QCBOREncode_BstrWrap ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_BstrWrap`](../document.lm2#L14115):**

```lm2
document.binary\qcbor\QCBOREncode_BstrWrap(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4291) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1845) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1877) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_900b5474c33caa54"></a>
## `QCBOREncode_BstrWrapInMap`

Use QCBOREncode_BstrWrapInMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_BstrWrapInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_BstrWrapInMap`](../document.lm2#L11370):**

```lm2
document.binary\qcbor\QCBOREncode_BstrWrapInMap(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4304) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:2534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2534) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337) · [qcbor_encode.h:2536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2536) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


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

**Call shape [`QCBOREncode_BstrWrapInMapN`](../document.lm2#L12291):**

```lm2
document.binary\qcbor\QCBOREncode_BstrWrapInMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_encode.h:4310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4310) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

Source: [qcbor_encode.h:1883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1883) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_256893b4f4da49a1"></a>
## `QCBOREncode_BstrWrapInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_BstrWrapInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_BstrWrapInMapSZ`](../document.lm2#L11376):**

```lm2
document.binary\qcbor\QCBOREncode_BstrWrapInMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4297) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1880) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_1ac16fb0aea0aec7"></a>
## `QCBOREncode_CancelBstrWrap`

Cancel byte string wrapping.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context.  This cancels QCBOREncode_BstrWrap() making the encoding as if it were never called.  WARNING: This does not work on QCBOREncode_BstrWrapInMapSZ() or QCBOREncode_BstrWrapInMapN() and there is no error detection of an attempt at their use.  This only works if nothing has been added into the wrapped byte string.  If something has been added, this sets the error |

```c
void QCBOREncode_CancelBstrWrap ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_CancelBstrWrap`](../document.lm2#L14124):**

```lm2
document.binary\qcbor\QCBOREncode_CancelBstrWrap(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_CANNOT_CANCEL.

Public function for canceling a bstr wrap. See qcbor/qcbor_encode.h

</details>

**C implementation:** [qcbor_encode.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-967)

Source: [qcbor_encode.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-963) · [qcbor_encode.h:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1928) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1945) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_d33c3a9638e20e49"></a>
## `QCBOREncode_CloseArray`

Close an open array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close the array in.  The closes an array opened by QCBOREncode_OpenArray(). It reduces nesting level by one. All arrays (and maps) must be closed before calling QCBOREncode_Finish().  When an error occurs as a result of this call, the encoder records the error and enters the error state. The error will be returned when QCBOREncode_Finish() is called.  If this has been called more times than QCBOREncode_OpenArray(), then |

```c
static void QCBOREncode_CloseArray ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseArray`](../document.lm2#L14134):**

```lm2
document.binary\qcbor\QCBOREncode_CloseArray(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_TOO_MANY_CLOSES will be returned when QCBOREncode_Finish()
is called.

If this is called and it is not an array that is currently open,
QCBOR_ERR_CLOSE_MISMATCH will be returned when
QCBOREncode_Finish() is called.

</details>

**Implementation in header:** [qcbor_encode.h:4180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4180) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1681) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1703) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_7211e07611f448e8"></a>
## `QCBOREncode_CloseArrayIndefiniteLength`

Close an open indefinite length array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close the array in.  This is the same as QCBOREncode_CloseArray(), but the open array that is being close must be of indefinite length. |

```c
static void QCBOREncode_CloseArrayIndefiniteLength ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseArrayIndefiniteLength`](../document.lm2#L14141):**

```lm2
document.binary\qcbor\QCBOREncode_CloseArrayIndefiniteLength(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4248) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1795) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1804) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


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

**Call shape [`QCBOREncode_CloseBstrWrap`](../document.lm2#L13016):**

```lm2
document.binary\qcbor\QCBOREncode_CloseBstrWrap(input_pCtx input_pWrappedCBOR)
```

**Implementation in header:** [qcbor_encode.h:4317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4317) · [LMX adapter: document.lm2:13010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13010)

Source: [qcbor_encode.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1925) · [LMX adapter: document.lm2:13010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13010)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_0ae4a9b3b9e4e298"></a>
## `QCBOREncode_CloseBstrWrap2`

Close a wrapping bstr.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close of bstr wrapping in. |
| `bIncludeCBORHead` | `native_bool` | [in] Include the encoded CBOR head of the bstr as well as the bytes in `pWrappedCBOR.` |
| `pWrappedCBOR` | `@UsefulBufC` | [out] A `UsefulBufC` containing wrapped bytes.  The closes a wrapping bstr opened by QCBOREncode_BstrWrap(). It reduces nesting level by one.  A pointer and length of the enclosed encoded CBOR is returned in @c *pWrappedCBOR if it is not `NULL.` The main purpose of this is so this data can be hashed (e.g., with SHA-256) as part of a [RFC 9052, COSE] (https://www.rfc-editor.org/rfc/rfc9052.html) implementation. **WARNING**, this pointer and length should be used right away before any other calls to `QCBOREncode_CloseXxx`() as they will move data around and the pointer and length will no longer be to the correct encoded CBOR.  When an error occurs as a result of this call, the encoder records the error and enters the error state. The error will be returned when QCBOREncode_Finish() is called.  If this has been called more times than QCBOREncode_BstrWrap(), then `QCBOR_ERR_TOO_MANY_CLOSES` will be returned when QCBOREncode_Finish() is called.  If this is called and it is not a wrapping bstr that is currently open, `QCBOR_ERR_CLOSE_MISMATCH` will be returned when QCBOREncode_Finish() is called.  QCBOREncode_CloseBstrWrap() is a deprecated version of this function that is equivalent to the call with `bIncludeCBORHead` `true.` |

```c
void QCBOREncode_CloseBstrWrap2 ( QCBOREncodeContext * pCtx , bool bIncludeCBORHead , UsefulBufC * pWrappedCBOR )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseBstrWrap2`](../document.lm2#L12955):**

```lm2
document.binary\qcbor\QCBOREncode_CloseBstrWrap2(input_pCtx input_bIncludeCBORHead input_pWrappedCBOR)
```

**C implementation:** [qcbor_encode.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-926)

Source: [qcbor_encode.h:1886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1886) · [LMX adapter: document.lm2:12934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12934) · [qcbor_encode.h:1922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1922) · [LMX adapter: document.lm2:12934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12934)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_260e624667ba42cc"></a>
## `QCBOREncode_CloseBytes`

Close out a byte string written directly to encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the bytes to. |
| `uAmount` | `size_t` | [out] The number of bytes written, the length of the byte string.  This closes out a call to QCBOREncode_OpenBytes().  This inserts a CBOR header at the front of the byte string value to make it a well-formed byte string.  If there was no call to QCBOREncode_OpenBytes() then @ref QCBOR_ERR_TOO_MANY_CLOSES is set. |

```c
void QCBOREncode_CloseBytes ( QCBOREncodeContext * pCtx , size_t uAmount )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseBytes`](../document.lm2#L13046):**

```lm2
document.binary\qcbor\QCBOREncode_CloseBytes(input_pCtx input_uAmount)
```

**C implementation:** [qcbor_encode.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1019)

Source: [qcbor_encode.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-936) · [LMX adapter: document.lm2:13036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13036) · [qcbor_encode.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-951) · [LMX adapter: document.lm2:13036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13036)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_87056016a159aa6f"></a>
## `QCBOREncode_CloseMap`

Close an open map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close the map in.  This closes a map opened by QCBOREncode_OpenMap(). It reduces nesting level by one.  When an error occurs as a result of this call, the encoder records the error and enters the error state. The error will be returned when QCBOREncode_Finish() is called.  If this has been called more times than QCBOREncode_OpenMap(), then |

```c
static void QCBOREncode_CloseMap ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseMap`](../document.lm2#L14150):**

```lm2
document.binary\qcbor\QCBOREncode_CloseMap(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

QCBOR_ERR_TOO_MANY_CLOSES will be returned when
QCBOREncode_Finish() is called.

If this is called and it is not a map that is currently open,
QCBOR_ERR_CLOSE_MISMATCH will be returned when
QCBOREncode_Finish() is called.

</details>

**Implementation in header:** [qcbor_encode.h:4213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4213) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1749) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1770) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_f75c89fbe4b39e21"></a>
## `QCBOREncode_CloseMapIndefiniteLength`

Close an open indefinite length map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to close the map in.  This is the same as QCBOREncode_CloseMap(), but the open map that is being close must be of indefinite length. |

```c
static void QCBOREncode_CloseMapIndefiniteLength ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_CloseMapIndefiniteLength`](../document.lm2#L14157):**

```lm2
document.binary\qcbor\QCBOREncode_CloseMapIndefiniteLength(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4284) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1831) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1840) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_ef6f1f9a89cb86b4"></a>
## `QCBOREncode_EncodeHead`

Encode the head of a CBOR data item.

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

**Result:** Pointer and length of the encoded head or

**Call shape [`QCBOREncode_EncodeHead`](../document.lm2#L8978):**

```lm2
document.binary\qcbor\QCBOREncode_EncodeHead(input_Buffer input_uMajorType input_uMinLen input_uNumber)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_encode.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-269)

Source: [qcbor_encode.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-265) · [qcbor_encode.h:2178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2178) · [LMX adapter: document.lm2:8963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8963) · [qcbor_encode.h:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2215) · [LMX adapter: document.lm2:8963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8963)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_e6647c020fd84248"></a>
## `QCBOREncode_Finish`

Get the encoded result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The context to finish encoding with. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Structure in which the pointer and length of the encoded CBOR is returned. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBOREncode_Finish ( QCBOREncodeContext * pCtx , UsefulBufC * pEncodedCBOR )
```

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

**Call shape [`QCBOREncode_Finish`](../document.lm2#L13006):**

```lm2
document.binary\qcbor\QCBOREncode_Finish(input_pCtx input_pEncodedCBOR)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_encode.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1060)

Source: [qcbor_encode.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1056) · [qcbor_encode.h:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1976) · [LMX adapter: document.lm2:12983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12983) · [qcbor_encode.h:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2047) · [LMX adapter: document.lm2:12983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12983)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_a540d99b5d4e2cfc"></a>
## `QCBOREncode_FinishGetSize`

Get the encoded CBOR and error status.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The context to finish encoding with. |
| `uEncodedLen` | `@size_t` | [out] The length of the encoded or potentially encoded CBOR in bytes. |

**LMX result type:** `QCBORError`.

```c
QCBORError QCBOREncode_FinishGetSize ( QCBOREncodeContext * pCtx , size_t * uEncodedLen )
```

**Result:** The same errors as QCBOREncode_Finish().

This functions the same as QCBOREncode_Finish(), but only returns the
size of the encoded output.

**Call shape [`QCBOREncode_FinishGetSize`](../document.lm2#L13031):**

```lm2
document.binary\qcbor\QCBOREncode_FinishGetSize(input_pCtx input_uEncodedLen)
```

<a id="worked-capi_a540d99b5d4e2cfc"></a>
**LMX example · `QCBOREncode_FinishGetSize`**

Collect the inputs of `QCBOREncode_FinishGetSize` in one method description.

```lm2
ReadQCBOREncodeFinishGetSize:
    pCtx :@document.binary\qcbor\QCBOREncodeContext
    uEncodedLen :@size_t
    return: document.binary\qcbor\QCBORError
    run:
        return: document.binary\qcbor\QCBOREncode_FinishGetSize(pCtx uEncodedLen)
```

Calling `run` yields a `QCBORError` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Public function to get size of the encoded result. See qcbor/qcbor_encode.h

</details>

**C implementation:** [qcbor_encode.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1084)

Source: [qcbor_encode.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1080) · [qcbor_encode.h:2050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2050) · [LMX adapter: document.lm2:13021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13021) · [qcbor_encode.h:2063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2063) · [LMX adapter: document.lm2:13021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13021)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_70693b5c57065d9c"></a>
## `QCBOREncode_GetErrorState`

Get the encoding error state.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |

**LMX result type:** `QCBORError`.

```c
static QCBORError QCBOREncode_GetErrorState ( QCBOREncodeContext * pCtx )
```

**Result:** One of `QCBORError`. See return values from
QCBOREncode_Finish()

Normally encoding errors need only be handled at the end of
encoding when QCBOREncode_Finish() is called. This can be called to
get the error result before finish should there be a need to halt
encoding before QCBOREncode_Finish() is called.

**Call shape [`QCBOREncode_GetErrorState`](../document.lm2#L14030):**

```lm2
document.binary\qcbor\QCBOREncode_GetErrorState(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4364) · [LMX adapter: document.lm2:14021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14021)

Source: [qcbor_encode.h:2095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2095) · [LMX adapter: document.lm2:14021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14021) · [qcbor_encode.h:2109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2109) · [LMX adapter: document.lm2:14021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14021)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_408f897c03725f99"></a>
## `QCBOREncode_Init`

Initialize the encoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in,out] The encoder context to initialize. |
| `Storage` | `UsefulBuf` | [in] The buffer into which the encoded result will be written.  Call this once at the start of an encoding of some CBOR. Then call the many functions like QCBOREncode_AddInt64() and QCBOREncode_AddText() to add the different data items. Finally, call QCBOREncode_Finish() to get the pointer and length of the encoded result.  The primary purpose of this function is to give the pointer and length of the output buffer into which the encoded CBOR will be written. This is done with a `UsefulBuf` structure, which is just a pointer and length (it is equivalent to two parameters, one a pointer and one a length, but a little prettier).  The output buffer can be allocated any way (malloc, stack, static). It is just some memory that QCBOR writes to. The length must be the length of the allocated buffer. QCBOR will never write past that length, but might write up to that length. If the buffer is too small, encoding will go into an error state and not write anything further.  If allocating on the stack the convenience macro UsefulBuf_MAKE_STACK_UB() can be used, but its use is not required.  Since there is no reallocation or such, the output buffer must be correctly sized when passed in here. It is OK, but wasteful if it is too large. One way to pick the size is to figure out the maximum size that will ever be needed and hard code a buffer of that size.  Another way to do it is to have QCBOR calculate it for you. To do this, pass `SizeCalculateUsefulBuf` for `Storage.`  Then call all the functions to add the CBOR exactly as if encoding for real. Finally, call QCBOREncode_FinishGetSize().  Once the length is obtained, allocate a buffer of that size, call QCBOREncode_Init() again with the real buffer. Call all the add functions again and finally, QCBOREncode_Finish() to obtain the final result. This uses twice the CPU time, but that is usually not an issue.  See QCBOREncode_Finish() for how the pointer and length for the encoded CBOR is returned.  For practical purposes QCBOR can't output encoded CBOR larger than |

```c
void QCBOREncode_Init ( QCBOREncodeContext * pCtx , UsefulBuf Storage )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Init`](../document.lm2#L11146):**

```lm2
document.binary\qcbor\QCBOREncode_Init(input_pCtx input_Storage)
```

<details>
<summary>Details from the library documentation</summary>

UINT32_MAX (4GB) even on 64-bit CPUs because the internal
offsets used to track the start of an array/map are 32 bits to
reduce the size of the encoding context.

A `QCBOREncodeContext` can be reused over and over as long as
QCBOREncode_Init() is called before each use.

Public function for initialization. See qcbor/qcbor_encode.h

</details>

**C implementation:** [qcbor_encode.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-257)

Source: [qcbor_encode.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-253) · [qcbor_encode.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-430) · [LMX adapter: document.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11121) · [qcbor_encode.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-486) · [LMX adapter: document.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11121)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_c6a797e5dae0ace3"></a>
## `QCBOREncode_IsBufferNULL`

Indicate whether the output storage buffer is NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |

**LMX result type:** `int`.

```c
static int QCBOREncode_IsBufferNULL ( QCBOREncodeContext * pCtx )
```

**Result:** 1 if the output buffer is `NULL.`

As described in QCBOREncode_Init(), `Storage.ptr` may be give as `NULL`
for output size calculation. This returns 1 when that is the true, and 0 if not.

**Call shape [`QCBOREncode_IsBufferNULL`](../document.lm2#L14054):**

```lm2
document.binary\qcbor\QCBOREncode_IsBufferNULL(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4350) · [LMX adapter: document.lm2:14046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14046)

Source: [qcbor_encode.h:2066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2066) · [LMX adapter: document.lm2:14046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14046) · [qcbor_encode.h:2077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2077) · [LMX adapter: document.lm2:14046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14046)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_b0e45de2f7f5a22f"></a>
## `QCBOREncode_OpenArray`

Indicates that the next items added are in an array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the array in.  Arrays are the basic CBOR aggregate or structure type. Call this function to start or open an array. Then call the various |

```c
static void QCBOREncode_OpenArray ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArray`](../document.lm2#L14164):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArray(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_encode.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4153) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1638) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1672) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)

<a id="scenario-more_data_qcbor_array"></a>
**Write and read a CBOR array with QCBOR**

CBOR is a binary format for structured data. Encode [7, -2] into a caller-owned buffer and pass the resulting byte range to the decoder.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_qcbor.lm2"

QcborArray:
    return: int
    run:
        bytes :[32]uint8_t
        storage :document.binary\qcbor\UsefulBuf
        storage\ptr := @bytes[0]
        storage\len := 32
        encoded :document.binary\qcbor\UsefulBufC
        encoder :document.binary\qcbor\QCBOREncodeContext
        decoder :document.binary\qcbor\QCBORDecodeContext
        int64_t:
            first := 0
            second := 0
        document.binary\QCBOREncode_Init(@encoder, storage)
        document.binary\QCBOREncode_OpenArray(@encoder)
        document.binary\QCBOREncode_AddInt64(@encoder, 7)
        document.binary\QCBOREncode_AddInt64(@encoder, -2)
        document.binary\QCBOREncode_CloseArray(@encoder)
        standard.assert(document.binary\QCBOREncode_Finish(@encoder, @encoded) = storage_extra_qcbor.QCBOR_SUCCESS())
        standard.assert(encoded\len = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
        document.binary\QCBORDecode_Init(@decoder, encoded, storage_extra_qcbor.QCBOR_DECODE_MODE_NORMAL())
        document.binary\QCBORDecode_EnterArray(@decoder, 0)
        document.binary\QCBORDecode_GetInt64(@decoder, @first)
        document.binary\QCBORDecode_GetInt64(@decoder, @second)
        document.binary\QCBORDecode_ExitArray(@decoder)
        standard.assert(document.binary\QCBORDecode_Finish(@decoder) = storage_extra_qcbor.QCBOR_SUCCESS() && first = 7 && second = -2)
        standard.puts("QCBOR array: 7, -2; 3 bytes")
        return: 0
```

The canonical representation is three bytes: 82 07 21. Check both values and successful completion after leaving the array.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.lm3&lang=en&ref=main#line-1)


<a id="method-capi_2e086e284890ef6d"></a>
## `QCBOREncode_OpenArrayInMap`

Use QCBOREncode_OpenArrayInMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayInMap`](../document.lm2#L11383):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayInMap(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4166) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2516) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337) · [qcbor_encode.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2518) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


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

**Call shape [`QCBOREncode_OpenArrayInMapN`](../document.lm2#L12297):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayInMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_encode.h:4173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4173) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

Source: [qcbor_encode.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1678) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_228fb5fe1e89db6e"></a>
## `QCBOREncode_OpenArrayInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayInMapSZ`](../document.lm2#L11389):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayInMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4159) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:1675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1675) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_0c95333196e102bb"></a>
## `QCBOREncode_OpenArrayIndefiniteLength`

Indicates that the next items added are in an indefinite length array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the array in.  This is the same as QCBOREncode_OpenArray() except the array is indefinite length.  This must be closed with QCBOREncode_CloseArrayIndefiniteLength(). |

```c
static void QCBOREncode_OpenArrayIndefiniteLength ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayIndefiniteLength`](../document.lm2#L14172):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLength(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4219) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1773) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1784) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_15d20460473dbe26"></a>
## `QCBOREncode_OpenArrayIndefiniteLengthInMap`

Use QCBOREncode_OpenArrayIndefiniteLengthInMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayIndefiniteLengthInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMap`](../document.lm2#L11396):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMap(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4233) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:2524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2524) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337) · [qcbor_encode.h:2526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2526) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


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

**Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../document.lm2#L12303):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_encode.h:4240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4240) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

Source: [qcbor_encode.h:1791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1791) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_1f07b21e5bb87a3a"></a>
## `QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenArrayIndefiniteLengthInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../document.lm2#L11402):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4225) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1787) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_0b32c8334303ff3f"></a>
## `QCBOREncode_OpenBytes`

Set up to write a byte string value directly to encoded output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to add the bytes to. |
| `pPlace` | `@UsefulBuf` | [out] Pointer and length of place to write byte string value.  QCBOREncode_AddBytes() is the normal way to encode a byte string. This is for special cases and by passes some of the pointer safety.  The purpose of this is to output the bytes that make up a byte string value directly to the QCBOR output buffer so you don't need to have a copy of it in memory. This is particularly useful if the byte string is large, for example, the encrypted payload of a COSE_Encrypt message. The payload encryption algorithm can output directly to the encoded CBOR buffer, perhaps by making it the output buffer for some function (e.g. symmetric encryption) or by multiple writes.  The pointer in `pPlace` is where to start writing. Writing is just copying bytes to the location by the pointer in `pPlace.`  Writing past the length in `pPlace` will be writing off the end of the output buffer.  If there is no room in the output buffer `NULLUsefulBuf` will be returned and there is no need to call QCBOREncode_CloseBytes().  The byte string must be closed by calling QCBOREncode_CloseBytes().  Warning: this bypasses some of the usual checks provided by QCBOR against writing off the end of the encoded output buffer. |

```c
void QCBOREncode_OpenBytes ( QCBOREncodeContext * pCtx , UsefulBuf * pPlace )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenBytes`](../document.lm2#L12978):**

```lm2
document.binary\qcbor\QCBOREncode_OpenBytes(input_pCtx input_pPlace)
```

<details>
<summary>Details from the library documentation</summary>

Public function for opening a byte string. See qcbor/qcbor_encode.h

</details>

**C implementation:** [qcbor_encode.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-998)

Source: [qcbor_encode.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-994) · [qcbor_encode.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-891) · [LMX adapter: document.lm2:12960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12960) · [qcbor_encode.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-923) · [LMX adapter: document.lm2:12960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12960)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOREncode_OpenBytesInMapN`](../document.lm2#L12682):**

```lm2
document.binary\qcbor\QCBOREncode_OpenBytesInMapN(input_pCtx input_nLabel input_pPlace)
```

**Implementation in header:** [qcbor_encode.h:3082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3082) · [LMX adapter: document.lm2:12674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12674)

Source: [qcbor_encode.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-931) · [LMX adapter: document.lm2:12674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12674)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_8a360af2297c9be3"></a>
## `QCBOREncode_OpenBytesInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |
| `pPlace` | `@UsefulBuf` | Buffer view pairing a data address with its length. † |

```c
static void QCBOREncode_OpenBytesInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBuf * pPlace )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenBytesInMapSZ`](../document.lm2#L11853):**

```lm2
document.binary\qcbor\QCBOREncode_OpenBytesInMapSZ(input_pCtx input_szLabel input_pPlace)
```

**Implementation in header:** [qcbor_encode.h:3073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3073) · [LMX adapter: document.lm2:11845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11845)

Source: [qcbor_encode.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-926) · [LMX adapter: document.lm2:11845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11845)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_51161fbcc30cd078"></a>
## `QCBOREncode_OpenMap`

Indicates that the next items added are in a map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the map in.  See QCBOREncode_OpenArray() for more information, particularly error handling.  CBOR maps are an aggregate type where each item in the map consists of a label and a value. They are similar to JSON objects.  The value can be any CBOR type including another map.  The label can also be any CBOR type, but in practice they are typically, integers as this gives the most compact output. They might also be text strings which gives readability and translation to JSON.  Every `QCBOREncode_AddXxx`() call has one version that ends with |

```c
static void QCBOREncode_OpenMap ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMap`](../document.lm2#L14183):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMap(input_pCtx)
```

<details>
<summary>Details from the library documentation</summary>

InMap for adding items to maps with string labels and one that
ends with `InMapN` that is for adding with integer labels.

RFC 8949 uses the term "key" instead of "label".

If you wish to use map labels that are neither integer labels nor
text strings, then just call the QCBOREncode_AddXxx() function
explicitly to add the label. Then call it again to add the value.

See the [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html)
for a lot more information on creating maps.

</details>

**Implementation in header:** [qcbor_encode.h:4187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4187) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1708) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1740) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_869021cfab6248c7"></a>
## `QCBOREncode_OpenMapInMap`

Use QCBOREncode_OpenMapInMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapInMap`](../document.lm2#L11409):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapInMap(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4200) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:2520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2520) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337) · [qcbor_encode.h:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2522) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_OpenMapInMapN`](../document.lm2#L12309):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapInMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_encode.h:4206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4206) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

Source: [qcbor_encode.h:1746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1746) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_fca7b389d6e51444"></a>
## `QCBOREncode_OpenMapInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapInMapSZ`](../document.lm2#L11415):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapInMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4193) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1743) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_f5c16c4e87434922"></a>
## `QCBOREncode_OpenMapIndefiniteLength`

Indicates that the next items added are in an indefinite length map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context to open the map in.  This is the same as QCBOREncode_OpenMap() except the array is indefinite length.  This must be closed with QCBOREncode_CloseMapIndefiniteLength(). |

```c
static void QCBOREncode_OpenMapIndefiniteLength ( QCBOREncodeContext * pCtx )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapIndefiniteLength`](../document.lm2#L14191):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(input_pCtx)
```

<a id="worked-capi_f5c16c4e87434922"></a>
**LMX example · `QCBOREncode_OpenMapIndefiniteLength`**

Call `QCBOREncode_OpenMapIndefiniteLength` only after a settings change.

```lm2
if: settingsChanged
    document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(pCtx)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**Implementation in header:** [qcbor_encode.h:4255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4255) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

Source: [qcbor_encode.h:1807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1807) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1818) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_85f142e38ab6e7cc"></a>
## `QCBOREncode_OpenMapIndefiniteLengthInMap`

Use QCBOREncode_OpenMapIndefiniteLengthInMapSZ() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapIndefiniteLengthInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMap`](../document.lm2#L11422):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMap(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4269) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:2529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2529) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337) · [qcbor_encode.h:2531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2531) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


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

**Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMapN`](../document.lm2#L12315):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapN(input_pCtx input_nLabel)
```

**Implementation in header:** [qcbor_encode.h:4276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4276) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

Source: [qcbor_encode.h:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1825) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12273)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_aaadf5865a951636"></a>
## `QCBOREncode_OpenMapIndefiniteLengthInMapSZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `szLabel` | `const: @char` | Text label selecting the entry in a CBOR map. † |

```c
static void QCBOREncode_OpenMapIndefiniteLengthInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../document.lm2#L11428):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
```

**Implementation in header:** [qcbor_encode.h:4261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4261) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

Source: [qcbor_encode.h:1821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1821) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11337)

[Explore: How keys, hash tables and hashes help find values](../../../../html/read.html?doc=html/reading/maps-hashes.en.md&lang=en)


<a id="method-capi_af3d981c95ba879b"></a>
## `QCBOREncode_Private_AddBuffer`

Semi-private funcion used by public inline functions. See qcbor_encode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |
| `Bytes` | `UsefulBufC` | Buffer view pairing a data address with its length. † |

```c
void QCBOREncode_Private_AddBuffer ( QCBOREncodeContext * pCtx , uint8_t uMajorType , UsefulBufC Bytes )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddBuffer`](../document.lm2#L13144):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddBuffer(input_pCtx input_uMajorType input_Bytes)
```

**C implementation:** [qcbor_encode.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-622)

Source: [qcbor_encode.h:2562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2562) · [LMX adapter: document.lm2:13135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13135) · [qcbor_encode.h:2564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2564) · [LMX adapter: document.lm2:13135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13135) · [qcbor_encode.h:2562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2562) · [LMX adapter: document.lm2:13135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13135)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_c5414ce7ed5ad81c"></a>
## `QCBOREncode_Private_AddExpMantissa`

Semi-private funcion used by public inline functions. See qcbor_encode.c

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

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddExpMantissa`](../document.lm2#L13097):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddExpMantissa(input_pCtx input_uTag input_BigNumMantissa input_bBigNumIsNegative input_nMantissa input_nExponent)
```

**C implementation:** [qcbor_encode.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-710)

Source: [qcbor_encode.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2603) · [LMX adapter: document.lm2:13082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13082) · [qcbor_encode.h:2605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2605) · [LMX adapter: document.lm2:13082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13082) · [qcbor_encode.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2603) · [LMX adapter: document.lm2:13082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13082)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_a8b3ab26eaa1c3a4"></a>
## `QCBOREncode_Private_AddPreferredDouble`

Semi-private function for adding a double with preferred encoding. See qcbor_encode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] The encode context. |
| `dNum` | `const: double` | [in] The double to add.  This converts the double to a float or half-precision if it can be done without a loss of precision. See QCBOREncode_AddDouble(). |

```c
void QCBOREncode_Private_AddPreferredDouble ( QCBOREncodeContext * pMe , const double dNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddPreferredDouble`](../document.lm2#L12108):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddPreferredDouble(input_pMe input_dNum)
```

<details>
<summary>Details from the library documentation</summary>

Semi-private method to add a double using preferred encoding.

</details>

**C implementation:** [qcbor_encode.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-653)

Source: [qcbor_encode.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-643) · [qcbor_encode.h:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2569) · [LMX adapter: document.lm2:12100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12100) · [qcbor_encode.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2571) · [LMX adapter: document.lm2:12100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12100)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_26edc01e051e9057"></a>
## `QCBOREncode_Private_AddPreferredFloat`

Semi-private function for adding a float with preferred encoding. See qcbor_encode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] The encode context. |
| `fNum` | `const: float` | [in] The float to add.  This converts the float to a half-precision if it can be done without a loss of precision. See QCBOREncode_AddFloat(). |

```c
void QCBOREncode_Private_AddPreferredFloat ( QCBOREncodeContext * pMe , const float fNum )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddPreferredFloat`](../document.lm2#L12121):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddPreferredFloat(input_pMe input_fNum)
```

<details>
<summary>Details from the library documentation</summary>

Semi-private method to add a float using preferred encoding.

</details>

**C implementation:** [qcbor_encode.c:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-670)

Source: [qcbor_encode.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-660) · [qcbor_encode.h:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2574) · [LMX adapter: document.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12113) · [qcbor_encode.h:2576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2576) · [LMX adapter: document.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12113)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_1f0027d9b27dfd0a"></a>
## `QCBOREncode_Private_AddType7`

Semi-private method to add simple items and floating-point.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] The encoding context. |
| `uMinLen` | `const: uint8_t` | [in] Minimum encoding size for uNum. Usually 0. |
| `uArgument` | `const: uint64_t` | [in] The value to add.  This is used to add simple types like true and false and float-point values, both of which are type 7.  Call QCBOREncode_AddBool(), QCBOREncode_AddNULL(), QCBOREncode_AddUndef() QCBOREncode_AddDouble() instead of this.  Error handling is the same as QCBOREncode_AddInt64(). |

```c
static inline void QCBOREncode_Private_AddType7 ( QCBOREncodeContext * pMe , const uint8_t uMinLen , const uint64_t uArgument )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AddType7`](../document.lm2#L12182):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddType7(input_pMe input_uMinLen input_uArgument)
```

**Implementation in header:** [qcbor_encode.h:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2629) · [LMX adapter: document.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12170)

Source: [qcbor_encode.h:2613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2613) · [LMX adapter: document.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12170) · [qcbor_encode.h:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2629) · [LMX adapter: document.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12170)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_ba0daeeb620d8333"></a>
## `QCBOREncode_Private_AppendCBORHead`

Semi-private funcion used by public inline functions. See qcbor_encode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | Encoder context. |
| `uMajorType` | `const: uint8_t` | Major type to insert. |
| `uArgument` | `const: uint64_t` | The argument (an integer value or a length). |
| `uMinLen` | `const: uint8_t` | The minimum number of bytes for encoding the CBOR argument.  This formats the CBOR "head" and appends it to the output.  This also increments the array/map item counter in most cases. |

```c
void QCBOREncode_Private_AppendCBORHead ( QCBOREncodeContext * pMe , const uint8_t uMajorType , const uint64_t uArgument , const uint8_t uMinLen )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_AppendCBORHead`](../document.lm2#L12199):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AppendCBORHead(input_pMe input_uMajorType input_uArgument input_uMinLen)
```

<details>
<summary>Details from the library documentation</summary>

Append the CBOR head, the major type and argument

</details>

**C implementation:** [qcbor_encode.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-548)

Source: [qcbor_encode.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-535) · [qcbor_encode.h:2555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2555) · [LMX adapter: document.lm2:12187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12187) · [qcbor_encode.h:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2556) · [LMX adapter: document.lm2:12187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12187)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_6f3c03d3c34312da"></a>
## `QCBOREncode_Private_CloseMapOrArray`

Semi-private funcion used by public inline functions. See qcbor_encode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |

```c
void QCBOREncode_Private_CloseMapOrArray ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_CloseMapOrArray`](../document.lm2#L13109):**

```lm2
document.binary\qcbor\QCBOREncode_Private_CloseMapOrArray(input_pCtx input_uMajorType)
```

**C implementation:** [qcbor_encode.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-915)

Source: [qcbor_encode.h:2591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2591) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102) · [qcbor_encode.h:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2593) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102) · [qcbor_encode.h:2591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2591) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_406f978d99005a8f"></a>
## `QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`

Semi-private funcion used by public inline functions. See qcbor_encode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |

```c
void QCBOREncode_Private_CloseMapOrArrayIndefiniteLength ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../document.lm2#L13116):**

```lm2
document.binary\qcbor\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
```

**C implementation:** [qcbor_encode.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1042)

Source: [qcbor_encode.h:2597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2597) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102) · [qcbor_encode.h:2599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2599) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102) · [qcbor_encode.h:2597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2597) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_fd49c6f2eb2ab14c"></a>
## `QCBOREncode_Private_OpenMapOrArray`

Semi-private funcion used by public inline functions. See qcbor_encode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |

```c
void QCBOREncode_Private_OpenMapOrArray ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_OpenMapOrArray`](../document.lm2#L13123):**

```lm2
document.binary\qcbor\QCBOREncode_Private_OpenMapOrArray(input_pCtx input_uMajorType)
```

**C implementation:** [qcbor_encode.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-752)

Source: [qcbor_encode.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2579) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102) · [qcbor_encode.h:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2581) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102) · [qcbor_encode.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2579) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_44627be16f57cc3d"></a>
## `QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`

Semi-private funcion used by public inline functions. See qcbor_encode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | CBOR encoder context that tracks the output and nested containers. † |
| `uMajorType` | `uint8_t` | CBOR major-type code selecting the byte/string or array/map encoding operation. † |

```c
void QCBOREncode_Private_OpenMapOrArrayIndefiniteLength ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

**Native result:** `void`.

**Call shape [`QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../document.lm2#L13130):**

```lm2
document.binary\qcbor\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
```

**C implementation:** [qcbor_encode.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-797)

Source: [qcbor_encode.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2585) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102) · [qcbor_encode.h:2587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2587) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102) · [qcbor_encode.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2585) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13102)

[Explore: How sequences, trees and searches organise a collection](../../../../html/read.html?doc=html/reading/arrays-lists.en.md&lang=en)


<a id="method-capi_0c14e08a600a8956"></a>
## `QCBOREncode_RetrieveOutputStorage`

Retrieve the storage buffer passed in to QCBOREncode_Init().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |

**LMX result type:** `UsefulBuf`.

```c
static UsefulBuf QCBOREncode_RetrieveOutputStorage ( QCBOREncodeContext * pCtx )
```

**Result:** The output storage buffer passed to QCBOREncode_Init().

This doesn't give any information about how much has been encoded
or the error state. It just returns the exact `UsefulOutBuf` given
to QCBOREncode_Init().

**Call shape [`QCBOREncode_RetrieveOutputStorage`](../document.lm2#L14042):**

```lm2
document.binary\qcbor\QCBOREncode_RetrieveOutputStorage(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4357) · [LMX adapter: document.lm2:14034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14034)

Source: [qcbor_encode.h:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2080) · [LMX adapter: document.lm2:14034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14034) · [qcbor_encode.h:2092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2092) · [LMX adapter: document.lm2:14034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14034)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_5b5ac1f25193aeb2"></a>
## `QCBOREncode_SubString`

Get a substring of encoded CBOR for cryptographic hash

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |
| `uStart` | `const: size_t` | [in] The start offset of substring. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC QCBOREncode_SubString ( QCBOREncodeContext * pCtx , const size_t uStart )
```

**Result:** Pointer and length of of substring.

**Call shape [`QCBOREncode_SubString`](../document.lm2#L12148):**

```lm2
document.binary\qcbor\QCBOREncode_SubString(input_pCtx input_uStart)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [qcbor_encode.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1102)

Source: [qcbor_encode.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1098) · [qcbor_encode.h:2148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2148) · [LMX adapter: document.lm2:12139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12139) · [qcbor_encode.h:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2175) · [LMX adapter: document.lm2:12139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12139)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_2df2ef5f2c86a43a"></a>
## `QCBOREncode_Tell`

Returns current end of encoded data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] The encoding context. |

**LMX result type:** `size_t`.

```c
static size_t QCBOREncode_Tell ( QCBOREncodeContext * pCtx )
```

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

**Call shape [`QCBOREncode_Tell`](../document.lm2#L14076):**

```lm2
document.binary\qcbor\QCBOREncode_Tell(input_pCtx)
```

**Implementation in header:** [qcbor_encode.h:4385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4385) · [LMX adapter: document.lm2:14058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14058)

Source: [qcbor_encode.h:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2112) · [LMX adapter: document.lm2:14058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14058) · [qcbor_encode.h:2145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2145) · [LMX adapter: document.lm2:14058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14058)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOR_Int64ToInt16`](../document.lm2#L9005):**

```lm2
document.binary\qcbor\QCBOR_Int64ToInt16(input_src input_dest)
```

**Implementation in header:** [qcbor_decode.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1431) · [LMX adapter: document.lm2:8997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8997)

Source: [qcbor_decode.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1431) · [LMX adapter: document.lm2:8997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8997)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_546e7d5689646c22"></a>
## `QCBOR_Int64ToInt32`

Convert int64_t to smaller integers safely.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | [in] An `int64_t.` |
| `dest` | `@int32_t` | [out] A smaller sized integer to convert to. |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToInt32 ( int64_t src , int32_t * dest )
```

**Result:** 0 on success -1 if not

When decoding an integer, the CBOR decoder will return the value as
an int64_t unless the integer is in the range of `INT64_MAX` and

**Call shape [`QCBOR_Int64ToInt32`](../document.lm2#L9020):**

```lm2
document.binary\qcbor\QCBOR_Int64ToInt32(input_src input_dest)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [qcbor_decode.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1420) · [LMX adapter: document.lm2:9010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9010)

Source: [qcbor_decode.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1376) · [LMX adapter: document.lm2:9010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9010) · [qcbor_decode.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1420) · [LMX adapter: document.lm2:9010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9010)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOR_Int64ToInt8`](../document.lm2#L9033):**

```lm2
document.binary\qcbor\QCBOR_Int64ToInt8(input_src input_dest)
```

**Implementation in header:** [qcbor_decode.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1442) · [LMX adapter: document.lm2:9025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9025)

Source: [qcbor_decode.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1442) · [LMX adapter: document.lm2:9025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9025)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_234fe67188b9f63a"></a>
## `QCBOR_Int64ToUInt16`

https://github.com/laurencelundblade/QCBOR/pull/243 For backwards compatibility

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `int64_t` | Signed 64-bit integer whose range is checked before conversion to the destination integer type. † |
| `dest` | `@uint16_t` | Receives the integer converted to the narrower or unsigned destination type when the range check succeeds. † |

**LMX result type:** `int`.

```c
static inline int QCBOR_Int64ToUInt16 ( int64_t src , uint16_t * dest )
```

**Native result:** `int`.

**Call shape [`QCBOR_Int64ToUInt16`](../document.lm2#L9047):**

```lm2
document.binary\qcbor\QCBOR_Int64ToUInt16(input_src input_dest)
```

**Implementation in header:** [qcbor_decode.h:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1470) · [LMX adapter: document.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9038)

Source: [qcbor_decode.h:1463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1463) · [LMX adapter: document.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9038) · [qcbor_decode.h:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1470) · [LMX adapter: document.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9038) · [qcbor_decode.h:1463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1463) · [LMX adapter: document.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9038)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOR_Int64ToUInt32`](../document.lm2#L9060):**

```lm2
document.binary\qcbor\QCBOR_Int64ToUInt32(input_src input_dest)
```

**Implementation in header:** [qcbor_decode.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1453) · [LMX adapter: document.lm2:9052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9052)

Source: [qcbor_decode.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1453) · [LMX adapter: document.lm2:9052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9052)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOR_Int64ToUInt64`](../document.lm2#L9073):**

```lm2
document.binary\qcbor\QCBOR_Int64ToUInt64(input_src input_dest)
```

**Implementation in header:** [qcbor_decode.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1492) · [LMX adapter: document.lm2:9065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9065)

Source: [qcbor_decode.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1492) · [LMX adapter: document.lm2:9065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9065)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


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

**Call shape [`QCBOR_Int64ToUInt8`](../document.lm2#L9086):**

```lm2
document.binary\qcbor\QCBOR_Int64ToUInt8(input_src input_dest)
```

**Implementation in header:** [qcbor_decode.h:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1481) · [LMX adapter: document.lm2:9078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9078)

Source: [qcbor_decode.h:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1481) · [LMX adapter: document.lm2:9078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9078)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_dfdf32dc9e30824c"></a>
## `UsefulBufC_Unconst`

Deprecated function; use UsefulBuf_Unconst() instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UBC` | `const: UsefulBufC` | Buffer view pairing a data address with its length. † |

**LMX result type:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulBufC_Unconst ( const UsefulBufC UBC )
```

**Native result:** `UsefulBuf`.

**Call shape [`UsefulBufC_Unconst`](../document.lm2#L8778):**

```lm2
document.binary\qcbor\UsefulBufC_Unconst(input_UBC)
```

**Implementation in header:** [UsefulBuf.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-697) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8772)

Source: [UsefulBuf.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-696) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8772) · [UsefulBuf.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-697) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8772)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_4b715c57f13a7bf5"></a>
## `UsefulBufUtil_CopyDoubleToUint64`

Copy a `double` to a `uint64_t.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | [in] Double value to copy. |

**LMX result type:** `uint64_t`.

```c
static inline uint64_t UsefulBufUtil_CopyDoubleToUint64 ( double d )
```

**Result:** A `uint64_t` with the double bits.

Convenience function to avoid type punning, compiler warnings and
such. The optimizer usually reduces this to a simple assignment.  This
is a crusty corner of C.

**Call shape [`UsefulBufUtil_CopyDoubleToUint64`](../document.lm2#L8826):**

```lm2
document.binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(input_d)
```

**Implementation in header:** [UsefulBuf.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1953) · [LMX adapter: document.lm2:8818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8818)

Source: [UsefulBuf.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-728) · [LMX adapter: document.lm2:8818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8818) · [UsefulBuf.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-739) · [LMX adapter: document.lm2:8818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8818)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_e16f6e2fe5fb164a"></a>
## `UsefulBufUtil_CopyFloatToUint32`

Copy a `float` to a `uint32_t.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | [in] Float value to copy. |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t UsefulBufUtil_CopyFloatToUint32 ( float f )
```

**Result:** A `uint32_t` with the float bits.

Convenience function to avoid type punning, compiler warnings and
such. The optimizer usually reduces this to a simple assignment.  This
is a crusty corner of C.

**Call shape [`UsefulBufUtil_CopyFloatToUint32`](../document.lm2#L8839):**

```lm2
document.binary\qcbor\UsefulBufUtil_CopyFloatToUint32(input_f)
```

**Implementation in header:** [UsefulBuf.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1946) · [LMX adapter: document.lm2:8831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8831)

Source: [UsefulBuf.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-714) · [LMX adapter: document.lm2:8831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8831) · [UsefulBuf.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-725) · [LMX adapter: document.lm2:8831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8831)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_ea9a170f317f4156"></a>
## `UsefulBufUtil_CopyUint32ToFloat`

Copy a `uint32_t` to a `float.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u32` | `uint32_t` | [in] Integer value to copy. |

**LMX result type:** `float`.

```c
static inline float UsefulBufUtil_CopyUint32ToFloat ( uint32_t u32 )
```

**Result:** The value as a `float.`

Convenience function to avoid type punning, compiler warnings and
such. The optimizer usually reduces this to a simple assignment.  This
is a crusty corner of C.

**Call shape [`UsefulBufUtil_CopyUint32ToFloat`](../document.lm2#L14436):**

```lm2
document.binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(input_u32)
```

**Implementation in header:** [UsefulBuf.h:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1967) · [LMX adapter: document.lm2:14428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14428)

Source: [UsefulBuf.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-742) · [LMX adapter: document.lm2:14428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14428) · [UsefulBuf.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-753) · [LMX adapter: document.lm2:14428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14428)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_bd6d3460d6c03efb"></a>
## `UsefulBufUtil_CopyUint64ToDouble`

Copy a `uint64_t` to a `double.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u64` | `uint64_t` | [in] Integer value to copy. |

**LMX result type:** `double`.

```c
static inline double UsefulBufUtil_CopyUint64ToDouble ( uint64_t u64 )
```

**Result:** The value as a `double.`

Convenience function to avoid type punning, compiler warnings and
such. The optimizer usually reduces this to a simple assignment.  This
is a crusty corner of C.

**Call shape [`UsefulBufUtil_CopyUint64ToDouble`](../document.lm2#L14449):**

```lm2
document.binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(input_u64)
```

**Implementation in header:** [UsefulBuf.h:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1960) · [LMX adapter: document.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14441)

Source: [UsefulBuf.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-756) · [LMX adapter: document.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14441) · [UsefulBuf.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-767) · [LMX adapter: document.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14441)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_c2ae643063f79042"></a>
## `UsefulBuf_Compare`

Compare one `UsefulBufC` to another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB1` | `const: UsefulBufC` | [in] The first buffer to compare. |
| `UB2` | `const: UsefulBufC` | [in] The second buffer to compare. |

**LMX result type:** `int`.

```c
int UsefulBuf_Compare ( const UsefulBufC UB1 , const UsefulBufC UB2 )
```

**Result:** 0, positive or negative value.

Returns a negative value if `UB1` if is less than `UB2.` `UB1` is
less than `UB2` if it is shorter or the first byte that is not the
same is less.

Returns 0 if the inputs are the same.

Returns a positive value if `UB2` is less than `UB1.`

All that is of significance is that the result is positive, negative
or 0. (This doesn't return the difference between the first
non-matching byte like `memcmp`() ).

**Call shape [`UsefulBuf_Compare`](../document.lm2#L8768):**

```lm2
document.binary\qcbor\UsefulBuf_Compare(input_UB1 input_UB2)
```

<details>
<summary>Details from the library documentation</summary>

Public function -- see UsefulBuf.h

</details>

**C implementation:** [UsefulBuf.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-95)

Source: [UsefulBuf.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-92) · [UsefulBuf.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-606) · [LMX adapter: document.lm2:8756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8756) · [UsefulBuf.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-626) · [LMX adapter: document.lm2:8756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8756)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_9bccb28bb47a3268"></a>
## `UsefulBuf_Const`

Convert a non-const `UsefulBuf` to a const `UsefulBufC`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `const: UsefulBuf` | [in] The `UsefulBuf` to convert. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Const ( const UsefulBuf UB )
```

**Result:** A `UsefulBufC` struct.

**Call shape [`UsefulBuf_Const`](../document.lm2#L8801):**

```lm2
document.binary\qcbor\UsefulBuf_Const(input_UB)
```

**Implementation in header:** [UsefulBuf.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1818) · [LMX adapter: document.lm2:8794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8794)

Source: [UsefulBuf.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-405) · [LMX adapter: document.lm2:8794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8794) · [UsefulBuf.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-412) · [LMX adapter: document.lm2:8794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8794)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_c8e093749f219639"></a>
## `UsefulBuf_Copy`

Copy one `UsefulBuf` into another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Dest` | `UsefulBuf` | [in] The destination buffer to copy into. |
| `Src` | `const: UsefulBufC` | [out] The source to copy from. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Copy ( UsefulBuf Dest , const UsefulBufC Src )
```

**Result:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
on failure.

This fails if `Src.len` is greater than `Dest.len.`

Note that like `memcpy`(), the pointers are not checked and this
will crash rather than return `NULLUsefulBufC` if they are @c
NULL or invalid.

The results are undefined if `Dest` and `Src` overlap.

**Call shape [`UsefulBuf_Copy`](../document.lm2#L8906):**

```lm2
document.binary\qcbor\UsefulBuf_Copy(input_Dest input_Src)
```

**Implementation in header:** [UsefulBuf.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1851) · [LMX adapter: document.lm2:8895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8895)

Source: [UsefulBuf.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-526) · [LMX adapter: document.lm2:8895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8895) · [UsefulBuf.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-543) · [LMX adapter: document.lm2:8895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8895)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_3352a2a4d7e95321"></a>
## `UsefulBuf_CopyOffset`

Copy one `UsefulBuf` into another at an offset.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Dest` | `UsefulBuf` | [in] Destination buffer to copy into. |
| `uOffset` | `size_t` | [in] The byte offset in `Dest` at which to copy to. |
| `Src` | `const: UsefulBufC` | [in] The bytes to copy. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC UsefulBuf_CopyOffset ( UsefulBuf Dest , size_t uOffset , const UsefulBufC Src )
```

**Result:** Pointer and length of the copy or `NULLUsefulBufC`.

This fails and returns `NULLUsefulBufC` if `offset` is beyond the
size of `Dest.`

This fails and returns `NULLUsefulBufC` if the `Src` length
plus `uOffset` is greater than the length of `Dest.`

The results are undefined if `Dest` and `Src` overlap.

This assumes that there is valid data in `Dest` up to @c
uOffset. The `UsefulBufC` returned starts at the beginning of @c
Dest and goes to `Src.len` @c + `uOffset.`

**Call shape [`UsefulBuf_CopyOffset`](../document.lm2#L8944):**

```lm2
document.binary\qcbor\UsefulBuf_CopyOffset(input_Dest input_uOffset input_Src)
```

<details>
<summary>Details from the library documentation</summary>

Public function -- see UsefulBuf.h

</details>

**C implementation:** [UsefulBuf.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-76)

Source: [UsefulBuf.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-73) · [UsefulBuf.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-502) · [LMX adapter: document.lm2:8929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8929) · [UsefulBuf.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-523) · [LMX adapter: document.lm2:8929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8929)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_1f9d7b8469ffcbd8"></a>
## `UsefulBuf_CopyPtr`

Copy a pointer into a `UsefulBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Dest` | `UsefulBuf` | [in,out] The destination buffer to copy into. |
| `ptr` | `const: @` | [in] The source to copy from. |
| `uLen` | `size_t` | [in] Length of the source; amount to copy. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_CopyPtr ( UsefulBuf Dest , const void * ptr , size_t uLen )
```

**Result:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
on failure.

This fails and returns `NULLUsefulBufC` if `uLen` is greater
than `pDest`->len.

Note that like `memcpy`(), the pointers are not checked and this
will crash, rather than return 1 if they are `NULL` or invalid.

**Call shape [`UsefulBuf_CopyPtr`](../document.lm2#L8924):**

```lm2
document.binary\qcbor\UsefulBuf_CopyPtr(input_Dest input_ptr input_uLen)
```

**Implementation in header:** [UsefulBuf.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1869) · [LMX adapter: document.lm2:8911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8911)

Source: [UsefulBuf.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-558) · [LMX adapter: document.lm2:8911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8911) · [UsefulBuf.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-574) · [LMX adapter: document.lm2:8911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8911)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_23e430ef57d7f276"></a>
## `UsefulBuf_FindBytes`

Find one `UsefulBufC` in another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `BytesToSearch` | `UsefulBufC` | [in] Buffer to search through. |
| `BytesToFind` | `UsefulBufC` | [in] Buffer with bytes to be found. |

**LMX result type:** `size_t`.

```c
size_t UsefulBuf_FindBytes ( UsefulBufC BytesToSearch , UsefulBufC BytesToFind )
```

**Result:** Position of found bytes or `SIZE_MAX` if not found.

**Call shape [`UsefulBuf_FindBytes`](../document.lm2#L8697):**

```lm2
document.binary\qcbor\UsefulBuf_FindBytes(input_BytesToSearch input_BytesToFind)
```

<a id="worked-capi_23e430ef57d7f276"></a>
**LMX example · `UsefulBuf_FindBytes`**

Compare the result of `UsefulBuf_FindBytes` with a reference value `expected` of the same type.

```lm2
observed :size_t document.binary\qcbor\UsefulBuf_FindBytes(BytesToSearch BytesToFind)
matches :int (observed = expected)
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Public function -- see UsefulBuf.h

</details>

**C implementation:** [UsefulBuf.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-137)

Source: [UsefulBuf.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-134) · [UsefulBuf.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-650) · [LMX adapter: document.lm2:8689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8689) · [UsefulBuf.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-658) · [LMX adapter: document.lm2:8689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8689)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_b643648dbec04c9d"></a>
## `UsefulBuf_FromSZ`

Convert a NULL-terminated string to a `UsefulBufC`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szString` | `const: @char` | [in] The string to convert. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_FromSZ ( const char * szString )
```

**Result:** A `UsefulBufC` struct.

**Call shape [`UsefulBuf_FromSZ`](../document.lm2#L8813):**

```lm2
document.binary\qcbor\UsefulBuf_FromSZ(input_szString)
```

<details>
<summary>Details from the library documentation</summary>

UsefulBufC.ptr points to the string so its lifetime must be
maintained.

The terminating \0 (NULL) is NOT included in the length.

</details>

**Implementation in header:** [UsefulBuf.h:1842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1842) · [LMX adapter: document.lm2:8806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8806)

Source: [UsefulBuf.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-487) · [LMX adapter: document.lm2:8806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8806) · [UsefulBuf.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-499) · [LMX adapter: document.lm2:8806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8806)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_92847b32252a79db"></a>
## `UsefulBuf_Head`

Returns a truncation of a `UsefulBufC`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The buffer to get the head of. |
| `uAmount` | `size_t` | [in] The number of bytes in the head. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Head ( UsefulBufC UB , size_t uAmount )
```

**Result:** A `UsefulBufC` that is the head of UB.

**Call shape [`UsefulBuf_Head`](../document.lm2#L8867):**

```lm2
document.binary\qcbor\UsefulBuf_Head(input_UB input_uAmount)
```

**Implementation in header:** [UsefulBuf.h:1878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1878) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8858)

Source: [UsefulBuf.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-579) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8858) · [UsefulBuf.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-587) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8858)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_240580e68d9c26ab"></a>
## `UsefulBuf_IsEmpty`

Check if a `UsefulBuf` is empty or not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBuf` | [in] The `UsefulBuf` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsEmpty ( UsefulBuf UB )
```

**Result:** 1 if it is empty, 0 if not.

An "empty" `UsefulBuf` is one that has a value and can be
considered to be set, but that value is of zero length.  It is
empty when `len` is zero. It doesn't matter what the `ptr` is.

Many uses will not need to clearly distinguish a `NULL` @ref
UsefulBuf from an empty one and can have the `ptr` `NULL` and the

**Call shape [`UsefulBuf_IsEmpty`](../document.lm2#L8737):**

```lm2
document.binary\qcbor\UsefulBuf_IsEmpty(input_UB)
```

<details>
<summary>Details from the library documentation</summary>

len 0.  However if a use of `UsefulBuf` needs to make a
distinction then `ptr` should not be `NULL` when the @ref
UsefulBuf is considered empty, but not `NULL.`

</details>

**Implementation in header:** [UsefulBuf.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1794) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727)

Source: [UsefulBuf.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-355) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727) · [UsefulBuf.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-372) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_e14c215edcdfe043"></a>
## `UsefulBuf_IsEmptyC`

Check if a `UsefulBufC` is empty or not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The `UsefulBufC` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsEmptyC ( UsefulBufC UB )
```

**Result:** 1 if it is empty, 0 if not.

**Call shape [`UsefulBuf_IsEmptyC`](../document.lm2#L8708):**

```lm2
document.binary\qcbor\UsefulBuf_IsEmptyC(input_UB)
```

**Implementation in header:** [UsefulBuf.h:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1800) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701)

Source: [UsefulBuf.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-375) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701) · [UsefulBuf.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-382) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_ff1bab28f9e7be11"></a>
## `UsefulBuf_IsNULL`

Check if a `UsefulBuf` is `NULLUsefulBuf` or not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBuf` | [in] The UsefulBuf to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsNULL ( UsefulBuf UB )
```

**Result:** 1 if it is `NULLUsefulBuf`, 0 if not.

**Call shape [`UsefulBuf_IsNULL`](../document.lm2#L8744):**

```lm2
document.binary\qcbor\UsefulBuf_IsNULL(input_UB)
```

**Implementation in header:** [UsefulBuf.h:1782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1782) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727)

Source: [UsefulBuf.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-335) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727) · [UsefulBuf.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-342) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_c1c0284a609bdf33"></a>
## `UsefulBuf_IsNULLC`

Check if a `UsefulBufC` is `NULLUsefulBufC` or not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The `UsefulBufC` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsNULLC ( UsefulBufC UB )
```

**Result:** 1 if it is `NULLUsefulBufC`, 0 if not.

**Call shape [`UsefulBuf_IsNULLC`](../document.lm2#L8715):**

```lm2
document.binary\qcbor\UsefulBuf_IsNULLC(input_UB)
```

**Implementation in header:** [UsefulBuf.h:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1788) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701)

Source: [UsefulBuf.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-345) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701) · [UsefulBuf.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-352) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_d8e717f5f0a78fda"></a>
## `UsefulBuf_IsNULLOrEmpty`

Check if a `UsefulBuf` is `NULLUsefulBuf` or empty.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBuf` | [in] The `UsefulBuf` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsNULLOrEmpty ( UsefulBuf UB )
```

**Result:** 1 if it is either `NULLUsefulBuf` or empty, 0 if not.

**Call shape [`UsefulBuf_IsNULLOrEmpty`](../document.lm2#L8751):**

```lm2
document.binary\qcbor\UsefulBuf_IsNULLOrEmpty(input_UB)
```

**Implementation in header:** [UsefulBuf.h:1806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1806) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727)

Source: [UsefulBuf.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-385) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727) · [UsefulBuf.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-392) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8727)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_4958fcbcba68b184"></a>
## `UsefulBuf_IsNULLOrEmptyC`

Check if a `UsefulBufC` is `NULLUsefulBufC` or empty.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The `UsefulBufC` to check. |

**LMX result type:** `int`.

```c
static inline int UsefulBuf_IsNULLOrEmptyC ( UsefulBufC UB )
```

**Result:** 1 if it is either `NULLUsefulBufC` or empty, 0 if not.

**Call shape [`UsefulBuf_IsNULLOrEmptyC`](../document.lm2#L8722):**

```lm2
document.binary\qcbor\UsefulBuf_IsNULLOrEmptyC(input_UB)
```

**Implementation in header:** [UsefulBuf.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1812) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701)

Source: [UsefulBuf.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-395) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701) · [UsefulBuf.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-402) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8701)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_740c9239e8013182"></a>
## `UsefulBuf_IsValue`

Find first byte that is not a particular byte value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `const: UsefulBufC` | [in] The destination buffer for byte comparison. |
| `uValue` | `uint8_t` | [in] The byte value to compare to. |

**LMX result type:** `size_t`.

```c
size_t UsefulBuf_IsValue ( const UsefulBufC UB , uint8_t uValue )
```

**Result:** Offset of first byte that isn't `uValue` or

**Call shape [`UsefulBuf_IsValue`](../document.lm2#L8992):**

```lm2
document.binary\qcbor\UsefulBuf_IsValue(input_UB input_uValue)
```

<details>
<summary>Details from the library documentation</summary>

SIZE_MAX if all bytes are `uValue.`

Note that unlike most comparison functions, 0
does not indicate a successful comparison, so the
test for match is:

UsefulBuf_IsValue(...) == SIZE_MAX

If `UB` is null or empty, there is no match
and 0 is returned.

Public function -- see UsefulBuf.h

</details>

**C implementation:** [UsefulBuf.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-113)

Source: [UsefulBuf.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-110) · [UsefulBuf.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-629) · [LMX adapter: document.lm2:8983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8983) · [UsefulBuf.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-647) · [LMX adapter: document.lm2:8983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8983)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_76db48a509829d46"></a>
## `UsefulBuf_OffsetToPointer`

Convert an offset to a pointer with bounds checking.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] A UsefulBuf. |
| `uOffset` | `size_t` | [in] Offset in `pUInBuf.` |

**LMX result type:** `const: @`.

```c
static inline const void * UsefulBuf_OffsetToPointer ( UsefulBufC UB , size_t uOffset )
```

**Result:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

**Call shape [`UsefulBuf_OffsetToPointer`](../document.lm2#L8890):**

```lm2
document.binary\qcbor\UsefulBuf_OffsetToPointer(input_UB input_uOffset)
```

**Implementation in header:** [UsefulBuf.h:1933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1933) · [LMX adapter: document.lm2:8881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8881)

Source: [UsefulBuf.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-672) · [LMX adapter: document.lm2:8881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8881) · [UsefulBuf.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-680) · [LMX adapter: document.lm2:8881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8881)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_725fdb1a84fd8a09"></a>
## `UsefulBuf_PointerToOffset`

Convert a pointer to an offset with bounds checking.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] A UsefulBuf. |
| `p` | `const: @` | [in] Pointer to convert to offset. |

**LMX result type:** `size_t`.

```c
static inline size_t UsefulBuf_PointerToOffset ( UsefulBufC UB , const void * p )
```

**Result:** SIZE_MAX if `p` is out of range, the byte offset if not.

**Call shape [`UsefulBuf_PointerToOffset`](../document.lm2#L8853):**

```lm2
document.binary\qcbor\UsefulBuf_PointerToOffset(input_UB input_p)
```

**Implementation in header:** [UsefulBuf.h:1910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1910) · [LMX adapter: document.lm2:8844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8844)

Source: [UsefulBuf.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-661) · [LMX adapter: document.lm2:8844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8844) · [UsefulBuf.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-669) · [LMX adapter: document.lm2:8844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8844)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_4e760c14a9b7c179"></a>
## `UsefulBuf_Set`

Set all bytes in a `UsefulBuf` to a value, for example to 0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `UsefulBuf` | [in] The destination buffer to copy into. |
| `value` | `uint8_t` | [in] The value to set the bytes to.  Note that like `memset`(), the pointer in `pDest` is not checked and this will crash if `NULL` or invalid. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Set ( UsefulBuf pDest , uint8_t value )
```

**Native result:** `UsefulBufC`.

**Call shape [`UsefulBuf_Set`](../document.lm2#L8958):**

```lm2
document.binary\qcbor\UsefulBuf_Set(input_pDest input_value)
```

**Implementation in header:** [UsefulBuf.h:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1857) · [LMX adapter: document.lm2:8949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8949)

Source: [UsefulBuf.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-546) · [LMX adapter: document.lm2:8949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8949) · [UsefulBuf.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-555) · [LMX adapter: document.lm2:8949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8949)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_bd2e1d39eaa3fdf9"></a>
## `UsefulBuf_Tail`

Returns bytes from the end of a `UsefulBufC`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UB` | `UsefulBufC` | [in] The buffer to get the tail of. |
| `uAmount` | `size_t` | [in] The offset from the start where the tail is to begin. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Tail ( UsefulBufC UB , size_t uAmount )
```

**Result:** A `UsefulBufC` that is the tail of `UB` or `NULLUsefulBufC`
if `uAmount` is greater than the length of the `UsefulBufC`.

If `UB.ptr` is `NULL`, but `UB.len` is not zero, then the result will
be a `UsefulBufC` with a `NULL` `ptr` and `len` with the length
of the tail.

**Call shape [`UsefulBuf_Tail`](../document.lm2#L8877):**

```lm2
document.binary\qcbor\UsefulBuf_Tail(input_UB input_uAmount)
```

**Implementation in header:** [UsefulBuf.h:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1892) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8858)

Source: [UsefulBuf.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-590) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8858) · [UsefulBuf.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-603) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8858)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_69cbcf69bbae1829"></a>
## `UsefulBuf_Unconst`

Convert a const `UsefulBufC` to a non-const `UsefulBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `UBC` | `const: UsefulBufC` | [in] The `UsefulBuf` to convert. |

**LMX result type:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulBuf_Unconst ( const UsefulBufC UBC )
```

**Result:** A non-const `UsefulBuf` struct.

Use of this is not necessary for the intended use mode of @ref
UsefulBufC and `UsefulBuf`.  In that mode, the `UsefulBuf` is
created to describe a buffer that has not had any data put in
it. Then the data is put in it.  Then a `UsefulBufC` is create
to describe the part with the data in it. This goes from non-const
to const, so this function is not needed.

If the -Wcast-qual warning is enabled, this function can be used to
avoid that warning.

**Call shape [`UsefulBuf_Unconst`](../document.lm2#L8789):**

```lm2
document.binary\qcbor\UsefulBuf_Unconst(input_UBC)
```

**Implementation in header:** [UsefulBuf.h:1827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1827) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8772)

Source: [UsefulBuf.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-415) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8772) · [UsefulBuf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-432) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8772)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_8aa3c2ed845bd439"></a>
## `UsefulInputBuf_BytesAvailable`

Check if there are unconsumed bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uLen` | `size_t` | [in] Number of bytes to check availability for. |

**LMX result type:** `int`.

```c
static int UsefulInputBuf_BytesAvailable ( UsefulInputBuf * pUInBuf , size_t uLen )
```

**Result:** 1 if `uLen` bytes are available after the cursor, and 0 if not.

**Call shape [`UsefulInputBuf_BytesAvailable`](../document.lm2#L13448):**

```lm2
document.binary\qcbor\UsefulInputBuf_BytesAvailable(input_pUInBuf input_uLen)
```

**Implementation in header:** [UsefulBuf.h:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2345) · [LMX adapter: document.lm2:13439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13439)

Source: [UsefulBuf.h:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1527) · [LMX adapter: document.lm2:13439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13439) · [UsefulBuf.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1535) · [LMX adapter: document.lm2:13439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13439)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_1ff3f3cbafe681ee"></a>
## `UsefulInputBuf_BytesUnconsumed`

Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `size_t`.

```c
static size_t UsefulInputBuf_BytesUnconsumed ( UsefulInputBuf * pUInBuf )
```

**Result:** Number of bytes unconsumed or 0 on error.

Returns 0 if the cursor is invalid or corruption of the

**Call shape [`UsefulInputBuf_BytesUnconsumed`](../document.lm2#L14257):**

```lm2
document.binary\qcbor\UsefulInputBuf_BytesUnconsumed(input_pUInBuf)
```

<a id="worked-capi_1ff3f3cbafe681ee"></a>
**LMX example · `UsefulInputBuf_BytesUnconsumed`**

Compare the result of `UsefulInputBuf_BytesUnconsumed` with a threshold of 16, including the boundary.

```lm2
measured :size_t document.binary\qcbor\UsefulInputBuf_BytesUnconsumed(pUInBuf)
atLeast16 :int (measured >= 16)
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

UsefulInputBuf structure is detected.

</details>

**Implementation in header:** [UsefulBuf.h:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2319) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250)

Source: [UsefulBuf.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1513) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250) · [UsefulBuf.h:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1524) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_1c6121a2b0dd5203"></a>
## `UsefulInputBuf_GetBufferLength`

Gets the input buffer length.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `size_t`.

```c
static inline size_t UsefulInputBuf_GetBufferLength ( UsefulInputBuf * pUInBuf )
```

**Result:** The length of the input buffer.

This returns the length of the input buffer set by
UsefulInputBuf_Init() or UsefulInputBuf_SetBufferLength().

**Call shape [`UsefulInputBuf_GetBufferLength`](../document.lm2#L14265):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetBufferLength(input_pUInBuf)
```

<a id="worked-capi_1c6121a2b0dd5203"></a>
**LMX example · `UsefulInputBuf_GetBufferLength`**

Compare the result of `UsefulInputBuf_GetBufferLength` with a threshold of 16, including the boundary.

```lm2
measured :size_t document.binary\qcbor\UsefulInputBuf_GetBufferLength(pUInBuf)
atLeast16 :int (measured >= 16)
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [UsefulBuf.h:2303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2303) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250)

Source: [UsefulBuf.h:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1729) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250) · [UsefulBuf.h:1739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1739) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_b5256344326e9b1d"></a>
## `UsefulInputBuf_GetByte`

Get a byte out of the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `uint8_t`.

```c
static inline uint8_t UsefulInputBuf_GetByte ( UsefulInputBuf * pUInBuf )
```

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

**Call shape [`UsefulInputBuf_GetByte`](../document.lm2#L14324):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetByte(input_pUInBuf)
```

**Implementation in header:** [UsefulBuf.h:2377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2377) · [LMX adapter: document.lm2:14312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14312)

Source: [UsefulBuf.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1598) · [LMX adapter: document.lm2:14312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14312) · [UsefulBuf.h:1617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1617) · [LMX adapter: document.lm2:14312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14312)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_2af1126e5036cbb9"></a>
## `UsefulInputBuf_GetBytes`

Get pointer to bytes out of the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uNum` | `size_t` | [in] Number of bytes to get. |

**LMX result type:** `const: @`.

```c
const void * UsefulInputBuf_GetBytes ( UsefulInputBuf * pUInBuf , size_t uNum )
```

**Result:** Pointer to bytes.

This consumes `uNum` bytes from the input buffer. This returns a
pointer to the start of the `uNum` bytes.

If there are not `uNum` bytes in the input buffer, `NULL` will be
returned and the error state is entered.

This advances the position cursor by `uNum` bytes.

**Call shape [`UsefulInputBuf_GetBytes`](../document.lm2#L13494):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetBytes(input_pUInBuf input_uNum)
```

<a id="worked-capi_2af1126e5036cbb9"></a>
**LMX example · `UsefulInputBuf_GetBytes`**

Save the address returned by `UsefulInputBuf_GetBytes` and check it before accessing the data.

```lm2
const: address :@ document.binary\qcbor\UsefulInputBuf_GetBytes(pUInBuf uNum)
hasAddress :int (address != 0)
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

Public function -- see UsefulBuf.h

The core of UsefulInputBuf -- consume bytes without going off end of buffer.

Code Reviewers: THIS FUNCTION DOES POINTER MATH

</details>

**C implementation:** [UsefulBuf.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-455)

Source: [UsefulBuf.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-448) · [UsefulBuf.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1560) · [LMX adapter: document.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13483) · [UsefulBuf.h:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1576) · [LMX adapter: document.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13483)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_504386a0c9c591cd"></a>
## `UsefulInputBuf_GetDouble`

Get a double out of the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `double`.

```c
static double UsefulInputBuf_GetDouble ( UsefulInputBuf * pUInBuf )
```

**Result:** The double.

See UsefulInputBuf_GetByte(). This works the same, except it
returns a double and eight bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetDouble`](../document.lm2#L14216):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetDouble(input_pUInBuf)
```

**Implementation in header:** [UsefulBuf.h:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2535) · [LMX adapter: document.lm2:14208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14208)

Source: [UsefulBuf.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1681) · [LMX adapter: document.lm2:14208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14208) · [UsefulBuf.h:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1693) · [LMX adapter: document.lm2:14208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14208)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_2d0dbd661db758ed"></a>
## `UsefulInputBuf_GetError`

Get the error status.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `int`.

```c
static int UsefulInputBuf_GetError ( UsefulInputBuf * pUInBuf )
```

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

**Call shape [`UsefulInputBuf_GetError`](../document.lm2#L14246):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetError(input_pUInBuf)
```

<details>
<summary>Details from the library documentation</summary>

NULL if the error state has been entered. (The others can't stand
in because they don't return a clearly distinct error value.)

</details>

**Implementation in header:** [UsefulBuf.h:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2544) · [LMX adapter: document.lm2:14232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14232)

Source: [UsefulBuf.h:1697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1697) · [LMX adapter: document.lm2:14232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14232) · [UsefulBuf.h:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1726) · [LMX adapter: document.lm2:14232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14232)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_1317c3095427c1ab"></a>
## `UsefulInputBuf_GetFloat`

Get a float out of the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `float`.

```c
static float UsefulInputBuf_GetFloat ( UsefulInputBuf * pUInBuf )
```

**Result:** The float.

See UsefulInputBuf_GetByte(). This works the same, except it
returns a float and four bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetFloat`](../document.lm2#L14228):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetFloat(input_pUInBuf)
```

**Implementation in header:** [UsefulBuf.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2527) · [LMX adapter: document.lm2:14220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14220)

Source: [UsefulBuf.h:1666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1666) · [LMX adapter: document.lm2:14220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14220) · [UsefulBuf.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1678) · [LMX adapter: document.lm2:14220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14220)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_eb0e3dc508d72e21"></a>
## `UsefulInputBuf_GetUint16`

Get a `uint16_t` out of the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t UsefulInputBuf_GetUint16 ( UsefulInputBuf * pUInBuf )
```

**Result:** The `uint16_t.`

See UsefulInputBuf_GetByte(). This works the same, except it returns
a `uint16_t` and two bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetUint16`](../document.lm2#L14284):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetUint16(input_pUInBuf)
```

**Implementation in header:** [UsefulBuf.h:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2389) · [LMX adapter: document.lm2:14276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14276)

Source: [UsefulBuf.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1620) · [LMX adapter: document.lm2:14276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14276) · [UsefulBuf.h:1632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1632) · [LMX adapter: document.lm2:14276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14276)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_d9ba3a0ce6356a5c"></a>
## `UsefulInputBuf_GetUint32`

Get a `uint32_t` out of the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `uint32_t`.

```c
static uint32_t UsefulInputBuf_GetUint32 ( UsefulInputBuf * pUInBuf )
```

**Result:** The `uint32_t.`

See UsefulInputBuf_GetByte(). This works the same, except it
returns a `uint32_t` and four bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetUint32`](../document.lm2#L14296):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetUint32(input_pUInBuf)
```

**Implementation in header:** [UsefulBuf.h:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2427) · [LMX adapter: document.lm2:14288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14288)

Source: [UsefulBuf.h:1635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1635) · [LMX adapter: document.lm2:14288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14288) · [UsefulBuf.h:1647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1647) · [LMX adapter: document.lm2:14288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14288)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_2df488b78cacc601"></a>
## `UsefulInputBuf_GetUint64`

Get a `uint64_t` out of the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `uint64_t`.

```c
static uint64_t UsefulInputBuf_GetUint64 ( UsefulInputBuf * pUInBuf )
```

**Result:** The uint64_t.

See UsefulInputBuf_GetByte(). This works the same, except it returns
a `uint64_t` and eight bytes are consumed.

The input bytes are interpreted in network order (big endian).

**Call shape [`UsefulInputBuf_GetUint64`](../document.lm2#L14308):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetUint64(input_pUInBuf)
```

**Implementation in header:** [UsefulBuf.h:2460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2460) · [LMX adapter: document.lm2:14300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14300)

Source: [UsefulBuf.h:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1650) · [LMX adapter: document.lm2:14300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14300) · [UsefulBuf.h:1662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1662) · [LMX adapter: document.lm2:14300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14300)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_6e946bb768439007"></a>
## `UsefulInputBuf_GetUsefulBuf`

Get `UsefulBuf` out of the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uNum` | `size_t` | [in] Number of bytes to get. |

**LMX result type:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulInputBuf_GetUsefulBuf ( UsefulInputBuf * pUInBuf , size_t uNum )
```

**Result:** A `UsefulBufC` with ptr and length of bytes consumed.

This consumes `uNum` bytes from the input buffer and returns the
pointer and length for them as a `UsefulBufC`. The length
returned will always be `uNum.` The position cursor is advanced by

**Call shape [`UsefulInputBuf_GetUsefulBuf`](../document.lm2#L13479):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetUsefulBuf(input_pUInBuf input_uNum)
```

<details>
<summary>Details from the library documentation</summary>

uNum bytes.

If there are not `uNum` bytes in the input buffer, @ref
NULLUsefulBufC will be returned and the error state is entered.

</details>

**Implementation in header:** [UsefulBuf.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2363) · [LMX adapter: document.lm2:13468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13468)

Source: [UsefulBuf.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1579) · [LMX adapter: document.lm2:13468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13468) · [UsefulBuf.h:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1595) · [LMX adapter: document.lm2:13468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13468)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_090b7ece90da8e86"></a>
## `UsefulInputBuf_Init`

Initialize the `UsefulInputBuf` structure before use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `UB` | `UsefulBufC` | [in] The data to parse. |

```c
static inline void UsefulInputBuf_Init ( UsefulInputBuf * pUInBuf , UsefulBufC UB )
```

**Native result:** `void`.

**Call shape [`UsefulInputBuf_Init`](../document.lm2#L13420):**

```lm2
document.binary\qcbor\UsefulInputBuf_Init(input_pUInBuf input_UB)
```

**Implementation in header:** [UsefulBuf.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2289) · [LMX adapter: document.lm2:13413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13413)

Source: [UsefulBuf.h:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1477) · [LMX adapter: document.lm2:13413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13413) · [UsefulBuf.h:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1483) · [LMX adapter: document.lm2:13413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13413)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_295e955ec2ea11c5"></a>
## `UsefulInputBuf_OffsetToPointer`

Convert an offset to a pointer with bounds checking.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uOffset` | `size_t` | [in] Offset in `pUInBuf.` |

**LMX result type:** `const: @`.

```c
static const void * UsefulInputBuf_OffsetToPointer ( UsefulInputBuf * pUInBuf , size_t uOffset )
```

**Result:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

**Call shape [`UsefulInputBuf_OffsetToPointer`](../document.lm2#L13507):**

```lm2
document.binary\qcbor\UsefulInputBuf_OffsetToPointer(input_pUInBuf input_uOffset)
```

**Implementation in header:** [UsefulBuf.h:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2357) · [LMX adapter: document.lm2:13498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13498)

Source: [UsefulBuf.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1549) · [LMX adapter: document.lm2:13498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13498) · [UsefulBuf.h:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1557) · [LMX adapter: document.lm2:13498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13498)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_f66f3cde0c13c06d"></a>
## `UsefulInputBuf_PointerToOffset`

Convert a pointer to an offset with bounds checking.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `p` | `const: @` | [in] Pointer to convert to offset. |

**LMX result type:** `size_t`.

```c
static size_t UsefulInputBuf_PointerToOffset ( UsefulInputBuf * pUInBuf , const void * p )
```

**Result:** SIZE_MAX if `p` is out of range, the byte offset if not.

**Call shape [`UsefulInputBuf_PointerToOffset`](../document.lm2#L13434):**

```lm2
document.binary\qcbor\UsefulInputBuf_PointerToOffset(input_pUInBuf input_p)
```

**Implementation in header:** [UsefulBuf.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2351) · [LMX adapter: document.lm2:13425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13425)

Source: [UsefulBuf.h:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1538) · [LMX adapter: document.lm2:13425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13425) · [UsefulBuf.h:1546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1546) · [LMX adapter: document.lm2:13425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13425)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_eaf8b62e34182793"></a>
## `UsefulInputBuf_RetrieveUndecodedInput`

Retrieve the undecoded input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `UsefulBufC`.

```c
static UsefulBufC UsefulInputBuf_RetrieveUndecodedInput ( UsefulInputBuf * pUInBuf )
```

**Result:** The input that was given to UsefulInputBuf_Init().

A simple convenience method, should it be useful to get the original input back.

**Call shape [`UsefulInputBuf_RetrieveUndecodedInput`](../document.lm2#L14204):**

```lm2
document.binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(input_pUInBuf)
```

**Implementation in header:** [UsefulBuf.h:2555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2555) · [LMX adapter: document.lm2:14196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14196)

Source: [UsefulBuf.h:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1767) · [LMX adapter: document.lm2:14196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14196) · [UsefulBuf.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1776) · [LMX adapter: document.lm2:14196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14196)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_7c0917e9544d7865"></a>
## `UsefulInputBuf_Seek`

Sets the current position in input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uPos` | `size_t` | [in] Position to set to.  If the position is off the end of the input buffer, the error state is entered.  Seeking to a valid position in the buffer will not reset the error state. Only re-initialization will do that. |

```c
static void UsefulInputBuf_Seek ( UsefulInputBuf * pUInBuf , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulInputBuf_Seek`](../document.lm2#L13520):**

```lm2
document.binary\qcbor\UsefulInputBuf_Seek(input_pUInBuf input_uPos)
```

**Implementation in header:** [UsefulBuf.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2309) · [LMX adapter: document.lm2:13511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13511)

Source: [UsefulBuf.h:1498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1498) · [LMX adapter: document.lm2:13511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13511) · [UsefulBuf.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1510) · [LMX adapter: document.lm2:13511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13511)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_95c7ba6872b8f74d"></a>
## `UsefulInputBuf_SetBufferLength`

Alters the input buffer length (use with caution).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |
| `uNewLen` | `size_t` | [in] The new length of the input buffer.  This alters the internal remembered length of the input buffer set when UsefulInputBuf_Init() was called.  The new length given here should always be equal to or less than the length given when UsefulInputBuf_Init() was called. Making it larger allows `UsefulInputBuf` to run off the input buffer.  The typical use is to set a length shorter than that when initialized to constrain parsing. If UsefulInputBuf_GetBufferLength() was called before this, then the original length can be restored with another call to this.  This should be used with caution. It is the only |

```c
static void UsefulInputBuf_SetBufferLength ( UsefulInputBuf * pUInBuf , size_t uNewLen )
```

**Native result:** `void`.

**Call shape [`UsefulInputBuf_SetBufferLength`](../document.lm2#L13464):**

```lm2
document.binary\qcbor\UsefulInputBuf_SetBufferLength(input_pUInBuf input_uNewLen)
```

<details>
<summary>Details from the library documentation</summary>

UsefulInputBuf method that can violate the safety of input
buffer parsing.

</details>

**Implementation in header:** [UsefulBuf.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2550) · [LMX adapter: document.lm2:13452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13452)

Source: [UsefulBuf.h:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1742) · [LMX adapter: document.lm2:13452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13452) · [UsefulBuf.h:1764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1764) · [LMX adapter: document.lm2:13452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13452)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_417b88f3c419c22d"></a>
## `UsefulInputBuf_Tell`

Returns current position in input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] Pointer to the `UsefulInputBuf`. |

**LMX result type:** `size_t`.

```c
static size_t UsefulInputBuf_Tell ( UsefulInputBuf * pUInBuf )
```

**Result:** Integer position of the cursor.

The position that the next bytes will be returned from.

**Call shape [`UsefulInputBuf_Tell`](../document.lm2#L14272):**

```lm2
document.binary\qcbor\UsefulInputBuf_Tell(input_pUInBuf)
```

**Implementation in header:** [UsefulBuf.h:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2297) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250)

Source: [UsefulBuf.h:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1486) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250) · [UsefulBuf.h:1495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1495) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_158568affc2b0550"></a>
## `UsefulOutBuf_Advance`

Advance the amount output assuming it was written by the caller.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uAmount` | `size_t` | [in] The amount to advance.  This advances the position in the output buffer by `uAmount.` This assumes that the caller has written `uAmount` to the pointer obtained with UsefulOutBuf_GetOutPlace().  Warning: this bypasses the buffer safety provided by UsefulOutBuf! |

```c
void UsefulOutBuf_Advance ( UsefulOutBuf * pUOutBuf , size_t uAmount )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_Advance`](../document.lm2#L13721):**

```lm2
document.binary\qcbor\UsefulOutBuf_Advance(input_pUOutBuf input_uAmount)
```

<details>
<summary>Details from the library documentation</summary>

Public function for advancing data length. See qcbor/UsefulBuf.h

</details>

**C implementation:** [UsefulBuf.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-329)

Source: [UsefulBuf.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-326) · [UsefulBuf.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1343) · [LMX adapter: document.lm2:13712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13712) · [UsefulBuf.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1358) · [LMX adapter: document.lm2:13712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13712)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_3547bba9b6f8d936"></a>
## `UsefulOutBuf_AppendByte`

Append a byte to the `UsefulOutBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `byte` | `uint8_t` | [in] Bytes to append.  See UsefulOutBuf_InsertByte() for details. This does the same with the insertion point at the end of the valid data. |

```c
static inline void UsefulOutBuf_AppendByte ( UsefulOutBuf * pUOutBuf , uint8_t byte )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendByte`](../document.lm2#L13838):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendByte(input_pUOutBuf input_byte)
```

**Implementation in header:** [UsefulBuf.h:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2199) · [LMX adapter: document.lm2:13830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13830)

Source: [UsefulBuf.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1161) · [LMX adapter: document.lm2:13830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13830) · [UsefulBuf.h:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1170) · [LMX adapter: document.lm2:13830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13830)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_628d1844a1850c99"></a>
## `UsefulOutBuf_AppendData`

Append bytes to the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `pBytes` | `const: @` | [in] Pointer to bytes to append. |
| `uLen` | `size_t` | [in] Length of `pBytes` to append.  See UsefulOutBuf_InsertData() for details. This does the same with the insertion point at the end of the valid data. |

```c
static inline void UsefulOutBuf_AppendData ( UsefulOutBuf * pUOutBuf , const void * pBytes , size_t uLen )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendData`](../document.lm2#L13633):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendData(input_pUOutBuf input_pBytes input_uLen)
```

**Implementation in header:** [UsefulBuf.h:2179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2179) · [LMX adapter: document.lm2:13623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13623)

Source: [UsefulBuf.h:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1136) · [LMX adapter: document.lm2:13623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13623) · [UsefulBuf.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1146) · [LMX adapter: document.lm2:13623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13623)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_43b50ed29bf0b49d"></a>
## `UsefulOutBuf_AppendDouble`

Append a `double` to the `UsefulOutBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `d` | `double` | [in] `double` to append.  See UsefulOutBuf_InsertDouble() for details. This does the same with the insertion point at the end of the valid data.  The double will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendDouble ( UsefulOutBuf * pUOutBuf , double d )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendDouble`](../document.lm2#L13662):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendDouble(input_pUOutBuf input_d)
```

**Implementation in header:** [UsefulBuf.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2234) · [LMX adapter: document.lm2:13654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13654)

Source: [UsefulBuf.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1235) · [LMX adapter: document.lm2:13654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13654) · [UsefulBuf.h:1246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1246) · [LMX adapter: document.lm2:13654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13654)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_92ff907c5b7ee3e9"></a>
## `UsefulOutBuf_AppendFloat`

Append a `float` to the `UsefulOutBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `f` | `float` | [in] `float` to append.  See UsefulOutBuf_InsertFloat() for details. This does the same with the insertion point at the end of the valid data.  The float will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendFloat ( UsefulOutBuf * pUOutBuf , float f )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendFloat`](../document.lm2#L13691):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendFloat(input_pUOutBuf input_f)
```

**Implementation in header:** [UsefulBuf.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2227) · [LMX adapter: document.lm2:13683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13683)

Source: [UsefulBuf.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1220) · [LMX adapter: document.lm2:13683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13683) · [UsefulBuf.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1231) · [LMX adapter: document.lm2:13683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13683)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_135389ac075ec40d"></a>
## `UsefulOutBuf_AppendString`

Append a NULL-terminated string to the `UsefulOutBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `szString` | `const: @char` | [in] NULL-terminated string to append. |

```c
static inline void UsefulOutBuf_AppendString ( UsefulOutBuf * pUOutBuf , const char * szString )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendString`](../document.lm2#L13588):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendString(input_pUOutBuf input_szString)
```

**Implementation in header:** [UsefulBuf.h:2188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2188) · [LMX adapter: document.lm2:13581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13581)

Source: [UsefulBuf.h:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1151) · [LMX adapter: document.lm2:13581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13581) · [UsefulBuf.h:1157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1157) · [LMX adapter: document.lm2:13581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13581)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_020a5200f25c469d"></a>
## `UsefulOutBuf_AppendUint16`

Append an integer to the `UsefulOutBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger16` | `uint16_t` | [in] Integer to append.  See UsefulOutBuf_InsertUint16() for details. This does the same with the insertion point at the end of the valid data.  The integer will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendUint16 ( UsefulOutBuf * pUOutBuf , uint16_t uInteger16 )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendUint16`](../document.lm2#L13749):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendUint16(input_pUOutBuf input_uInteger16)
```

**Implementation in header:** [UsefulBuf.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2206) · [LMX adapter: document.lm2:13740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13740)

Source: [UsefulBuf.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1174) · [LMX adapter: document.lm2:13740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13740) · [UsefulBuf.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1185) · [LMX adapter: document.lm2:13740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13740)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_a5e96707dee58d99"></a>
## `UsefulOutBuf_AppendUint32`

Append an integer to the `UsefulOutBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger32` | `uint32_t` | [in] Integer to append.  See UsefulOutBuf_InsertUint32() for details. This does the same with the insertion point at the end of the valid data.  The integer will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendUint32 ( UsefulOutBuf * pUOutBuf , uint32_t uInteger32 )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendUint32`](../document.lm2#L13779):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendUint32(input_pUOutBuf input_uInteger32)
```

**Implementation in header:** [UsefulBuf.h:2212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2212) · [LMX adapter: document.lm2:13770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13770)

Source: [UsefulBuf.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1189) · [LMX adapter: document.lm2:13770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13770) · [UsefulBuf.h:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1200) · [LMX adapter: document.lm2:13770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13770)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_43f3c6950eea39d3"></a>
## `UsefulOutBuf_AppendUint64`

Append an integer to the `UsefulOutBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger64` | `uint64_t` | [in] Integer to append.  See UsefulOutBuf_InsertUint64() for details. This does the same with the insertion point at the end of the valid data.  The integer will be appended in network byte order (big endian). |

```c
static inline void UsefulOutBuf_AppendUint64 ( UsefulOutBuf * pUOutBuf , uint64_t uInteger64 )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendUint64`](../document.lm2#L13809):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendUint64(input_pUOutBuf input_uInteger64)
```

**Implementation in header:** [UsefulBuf.h:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2219) · [LMX adapter: document.lm2:13800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13800)

Source: [UsefulBuf.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1204) · [LMX adapter: document.lm2:13800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13800) · [UsefulBuf.h:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1215) · [LMX adapter: document.lm2:13800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13800)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_878181554c338cce"></a>
## `UsefulOutBuf_AppendUsefulBuf`

Append a `UsefulBuf` into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `NewData` | `UsefulBufC` | [in] The `UsefulBuf` with the bytes to append.  See UsefulOutBuf_InsertUsefulBuf() for details. This does the same with the insertion point at the end of the valid data. |

```c
static inline void UsefulOutBuf_AppendUsefulBuf ( UsefulOutBuf * pUOutBuf , UsefulBufC NewData )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_AppendUsefulBuf`](../document.lm2#L13562):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendUsefulBuf(input_pUOutBuf input_NewData)
```

**Implementation in header:** [UsefulBuf.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2171) · [LMX adapter: document.lm2:13554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13554)

Source: [UsefulBuf.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1123) · [LMX adapter: document.lm2:13554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13554) · [UsefulBuf.h:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1132) · [LMX adapter: document.lm2:13554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13554)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_d9044b9d41ffac7d"></a>
## `UsefulOutBuf_AtStart`

Returns whether any data has been added to the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `int`.

```c
static inline int UsefulOutBuf_AtStart ( UsefulOutBuf * pUOutBuf )
```

**Result:** 1 if output position is at start, 0 if not.

**Call shape [`UsefulOutBuf_AtStart`](../document.lm2#L14372):**

```lm2
document.binary\qcbor\UsefulOutBuf_AtStart(input_pUOutBuf)
```

**Implementation in header:** [UsefulBuf.h:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1991) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

Source: [UsefulBuf.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-942) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365) · [UsefulBuf.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-949) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_d9d6ac398d215cb9"></a>
## `UsefulOutBuf_CopyOut`

Copies the valid data into a supplied buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `Dest` | `UsefulBuf` | [out] The destination buffer to copy into. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_CopyOut ( UsefulOutBuf * pUOutBuf , UsefulBuf Dest )
```

**Result:** Pointer and length of copied data or `NULLUsefulBufC`
if it will not fit in the `Dest` buffer or the error
state was entered.

This is the same as UsefulOutBuf_OutUBuf() except it copies the
data to `Dest.`

**Call shape [`UsefulOutBuf_CopyOut`](../document.lm2#L13535):**

```lm2
document.binary\qcbor\UsefulOutBuf_CopyOut(input_pUOutBuf input_Dest)
```

<details>
<summary>Details from the library documentation</summary>

Public function -- see UsefulBuf.h

Copy out the data accumulated in to the output buffer.

</details>

**C implementation:** [UsefulBuf.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-407)

Source: [UsefulBuf.c:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-402) · [UsefulBuf.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1379) · [LMX adapter: document.lm2:13525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13525) · [UsefulBuf.h:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1392) · [LMX adapter: document.lm2:13525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13525)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_3013db0c49bfb591"></a>
## `UsefulOutBuf_GetEndPosition`

Returns position of end of data in the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `size_t`.

```c
static inline size_t UsefulOutBuf_GetEndPosition ( UsefulOutBuf * pUOutBuf )
```

**Result:** position of end of data.

On a freshly initialized `UsefulOutBuf` with no data added, this
will return 0. After 10 bytes have been added, it will return 10
and so on.

Generally, there is no need to call this for most uses of @ref
UsefulOutBuf.

**Call shape [`UsefulOutBuf_GetEndPosition`](../document.lm2#L14404):**

```lm2
document.binary\qcbor\UsefulOutBuf_GetEndPosition(input_pUOutBuf)
```

**Implementation in header:** [UsefulBuf.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1985) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395)

Source: [UsefulBuf.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-925) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395) · [UsefulBuf.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-939) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_3e8da9021385465d"></a>
## `UsefulOutBuf_GetError`

Returns the current error status.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `int`.

```c
static inline int UsefulOutBuf_GetError ( UsefulOutBuf * pUOutBuf )
```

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

**Call shape [`UsefulOutBuf_GetError`](../document.lm2#L14383):**

```lm2
document.binary\qcbor\UsefulOutBuf_GetError(input_pUOutBuf)
```

**Implementation in header:** [UsefulBuf.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2242) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

Source: [UsefulBuf.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1251) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365) · [UsefulBuf.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1269) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_10d674f84e16eeaa"></a>
## `UsefulOutBuf_GetOutPlace`

Returns pointer and length of the output buffer not yet used.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulOutBuf_GetOutPlace ( UsefulOutBuf * pUOutBuf )
```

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

**Call shape [`UsefulOutBuf_GetOutPlace`](../document.lm2#L14342):**

```lm2
document.binary\qcbor\UsefulOutBuf_GetOutPlace(input_pUOutBuf)
```

**Implementation in header:** [UsefulBuf.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2266) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329)

Source: [UsefulBuf.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1314) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329) · [UsefulBuf.h:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1340) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_06369861423ea7f4"></a>
## `UsefulOutBuf_Init`

Initialize and supply the actual output buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [out] The `UsefulOutBuf` to initialize. |
| `Storage` | `UsefulBuf` | [in] Buffer to output into.  This initializes the `UsefulOutBuf` with storage, sets the current position to the beginning of the buffer and clears the error state.  See `SizeCalculateUsefulBuf` for instructions on how to initialize a `UsefulOutBuf` to calculate the size that would be output without actually outputting.  This must be called before the `UsefulOutBuf` is used. |

```c
void UsefulOutBuf_Init ( UsefulOutBuf * pUOutBuf , UsefulBuf Storage )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_Init`](../document.lm2#L13549):**

```lm2
document.binary\qcbor\UsefulOutBuf_Init(input_pUOutBuf input_Storage)
```

<details>
<summary>Details from the library documentation</summary>

Public function -- see UsefulBuf.h

Code Reviewers: THIS FUNCTION DOES POINTER MATH

</details>

**C implementation:** [UsefulBuf.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-162)

Source: [UsefulBuf.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-157) · [UsefulBuf.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-879) · [LMX adapter: document.lm2:13539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13539) · [UsefulBuf.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-895) · [LMX adapter: document.lm2:13539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13539)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_f169a66743292d86"></a>
## `UsefulOutBuf_InsertByte`

Insert a byte into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the UsefulOutBuf. |
| `byte` | `uint8_t` | [in] Bytes to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a single byte is to be inserted. |

```c
static inline void UsefulOutBuf_InsertByte ( UsefulOutBuf * pUOutBuf , uint8_t byte , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertByte`](../document.lm2#L13853):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertByte(input_pUOutBuf input_byte input_uPos)
```

**Implementation in header:** [UsefulBuf.h:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2019) · [LMX adapter: document.lm2:13843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13843)

Source: [UsefulBuf.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1021) · [LMX adapter: document.lm2:13843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13843) · [UsefulBuf.h:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1031) · [LMX adapter: document.lm2:13843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13843)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_aac6a6d14cfea7cc"></a>
## `UsefulOutBuf_InsertData`

Insert a data buffer into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `pBytes` | `const: @` | [in] Pointer to the bytes to insert |
| `uLen` | `size_t` | [in] Length of the bytes to insert |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a pointer and length is passed in rather than an |

```c
static inline void UsefulOutBuf_InsertData ( UsefulOutBuf * pUOutBuf , const void * pBytes , size_t uLen , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertData`](../document.lm2#L13649):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertData(input_pUOutBuf input_pBytes input_uLen input_uPos)
```

<details>
<summary>Details from the library documentation</summary>

UsefulBufC.

</details>

**Implementation in header:** [UsefulBuf.h:1997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1997) · [LMX adapter: document.lm2:13638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13638)

Source: [UsefulBuf.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-991) · [LMX adapter: document.lm2:13638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13638) · [UsefulBuf.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1003) · [LMX adapter: document.lm2:13638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13638)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_a9bb2aaad58365c0"></a>
## `UsefulOutBuf_InsertDouble`

Insert a `double` into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `d` | `double` | [in] `double`  to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a `double` is to be inserted.  The `double` will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertDouble ( UsefulOutBuf * pUOutBuf , double d , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertDouble`](../document.lm2#L13678):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertDouble(input_pUOutBuf input_d input_uPos)
```

**Implementation in header:** [UsefulBuf.h:2162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2162) · [LMX adapter: document.lm2:13667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13667)

Source: [UsefulBuf.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1105) · [LMX adapter: document.lm2:13667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13667) · [UsefulBuf.h:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1117) · [LMX adapter: document.lm2:13667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13667)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_6c88abef91a03ab9"></a>
## `UsefulOutBuf_InsertFloat`

Insert a `float` into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `f` | `float` | [in] `float` to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a `float` is to be inserted.  The `float` will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertFloat ( UsefulOutBuf * pUOutBuf , float f , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertFloat`](../document.lm2#L13707):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertFloat(input_pUOutBuf input_f input_uPos)
```

**Implementation in header:** [UsefulBuf.h:2154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2154) · [LMX adapter: document.lm2:13696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13696)

Source: [UsefulBuf.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1088) · [LMX adapter: document.lm2:13696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13696) · [UsefulBuf.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1100) · [LMX adapter: document.lm2:13696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13696)

[Explore: How binary, decimal and fixed-point numbers limit precision](../../../../html/read.html?doc=html/reading/floating-point.en.md&lang=en)


<a id="method-capi_2aaf62a764bd359c"></a>
## `UsefulOutBuf_InsertString`

Insert a NULL-terminated string into the UsefulOutBuf.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `szString` | `const: @char` | [in] NULL-terminated string to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert. |

```c
static inline void UsefulOutBuf_InsertString ( UsefulOutBuf * pUOutBuf , const char * szString , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertString`](../document.lm2#L13602):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertString(input_pUOutBuf input_szString input_uPos)
```

**Implementation in header:** [UsefulBuf.h:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2007) · [LMX adapter: document.lm2:13593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13593)

Source: [UsefulBuf.h:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1009) · [LMX adapter: document.lm2:13593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13593) · [UsefulBuf.h:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1016) · [LMX adapter: document.lm2:13593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13593)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_623b83dc39a1f833"></a>
## `UsefulOutBuf_InsertUint16`

Insert a 16-bit integer into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger16` | `uint16_t` | [in] Integer to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a two-byte integer is to be inserted.  The integer will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertUint16 ( UsefulOutBuf * pUOutBuf , uint16_t uInteger16 , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertUint16`](../document.lm2#L13765):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertUint16(input_pUOutBuf input_uInteger16 input_uPos)
```

**Implementation in header:** [UsefulBuf.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2027) · [LMX adapter: document.lm2:13754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13754)

Source: [UsefulBuf.h:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1036) · [LMX adapter: document.lm2:13754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13754) · [UsefulBuf.h:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1048) · [LMX adapter: document.lm2:13754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13754)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_b33894a3c4c3c0b3"></a>
## `UsefulOutBuf_InsertUint32`

Insert a 32-bit integer into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger32` | `uint32_t` | [in] Integer to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being a four-byte integer is to be inserted.  The integer will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertUint32 ( UsefulOutBuf * pUOutBuf , uint32_t uInteger32 , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertUint32`](../document.lm2#L13795):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertUint32(input_pUOutBuf input_uInteger32 input_uPos)
```

**Implementation in header:** [UsefulBuf.h:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2059) · [LMX adapter: document.lm2:13784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13784)

Source: [UsefulBuf.h:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1053) · [LMX adapter: document.lm2:13784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13784) · [UsefulBuf.h:1065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1065) · [LMX adapter: document.lm2:13784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13784)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_931f2cbf7894f92a"></a>
## `UsefulOutBuf_InsertUint64`

Insert a 64-bit integer into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uInteger64` | `uint64_t` | [in] Integer to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert.  See UsefulOutBuf_InsertUsefulBuf() for details. This is the same with the difference being an eight-byte integer is to be inserted.  The integer will be inserted in network byte order (big endian). |

```c
static inline void UsefulOutBuf_InsertUint64 ( UsefulOutBuf * pUOutBuf , uint64_t uInteger64 , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertUint64`](../document.lm2#L13825):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertUint64(input_pUOutBuf input_uInteger64 input_uPos)
```

**Implementation in header:** [UsefulBuf.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2093) · [LMX adapter: document.lm2:13814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13814)

Source: [UsefulBuf.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1070) · [LMX adapter: document.lm2:13814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13814) · [UsefulBuf.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1082) · [LMX adapter: document.lm2:13814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13814)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_a6ae11544afc013f"></a>
## `UsefulOutBuf_InsertUsefulBuf`

Inserts bytes into the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `NewData` | `UsefulBufC` | [in] The bytes to insert. |
| `uPos` | `size_t` | [in] Index in output buffer at which to insert. |

```c
void UsefulOutBuf_InsertUsefulBuf ( UsefulOutBuf * pUOutBuf , UsefulBufC NewData , size_t uPos )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_InsertUsefulBuf`](../document.lm2#L13576):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertUsefulBuf(input_pUOutBuf input_NewData input_uPos)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [UsefulBuf.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-224)

Source: [UsefulBuf.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-187) · [UsefulBuf.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-952) · [LMX adapter: document.lm2:13567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13567) · [UsefulBuf.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-986) · [LMX adapter: document.lm2:13567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13567)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_18ecc524cbac5131"></a>
## `UsefulOutBuf_IsBufferNULL`

Returns 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf` |

**LMX result type:** `int`.

```c
static inline int UsefulOutBuf_IsBufferNULL ( UsefulOutBuf * pUOutBuf )
```

**Result:** 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

Giving a `NULL` output buffer to UsefulOutBuf_Init() is used when
just calculating the length of the encoded data.

**Call shape [`UsefulOutBuf_IsBufferNULL`](../document.lm2#L14391):**

```lm2
document.binary\qcbor\UsefulOutBuf_IsBufferNULL(input_pUOutBuf)
```

**Implementation in header:** [UsefulBuf.h:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2260) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

Source: [UsefulBuf.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1301) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365) · [UsefulBuf.h:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1311) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_810db30a2202313c"></a>
## `UsefulOutBuf_OutUBuf`

Returns the resulting valid data in a UsefulOutBuf

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_OutUBuf ( UsefulOutBuf * pUOutBuf )
```

**Result:** The valid data in `UsefulOutBuf` or

**Call shape [`UsefulOutBuf_OutUBuf`](../document.lm2#L14361):**

```lm2
document.binary\qcbor\UsefulOutBuf_OutUBuf(input_pUOutBuf)
```

<details>
<summary>Details from the library documentation</summary>

NULLUsefulBufC if there was an error adding data.

The storage for the returned data is the `Storage` parameter
passed to UsefulOutBuf_Init(). See also UsefulOutBuf_CopyOut().

This can be called anytime and many times to get intermediate
results. It doesn't change the data or reset the current position,
so further data can be added.

Public function -- see UsefulBuf.h

</details>

**C implementation:** [UsefulBuf.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-387)

Source: [UsefulBuf.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-384) · [UsefulBuf.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1361) · [LMX adapter: document.lm2:14354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14354) · [UsefulBuf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1376) · [LMX adapter: document.lm2:14354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14354)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_cd1f87281ac2aeb8"></a>
## `UsefulOutBuf_Reset`

Reset a `UsefulOutBuf` for re use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`  This sets the amount of data in the output buffer to none and clears the error state.  The output buffer is still the same one and size as from the UsefulOutBuf_Init() call.  This doesn't zero the data, just resets to 0 bytes of valid data. |

```c
static inline void UsefulOutBuf_Reset ( UsefulOutBuf * pUOutBuf )
```

**Native result:** `void`.

**Call shape [`UsefulOutBuf_Reset`](../document.lm2#L14423):**

```lm2
document.binary\qcbor\UsefulOutBuf_Reset(input_pUOutBuf)
```

**Implementation in header:** [UsefulBuf.h:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1978) · [LMX adapter: document.lm2:14416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14416)

Source: [UsefulBuf.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-909) · [LMX adapter: document.lm2:14416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14416) · [UsefulBuf.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-922) · [LMX adapter: document.lm2:14416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14416)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_7a331a9f0c70b06c"></a>
## `UsefulOutBuf_RetrieveOutputStorage`

Retrieve the storage buffer passed in to UsefulOutBuf_Init().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] The encoding context. |

**LMX result type:** `UsefulBuf`.

```c
static UsefulBuf UsefulOutBuf_RetrieveOutputStorage ( UsefulOutBuf * pUOutBuf )
```

**Result:** The output storage buffer passed to UsefulOutBuf_Init().

This doesn't give any information about how much has been encoded
or the error state. It just returns the exact `UsefulOutBuf` given
to UsefulOutBuf_Init().

**Call shape [`UsefulOutBuf_RetrieveOutputStorage`](../document.lm2#L14350):**

```lm2
document.binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(input_pUOutBuf)
```

**Implementation in header:** [UsefulBuf.h:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2281) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329)

Source: [UsefulBuf.h:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1411) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329) · [UsefulBuf.h:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1422) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_6c47d7af4008f724"></a>
## `UsefulOutBuf_RoomLeft`

Returns number of bytes unused used in the output buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |

**LMX result type:** `size_t`.

```c
static inline size_t UsefulOutBuf_RoomLeft ( UsefulOutBuf * pUOutBuf )
```

**Result:** Number of unused bytes or zero.

Because of the error handling strategy and checks in
UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
this.

**Call shape [`UsefulOutBuf_RoomLeft`](../document.lm2#L14412):**

```lm2
document.binary\qcbor\UsefulOutBuf_RoomLeft(input_pUOutBuf)
```

**Implementation in header:** [UsefulBuf.h:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2248) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395)

Source: [UsefulBuf.h:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1272) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395) · [UsefulBuf.h:1283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1283) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_51f10a6b22e2793d"></a>
## `UsefulOutBuf_SubString`

Return a substring of the output data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf`. |
| `uStart` | `const: size_t` | [in] Offset of start of substring. |
| `uLen` | `const: size_t` | [in] Length of substring.  This is the same as UsefulOutBuf_OutUBuf(), but returns a substring. `NULLUsefulBufC` is returned if the requested substring is off the end of the output bytes or if in error state. |

**LMX result type:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_SubString ( UsefulOutBuf * pUOutBuf , const size_t uStart , const size_t uLen )
```

**Native result:** `UsefulBufC`.

**Call shape [`UsefulOutBuf_SubString`](../document.lm2#L13618):**

```lm2
document.binary\qcbor\UsefulOutBuf_SubString(input_pUOutBuf input_uStart input_uLen)
```

<details>
<summary>Details from the library documentation</summary>

Public function -- see UsefulBuf.h

Code Reviewers: THIS FUNCTION DOES POINTER MATH

</details>

**C implementation:** [UsefulBuf.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-422)

Source: [UsefulBuf.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-417) · [UsefulBuf.h:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1395) · [LMX adapter: document.lm2:13607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13607) · [UsefulBuf.h:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1406) · [LMX adapter: document.lm2:13607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13607)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)


<a id="method-capi_03a3139762255a69"></a>
## `UsefulOutBuf_WillItFit`

Returns 1 if some number of bytes will fit in the `UsefulOutBuf`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] Pointer to the `UsefulOutBuf` |
| `uLen` | `size_t` | [in] Number of bytes for which to check |

**LMX result type:** `int`.

```c
static inline int UsefulOutBuf_WillItFit ( UsefulOutBuf * pUOutBuf , size_t uLen )
```

**Result:** 1 if `uLen` bytes will fit, 0 if not.

Because of the error handling strategy and checks in
UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
this.

**Call shape [`UsefulOutBuf_WillItFit`](../document.lm2#L13735):**

```lm2
document.binary\qcbor\UsefulOutBuf_WillItFit(input_pUOutBuf input_uLen)
```

**Implementation in header:** [UsefulBuf.h:2254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2254) · [LMX adapter: document.lm2:13725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13725)

Source: [UsefulBuf.h:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1286) · [LMX adapter: document.lm2:13725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13725) · [UsefulBuf.h:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1298) · [LMX adapter: document.lm2:13725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13725)

[Explore: How compact binary messages carry records and arrays](../../../../html/read.html?doc=html/reading/binary-messages.en.md&lang=en)


<a id="method-capi_613a46034d7a217c"></a>
## `qcbor_err_to_str`

Get string describing an error code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uErr` | `QCBORError` | [in] The error code. |

**LMX result type:** `const: @char`.

```c
const char * qcbor_err_to_str ( QCBORError uErr )
```

**Result:** NULL-terminated string describing error or "Unidentified
error" if the error is not known.

This is not thread-safe because it uses a static buffer
for formatting, but this is only a diagnostic and the only
consequence is the wrong description.

**Call shape [`qcbor_err_to_str`](../document.lm2#L8660):**

```lm2
document.binary\qcbor\qcbor_err_to_str(input_uErr)
```

**C implementation:** [qcbor_err_to_str.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_err_to_str.c&lang=en#line-22)

Source: [qcbor_common.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_common.h&lang=en#line-570) · [LMX adapter: document.lm2:8651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8651) · [qcbor_common.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_common.h&lang=en#line-583) · [LMX adapter: document.lm2:8651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8651)

[Explore: Why a character, a byte and a visible letter have different lengths](../../../../html/read.html?doc=html/reading/unicode-text.en.md&lang=en)
