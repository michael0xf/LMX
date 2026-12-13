# knowledge_extra:libdmtx — method reference

Pinned source version: `0.7.9 snapshot`. License: BSD-2-Clause.

<a id="example"></a>
## LMX example · `dmtxVector2Mag`

The end of an image edge lies 3 pixels to the right and 4 below its start. Store both offsets in a vector.

```lm2
EdgeLength:
    const: @image\barcode\libdmtx\DmtxVector2: edge
    return: double
    run:
        return: image\barcode\libdmtx\dmtxVector2Mag(edge)
```

The edge is 5 pixels long. The magnitude combines both directions of motion.

[`dmtxVector2Mag`](#method-capi_8ce0865f63ab68ef)

## Practical examples

- [Recover data from a Data Matrix barcode](#scenario-more_data_dmtx_roundtrip)

## Function examples

[`dmtxByteListHasCapacity`](#worked-capi_be0ed761f58da80f) · [`dmtxDecodeGetProp`](#worked-capi_13f85e5700306751) · [`dmtxDistanceFromRay2`](#worked-capi_9bf6be919f125d2d) · [`dmtxEncodeGetProp`](#worked-capi_95e595b61076b3d5)

[`dmtxGetBlockDataSize`](#worked-capi_1ae0e69ff7a5d2c0) · [`dmtxImageGetProp`](#worked-capi_dbf5a3fce9eee00e) · [`dmtxMatrix3Print`](#worked-capi_a127f70923637aac) · [`dmtxRegionDestroy`](#worked-capi_447baded7695bb22)

[`dmtxTimeExceeded`](#worked-capi_349fde8f40c73756) · [`dmtxVector2Norm`](#worked-capi_9dba7c51be2d0216) · [`dmtxVersion`](#worked-capi_55b1ffb777e83f32)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_b9ab17455496c1f0"></a>
## `dmtxByteListBuild`

dmtxbytelist.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `storage` | `@DmtxByte` | Backing byte storage for the list. † |
| `capacity` | `int` | Maximum number of byte elements in the list storage. † |

**LMX result type:** `DmtxByteList`.

```c
extern DmtxByteList dmtxByteListBuild ( DmtxByte * storage , int capacity )
```

**Native result:** `DmtxByteList`.

**Call shape [`dmtxByteListBuild`](../image.lm2#L519):**

```lm2
image\barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
```

**C implementation:** [dmtxbytelist.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-21)

Source: [dmtx.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-647) · [LMX adapter: image.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-511) · [dmtx.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-648) · [LMX adapter: image.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-511) · [dmtx.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-648) · [LMX adapter: image.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-511)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:648 (libdmtx: dmtxByteListBuild)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-648) · [LMX adapter: image.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-511)


<a id="method-capi_3e15c70ff2d76e68"></a>
## `dmtxByteListClear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@DmtxByteList` | Byte-list structure containing storage, current length and capacity. † |

```c
extern void dmtxByteListClear ( DmtxByteList * list )
```

**Native result:** `void`.

**Call shape [`dmtxByteListClear`](../image.lm2#L1114):**

```lm2
image\barcode\libdmtx\dmtxByteListClear(input_list)
```

**C implementation:** [dmtxbytelist.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-56)

Source: [dmtx.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-650) · [LMX adapter: image.lm2:1110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1110) · [dmtx.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-650) · [LMX adapter: image.lm2:1110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:650 (libdmtx: dmtxByteListClear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-650) · [LMX adapter: image.lm2:1110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1110)


<a id="method-capi_1ed4ffd5c707fce5"></a>
## `dmtxByteListCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@DmtxByteList` | Destination storage for the operation result. † |
| `src` | `const: @DmtxByteList` | Source data used by the operation. † |
| `passFail` | `@DmtxPassFail` | Result location reporting whether the byte-list operation succeeded. † |

```c
extern void dmtxByteListCopy ( DmtxByteList * dst , const DmtxByteList * src , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Call shape [`dmtxByteListCopy`](../image.lm2#L506):**

```lm2
image\barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
```

**C implementation:** [dmtxbytelist.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-77)

Source: [dmtx.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-652) · [LMX adapter: image.lm2:498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-498) · [dmtx.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-652) · [LMX adapter: image.lm2:498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-498)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:652 (libdmtx: dmtxByteListCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-652) · [LMX adapter: image.lm2:498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-498)


<a id="method-capi_be0ed761f58da80f"></a>
## `dmtxByteListHasCapacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@DmtxByteList` | Byte-list structure containing storage, current length and capacity. † |

**LMX result type:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxByteListHasCapacity ( DmtxByteList * list )
```

**Native result:** `DmtxBoolean`.

**Call shape [`dmtxByteListHasCapacity`](../image.lm2#L1106):**

```lm2
image\barcode\libdmtx\dmtxByteListHasCapacity(input_list)
```

<a id="worked-capi_be0ed761f58da80f"></a>
**LMX example · `dmtxByteListHasCapacity`**

Collect the inputs of `dmtxByteListHasCapacity` in one method description.

```lm2
ReadDmtxByteListHasCapacity:
    @image\barcode\libdmtx\DmtxByteList: list
    return: image\barcode\libdmtx\DmtxBoolean
    run:
        return: image\barcode\libdmtx\dmtxByteListHasCapacity(list)
```

Calling `run` yields a `DmtxBoolean` value that another method of the same input type can receive.

**C implementation:** [dmtxbytelist.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-67)

Source: [dmtx.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-651) · [LMX adapter: image.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1101) · [dmtx.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-651) · [LMX adapter: image.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1101)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:651 (libdmtx: dmtxByteListHasCapacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-651) · [LMX adapter: image.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1101)


<a id="method-capi_3e7ebe8bdf05fd6e"></a>
## `dmtxByteListInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@DmtxByteList` | Byte-list structure containing storage, current length and capacity. † |
| `length` | `int` | Initial number of active byte elements. † |
| `value` | `DmtxByte` | Byte value inserted into or used to initialize the list. † |
| `passFail` | `@DmtxPassFail` | Result location reporting whether the byte-list operation succeeded. † |

```c
extern void dmtxByteListInit ( DmtxByteList * list , int length , DmtxByte value , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Call shape [`dmtxByteListInit`](../image.lm2#L470):**

```lm2
image\barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
```

**C implementation:** [dmtxbytelist.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-37)

Source: [dmtx.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-649) · [LMX adapter: image.lm2:460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-460) · [dmtx.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-649) · [LMX adapter: image.lm2:460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-460)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:649 (libdmtx: dmtxByteListInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-649) · [LMX adapter: image.lm2:460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-460)


<a id="method-capi_a6566c49f31763b6"></a>
## `dmtxByteListPop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@DmtxByteList` | Byte-list structure containing storage, current length and capacity. † |
| `passFail` | `@DmtxPassFail` | Result location reporting whether the byte-list operation succeeded. † |

**LMX result type:** `DmtxByte`.

```c
extern DmtxByte dmtxByteListPop ( DmtxByteList * list , DmtxPassFail * passFail )
```

**Native result:** `DmtxByte`.

**Call shape [`dmtxByteListPop`](../image.lm2#L482):**

```lm2
image\barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
```

**C implementation:** [dmtxbytelist.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-119)

Source: [dmtx.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-654) · [LMX adapter: image.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-475) · [dmtx.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-654) · [LMX adapter: image.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-475)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:654 (libdmtx: dmtxByteListPop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-654) · [LMX adapter: image.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-475)


<a id="method-capi_ae9ccc1d5c893b30"></a>
## `dmtxByteListPrint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@DmtxByteList` | Byte-list structure containing storage, current length and capacity. † |
| `prefix` | `@char` | Text prefix used when printing the byte list. † |

```c
extern void dmtxByteListPrint ( DmtxByteList * list , char * prefix )
```

**Native result:** `void`.

**Call shape [`dmtxByteListPrint`](../image.lm2#L493):**

```lm2
image\barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
```

**C implementation:** [dmtxbytelist.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-131)

Source: [dmtx.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-655) · [LMX adapter: image.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-487) · [dmtx.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-655) · [LMX adapter: image.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-487)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:655 (libdmtx: dmtxByteListPrint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-655) · [LMX adapter: image.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-487)


<a id="method-capi_92b20e13cda773b7"></a>
## `dmtxByteListPush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@DmtxByteList` | Byte-list structure containing storage, current length and capacity. † |
| `value` | `DmtxByte` | Byte value inserted into or used to initialize the list. † |
| `passFail` | `@DmtxPassFail` | Result location reporting whether the byte-list operation succeeded. † |

```c
extern void dmtxByteListPush ( DmtxByteList * list , DmtxByte value , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Call shape [`dmtxByteListPush`](../image.lm2#L455):**

```lm2
image\barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
```

**C implementation:** [dmtxbytelist.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-101)

Source: [dmtx.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-653) · [LMX adapter: image.lm2:447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-447) · [dmtx.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-653) · [LMX adapter: image.lm2:447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-447)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:653 (libdmtx: dmtxByteListPush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-653) · [LMX adapter: image.lm2:447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-447)


<a id="method-capi_a7225e271e8875c8"></a>
## `dmtxDecodeCreate`

dmtxdecode.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | Image descriptor containing the pixel buffer, dimensions and packing. † |
| `scale` | `int` | Image scale factor used by the region scanner. † |

**LMX result type:** `@DmtxDecode`.

```c
extern DmtxDecode * dmtxDecodeCreate ( DmtxImage * img , int scale )
```

**Result:** Initialized DmtxDecode struct

**Call shape [`dmtxDecodeCreate`](../image.lm2#L798):**

```lm2
image\barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
```

<details>
<summary>Details from the library documentation</summary>

Initialize decode struct with default values

</details>

**C implementation:** [dmtxdecode.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-28)

Source: [dmtxdecode.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-19) · [dmtx.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-570) · [LMX adapter: image.lm2:789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-789) · [dmtx.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-571) · [LMX adapter: image.lm2:789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-789) · [dmtx.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-571) · [LMX adapter: image.lm2:789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-789)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:571 (libdmtx: dmtxDecodeCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-571) · [LMX adapter: image.lm2:789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-789)


<a id="method-capi_237c9a7a3cd8cfe4"></a>
## `dmtxDecodeCreateDiagnostic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | @out@ |
| `totalBytes` | `@int` | @out@ |
| `headerBytes` | `@int` | Result location for the PNM diagnostic-image header length in bytes. † |
| `style` | `int` | Reserved diagnostic style parameter; the retained implementation replaces it with its fixed style. † |

**LMX result type:** `@uchar`.

```c
extern unsigned char * dmtxDecodeCreateDiagnostic ( DmtxDecode * dec , int * totalBytes , int * headerBytes , int style )
```

**Native result:** `unsigned char *`.

**Call shape [`dmtxDecodeCreateDiagnostic`](../image.lm2#L695):**

```lm2
image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
```

**C implementation:** [dmtxdecode.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-492)

Source: [dmtx.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-580) · [LMX adapter: image.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-684) · [dmtx.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-580) · [LMX adapter: image.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-684)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:580 (libdmtx: dmtxDecodeCreateDiagnostic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-580) · [LMX adapter: image.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-684)


<a id="method-capi_d1c1dbd849b3b6ff"></a>
## `dmtxDecodeDestroy`

Deinitialize decode struct

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@@DmtxDecode` | Address of the decoder handle to destroy and clear. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxDecodeDestroy ( DmtxDecode * * dec )
```

**Result:** void

**Call shape [`dmtxDecodeDestroy`](../image.lm2#L1174):**

```lm2
image\barcode\libdmtx\dmtxDecodeDestroy(input_dec)
```

**C implementation:** [dmtxdecode.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-73)

Source: [dmtxdecode.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-67) · [dmtx.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-572) · [LMX adapter: image.lm2:1167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1167) · [dmtx.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-572) · [LMX adapter: image.lm2:1167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1167)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:572 (libdmtx: dmtxDecodeDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-572) · [LMX adapter: image.lm2:1167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1167)


<a id="method-capi_34ad71dea0863802"></a>
## `dmtxDecodeGetCache`

Returns xxx

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `x` | `int` | Pixel coordinate on the x axis. † |
| `y` | `int` | Pixel coordinate on the y axis. † |

**LMX result type:** `@uchar`.

```c
extern unsigned char * dmtxDecodeGetCache ( DmtxDecode * dec , int x , int y )
```

**Result:** Scaled pixel offset

**Call shape [`dmtxDecodeGetCache`](../image.lm2#L576):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
```

**C implementation:** [dmtxdecode.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-205)

Source: [dmtxdecode.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-197) · [dmtx.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-575) · [LMX adapter: image.lm2:566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-566) · [dmtx.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-575) · [LMX adapter: image.lm2:566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-566)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:575 (libdmtx: dmtxDecodeGetCache)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-575) · [LMX adapter: image.lm2:566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-566)


<a id="method-capi_68c8e11bf2195c81"></a>
## `dmtxDecodeGetPixelValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `x` | `int` | Pixel coordinate on the x axis. † |
| `y` | `int` | Pixel coordinate on the y axis. † |
| `channel` | `int` | @out@ |
| `value` | `@int` | Result location for the selected pixel-channel value. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxDecodeGetPixelValue ( DmtxDecode * dec , int x , int y , int channel , int * value )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxDecodeGetPixelValue`](../image.lm2#L592):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
```

**C implementation:** [dmtxdecode.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-228)

Source: [dmtx.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-576) · [LMX adapter: image.lm2:581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-581) · [dmtx.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-576) · [LMX adapter: image.lm2:581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-581)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:576 (libdmtx: dmtxDecodeGetPixelValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-576) · [LMX adapter: image.lm2:581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-581)


<a id="method-capi_13f85e5700306751"></a>
## `dmtxDecodeGetProp`

Get decoding behavior property

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |

**LMX result type:** `int`.

```c
extern int dmtxDecodeGetProp ( DmtxDecode * dec , int prop )
```

**Result:** value

**Call shape [`dmtxDecodeGetProp`](../image.lm2#L533):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
```

<a id="worked-capi_13f85e5700306751"></a>
**LMX example · `dmtxDecodeGetProp`**

Compare the result of `dmtxDecodeGetProp` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\barcode\libdmtx\dmtxDecodeGetProp(dec prop)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [dmtxdecode.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-159)

Source: [dmtxdecode.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-152) · [dmtx.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-574) · [LMX adapter: image.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-524) · [dmtx.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-574) · [LMX adapter: image.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-524)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:574 (libdmtx: dmtxDecodeGetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-574) · [LMX adapter: image.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-524)


<a id="method-capi_eda68b000bd64755"></a>
## `dmtxDecodeMatrixRegion`

Convert fitted Data Matrix region into a decoded message

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `reg` | `@DmtxRegion` | Detected Data Matrix region and its geometric transforms. † |
| `fix` | `int` | Error-correction parameter forwarded to the Reed-Solomon decoder; the retained implementation does not inspect its value. † |

**LMX result type:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxDecodeMatrixRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )
```

**Result:** Decoded message

**Call shape [`dmtxDecodeMatrixRegion`](../image.lm2#L638):**

```lm2
image\barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
```

**C implementation:** [dmtxdecode.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-331)

Source: [dmtxdecode.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-323) · [dmtx.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-577) · [LMX adapter: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-626) · [dmtx.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-577) · [LMX adapter: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:577 (libdmtx: dmtxDecodeMatrixRegion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-577) · [LMX adapter: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-626)


<a id="method-capi_1773d0f0bb1828b5"></a>
## `dmtxDecodeMosaicRegion`

Convert fitted Data Mosaic region into a decoded message

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `reg` | `@DmtxRegion` | Detected Data Matrix region and its geometric transforms. † |
| `fix` | `int` | Error-correction parameter forwarded to the Reed-Solomon decoder; the retained implementation does not inspect its value. † |

**LMX result type:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxDecodeMosaicRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )
```

**Result:** Decoded message

**Call shape [`dmtxDecodeMosaicRegion`](../image.lm2#L648):**

```lm2
image\barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
```

**C implementation:** [dmtxdecode.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-428)

Source: [dmtxdecode.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-420) · [dmtx.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-579) · [LMX adapter: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-626) · [dmtx.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-579) · [LMX adapter: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:579 (libdmtx: dmtxDecodeMosaicRegion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-579) · [LMX adapter: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-626)


<a id="method-capi_50075891edf00b90"></a>
## `dmtxDecodePopulatedArray`

Ripped out a part of dmtxDecodeMatrixRegion function to this one to parse own array

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sizeIdx` | `int` | Index of the Data Matrix symbol size in the library symbol table. † |
| `msg` | `@DmtxMessage` | Message structure whose populated module array is decoded into data codewords. † |
| `fix` | `int` | Error-correction parameter forwarded to the Reed-Solomon decoder; the retained implementation does not inspect its value. † |

**LMX result type:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxDecodePopulatedArray ( int sizeIdx , DmtxMessage * msg , int fix )
```

**Result:** Decoded message (msg pointer) or NULL in case of failure.

**Call shape [`dmtxDecodePopulatedArray`](../image.lm2#L442):**

```lm2
image\barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
```

<details>
<summary>Details from the library documentation</summary>

note: You should reaffect msg with the result of this call
since a NULL result means msg gets freed and should not be used anymore.
ex: msg = dmtxDecodePopulatedArray(sizeidx, msg, fix);

</details>

**C implementation:** [dmtxdecode.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-382)

Source: [dmtxdecode.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-371) · [dmtx.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-578) · [LMX adapter: image.lm2:430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-430) · [dmtx.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-578) · [LMX adapter: image.lm2:430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-430)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:578 (libdmtx: dmtxDecodePopulatedArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-578) · [LMX adapter: image.lm2:430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-430)


<a id="method-capi_4f66f7892ad1395e"></a>
## `dmtxDecodeSetProp`

Set decoding behavior property

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |
| `value` | `int` | New value for the selected codec or image property. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxDecodeSetProp ( DmtxDecode * dec , int prop , int value )
```

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxDecodeSetProp`](../image.lm2#L548):**

```lm2
image\barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
```

**C implementation:** [dmtxdecode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-96)

Source: [dmtxdecode.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-88) · [dmtx.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-573) · [LMX adapter: image.lm2:538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-538) · [dmtx.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-573) · [LMX adapter: image.lm2:538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-538)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:573 (libdmtx: dmtxDecodeSetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-573) · [LMX adapter: image.lm2:538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-538)


<a id="method-capi_61cb6c7fffd4bddf"></a>
## `dmtxDistanceAlongRay2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `const: @DmtxRay2` | Ray defining the reference line and direction. † |
| `q` | `const: @DmtxVector2` | Point whose distance along or from the ray is measured. † |

**LMX result type:** `double`.

```c
extern double dmtxDistanceAlongRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Native result:** `double`.

**Call shape [`dmtxDistanceAlongRay2`](../image.lm2#L1034):**

```lm2
image\barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
```

**C implementation:** [dmtxvector2.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-161)

Source: [dmtx.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-620) · [LMX adapter: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1027) · [dmtx.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-620) · [LMX adapter: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1027)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:620 (libdmtx: dmtxDistanceAlongRay2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-620) · [LMX adapter: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1027)


<a id="method-capi_9bf6be919f125d2d"></a>
## `dmtxDistanceFromRay2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `const: @DmtxRay2` | Ray defining the reference line and direction. † |
| `q` | `const: @DmtxVector2` | Point whose distance along or from the ray is measured. † |

**LMX result type:** `double`.

```c
extern double dmtxDistanceFromRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Native result:** `double`.

**Call shape [`dmtxDistanceFromRay2`](../image.lm2#L1040):**

```lm2
image\barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
```

<a id="worked-capi_9bf6be919f125d2d"></a>
**LMX example · `dmtxDistanceFromRay2`**

Measure how far the result of `dmtxDistanceFromRay2` lies from `reference`.

```lm2
double:
    observed := image\barcode\libdmtx\dmtxDistanceFromRay2(r q)
    difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [dmtxvector2.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-146)

Source: [dmtx.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-619) · [LMX adapter: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1027) · [dmtx.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-619) · [LMX adapter: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1027)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:619 (libdmtx: dmtxDistanceFromRay2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-619) · [LMX adapter: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1027)


<a id="method-capi_45263ec6cfa2e18e"></a>
## `dmtxEncodeCreate`

dmtxencode.c

### Arguments

No arguments.

**LMX result type:** `@DmtxEncode`.

```c
extern DmtxEncode * dmtxEncodeCreate ( void )
```

**Result:** Initialized DmtxEncode struct

**Call shape [`dmtxEncodeCreate`](../image.lm2#L1084):**

```lm2
image\barcode\libdmtx\dmtxEncodeCreate()
```

<details>
<summary>Details from the library documentation</summary>

Initialize encode struct with default values

</details>

**C implementation:** [dmtxencode.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-29)

Source: [dmtxencode.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-24) · [dmtx.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-558) · [LMX adapter: image.lm2:1077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1077) · [dmtx.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-559) · [LMX adapter: image.lm2:1077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1077)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:559 (libdmtx: dmtxEncodeCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-559) · [LMX adapter: image.lm2:1077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1077)


<a id="method-capi_15a8f4fbedf8fb5c"></a>
## `dmtxEncodeDataMatrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@DmtxEncode` | Data Matrix encoder state and encoding settings. † |
| `n` | `int` | Number of input bytes to encode. † |
| `s` | `@uchar` | Input byte string encoded into the Data Matrix symbol. † |
| `bReaderProgramming` | `DmtxBoolean` | Whether the encoded content uses the reader-programming mode. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeDataMatrix ( DmtxEncode * enc , int n , unsigned char * s , DmtxBoolean bReaderProgramming )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxEncodeDataMatrix`](../image.lm2#L756):**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
```

Source: [dmtx.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-564) · [LMX adapter: image.lm2:745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-745) · [dmtx.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-564) · [LMX adapter: image.lm2:745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-745)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:564 (libdmtx: dmtxEncodeDataMatrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-564) · [LMX adapter: image.lm2:745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-745)

<a id="scenario-more_data_dmtx_roundtrip"></a>
**Recover data from a Data Matrix barcode**

Encode box-42 as a two-dimensional Data Matrix barcode, then locate its region in the generated image. Give the search a two-second time limit.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_libdmtx.lm2"

DmtxRoundtrip:
    return: int
    run:
        []char: input := "box-42\0"
        @image\barcode\libdmtx\DmtxEncode: encoder := image\barcode\dmtxEncodeCreate()
        Standard\assert(encoder != 0)
        Standard\assert(image\barcode\dmtxEncodeDataMatrix(encoder, 6, (cast: (@uchar) @input[0]), DmtxNative\DmtxFalse()) = DmtxNative\DmtxPass())
        @image\barcode\libdmtx\DmtxDecode: decoder := image\barcode\dmtxDecodeCreate(encoder\image, 1)
        Standard\assert(decoder != 0)
        image\barcode\libdmtx\DmtxTime: limit := image\barcode\dmtxTimeAdd(image\barcode\dmtxTimeNow(), 2000)
        @image\barcode\libdmtx\DmtxRegion: region := image\barcode\dmtxRegionFindNext(decoder, @limit)
        Standard\assert(region != 0)
        @image\barcode\libdmtx\DmtxMessage: message := image\barcode\dmtxDecodeMatrixRegion(decoder, region, DmtxNative\DmtxUndefined())
        Standard\assert(message != 0 && message\outputIdx = 6 && Standard\memcmp(message\output, @input[0], 6) = 0)
        Standard\assert(image\barcode\dmtxMessageDestroy(@message) = DmtxNative\DmtxPass())
        Standard\assert(image\barcode\dmtxRegionDestroy(@region) = DmtxNative\DmtxPass())
        Standard\assert(image\barcode\dmtxDecodeDestroy(@decoder) = DmtxNative\DmtxPass())
        Standard\assert(image\barcode\dmtxEncodeDestroy(@encoder) = DmtxNative\DmtxPass())
        Standard\puts("Data Matrix: box-42")
        return: 0
```

Decoding returns exactly the six original bytes. Release the message, region and decoder before the encoder that owns the image.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dmtx_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dmtx_roundtrip.lm3&lang=en&ref=main#line-1)


<a id="method-capi_01b5a759f523a2c6"></a>
## `dmtxEncodeDataMosaic`

Convert message into Data Mosaic image

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@DmtxEncode` | Data Matrix encoder state and encoding settings. † |
| `n` | `int` | Number of input bytes to encode. † |
| `s` | `@uchar` | Input byte string encoded into the Data Matrix symbol. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeDataMosaic ( DmtxEncode * enc , int n , unsigned char * s )
```

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxEncodeDataMosaic`](../image.lm2#L740):**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
```

<details>
<summary>Details from the library documentation</summary>

1) count how many codewords it would take to encode the whole thing
2) take ceiling N of codeword count divided by 3
3) using minimum symbol size that can accomodate N codewords:
4) create several barcodes over iterations of increasing numbers of
input codewords until you go one too far
5) if codewords remain after filling R, G, and B barcodes then go back
to 3 and try with next larger size
6) take the 3 different images you created and write out a new barcode

</details>

**C implementation:** [dmtxencode.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-282)

Source: [dmtxencode.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-263) · [dmtx.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-568) · [LMX adapter: image.lm2:729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-729) · [dmtx.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-568) · [LMX adapter: image.lm2:729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-729)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:568 (libdmtx: dmtxEncodeDataMosaic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-568) · [LMX adapter: image.lm2:729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-729)


<a id="method-capi_4aa440bacc989740"></a>
## `dmtxEncodeDestroy`

Deinitialize encode struct

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@@DmtxEncode` | Address of the encoder handle to destroy and clear. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeDestroy ( DmtxEncode * * enc )
```

**Result:** void

**Call shape [`dmtxEncodeDestroy`](../image.lm2#L1186):**

```lm2
image\barcode\libdmtx\dmtxEncodeDestroy(input_enc)
```

**C implementation:** [dmtxencode.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-67)

Source: [dmtxencode.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-61) · [dmtx.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-560) · [LMX adapter: image.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1179) · [dmtx.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-560) · [LMX adapter: image.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1179)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:560 (libdmtx: dmtxEncodeDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-560) · [LMX adapter: image.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1179)


<a id="method-capi_95e595b61076b3d5"></a>
## `dmtxEncodeGetProp`

Get encoding behavior property

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@DmtxEncode` | Data Matrix encoder state and encoding settings. † |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |

**LMX result type:** `int`.

```c
extern int dmtxEncodeGetProp ( DmtxEncode * enc , int prop )
```

**Result:** value

**Call shape [`dmtxEncodeGetProp`](../image.lm2#L709):**

```lm2
image\barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
```

<a id="worked-capi_95e595b61076b3d5"></a>
**LMX example · `dmtxEncodeGetProp`**

Compare the result of `dmtxEncodeGetProp` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\barcode\libdmtx\dmtxEncodeGetProp(enc prop)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [dmtxencode.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-144)

Source: [dmtxencode.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-137) · [dmtx.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-562) · [LMX adapter: image.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-700) · [dmtx.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-562) · [LMX adapter: image.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-700)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:562 (libdmtx: dmtxEncodeGetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-562) · [LMX adapter: image.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-700)


<a id="method-capi_488b76f6bd9ac52d"></a>
## `dmtxEncodeSetProp`

Set encoding behavior property

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@DmtxEncode` | Data Matrix encoder state and encoding settings. † |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |
| `value` | `int` | New value for the selected codec or image property. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeSetProp ( DmtxEncode * enc , int prop , int value )
```

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxEncodeSetProp`](../image.lm2#L724):**

```lm2
image\barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
```

**C implementation:** [dmtxencode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-96)

Source: [dmtxencode.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-88) · [dmtx.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-561) · [LMX adapter: image.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-714) · [dmtx.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-561) · [LMX adapter: image.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-714)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:561 (libdmtx: dmtxEncodeSetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-561) · [LMX adapter: image.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-714)


<a id="method-capi_1ae0e69ff7a5d2c0"></a>
## `dmtxGetBlockDataSize`

Retrieve data size for a specific symbol size and block number

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sizeIdx` | `int` | Symbol-size table index. † |
| `blockIdx` | `int` | Index of the interleaved data block within the symbol. † |

**LMX result type:** `int`.

```c
extern int dmtxGetBlockDataSize ( int sizeIdx , int blockIdx )
```

**Result:** Attribute value

**Call shape [`dmtxGetBlockDataSize`](../image.lm2#L296):**

```lm2
image\barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
```

<a id="worked-capi_1ae0e69ff7a5d2c0"></a>
**LMX example · `dmtxGetBlockDataSize`**

Compare the result of `dmtxGetBlockDataSize` with a threshold of 16, including the boundary.

```lm2
int:
    measured := image\barcode\libdmtx\dmtxGetBlockDataSize(sizeIdx blockIdx)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [dmtxsymbol.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-148)

Source: [dmtxsymbol.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-141) · [dmtx.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-644) · [LMX adapter: image.lm2:288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-288) · [dmtx.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-644) · [LMX adapter: image.lm2:288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-288)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:644 (libdmtx: dmtxGetBlockDataSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-644) · [LMX adapter: image.lm2:288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-288)


<a id="method-capi_331e3a548b20198f"></a>
## `dmtxGetSymbolAttribute`

Retrieve property based on symbol size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attribute` | `int` | Symbol-table attribute to retrieve. † |
| `sizeIdx` | `int` | Symbol-size table index. † |

**LMX result type:** `int`.

```c
extern int dmtxGetSymbolAttribute ( int attribute , int sizeIdx )
```

**Result:** Attribute value

**Call shape [`dmtxGetSymbolAttribute`](../image.lm2#L272):**

```lm2
image\barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
```

**C implementation:** [dmtxsymbol.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-47)

Source: [dmtxsymbol.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-40) · [dmtx.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-643) · [LMX adapter: image.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-264) · [dmtx.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-643) · [LMX adapter: image.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:643 (libdmtx: dmtxGetSymbolAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-643) · [LMX adapter: image.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-264)


<a id="method-capi_42365e4ea50f203a"></a>
## `dmtxHasReaderProgramming`

### Arguments

No arguments.

**LMX result type:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxHasReaderProgramming ( void )
```

**Native result:** `DmtxBoolean`.

**Call shape [`dmtxHasReaderProgramming`](../image.lm2#L1065):**

```lm2
image\barcode\libdmtx\dmtxHasReaderProgramming()
```

**C implementation:** [dmtx.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-95)

Source: [dmtx.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-658) · [LMX adapter: image.lm2:1060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1060)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:658 (libdmtx: dmtxHasReaderProgramming)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-658) · [LMX adapter: image.lm2:1060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1060)


<a id="method-capi_c4f56e7c95ae3a32"></a>
## `dmtxImageContainsFloat`

Test whether image contains a coordinate expressed in floating points

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | Image descriptor containing the pixel buffer, dimensions and packing. † |
| `x` | `double` | coordinate |
| `y` | `double` | coordinate |

**LMX result type:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxImageContainsFloat ( DmtxImage * img , double x , double y )
```

**Result:** DmtxTrue | DmtxFalse

**Call shape [`dmtxImageContainsFloat`](../image.lm2#L771):**

```lm2
image\barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
```

**C implementation:** [dmtximage.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-387)

Source: [dmtximage.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-379) · [dmtx.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-606) · [LMX adapter: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-761) · [dmtx.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-606) · [LMX adapter: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-761)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:606 (libdmtx: dmtxImageContainsFloat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-606) · [LMX adapter: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-761)


<a id="method-capi_d4821525b82c4228"></a>
## `dmtxImageContainsInt`

Test whether image contains a coordinate expressed in integers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | Image descriptor containing the pixel buffer, dimensions and packing. † |
| `margin` | `int` | width |
| `x` | `int` | coordinate |
| `y` | `int` | coordinate |

**LMX result type:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxImageContainsInt ( DmtxImage * img , int margin , int x , int y )
```

**Result:** DmtxTrue | DmtxFalse

**Call shape [`dmtxImageContainsInt`](../image.lm2#L855):**

```lm2
image\barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
```

**C implementation:** [dmtximage.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-368)

Source: [dmtximage.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-359) · [dmtx.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-605) · [LMX adapter: image.lm2:844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-844) · [dmtx.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-605) · [LMX adapter: image.lm2:844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-844)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:605 (libdmtx: dmtxImageContainsInt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-605) · [LMX adapter: image.lm2:844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-844)


<a id="method-capi_947bfe090bc035c0"></a>
## `dmtxImageCreate`

dmtximage.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pxl` | `@uchar` | Packed pixel storage wrapped by the image descriptor. † |
| `width` | `int` | Image width in pixels. † |
| `height` | `int` | Image height in pixels. † |
| `pack` | `int` | Pixel-packing layout selected by a DmtxPack value. † |

**LMX result type:** `@DmtxImage`.

```c
extern DmtxImage * dmtxImageCreate ( unsigned char * pxl , int width , int height , int pack )
```

**Result:** XXX

**Call shape [`dmtxImageCreate`](../image.lm2#L1056):**

```lm2
image\barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
```

<details>
<summary>Details from the library documentation</summary>

XXX

</details>

**C implementation:** [dmtximage.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-63)

Source: [dmtximage.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-57) · [dmtx.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-596) · [LMX adapter: image.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1045) · [dmtx.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-597) · [LMX adapter: image.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1045) · [dmtx.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-597) · [LMX adapter: image.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1045)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:597 (libdmtx: dmtxImageCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-597) · [LMX adapter: image.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1045)


<a id="method-capi_b4b66f24e900201d"></a>
## `dmtxImageDestroy`

Free libdmtx image memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@@DmtxImage` | pointer to img location |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageDestroy ( DmtxImage * * img )
```

**Result:** DmtxFail | DmtxPass

**Call shape [`dmtxImageDestroy`](../image.lm2#L1198):**

```lm2
image\barcode\libdmtx\dmtxImageDestroy(input_img)
```

**C implementation:** [dmtximage.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-151)

Source: [dmtximage.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-145) · [dmtx.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-598) · [LMX adapter: image.lm2:1191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1191)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:598 (libdmtx: dmtxImageDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-598) · [LMX adapter: image.lm2:1191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1191)


<a id="method-capi_a5d2a99909236144"></a>
## `dmtxImageGetByteOffset`

Returns pixel offset for image

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | Image descriptor containing the pixel buffer, dimensions and packing. † |
| `x` | `int` | coordinate |
| `y` | `int` | coordinate |

**LMX result type:** `int`.

```c
extern int dmtxImageGetByteOffset ( DmtxImage * img , int x , int y )
```

**Result:** pixel byte offset

**Call shape [`dmtxImageGetByteOffset`](../image.lm2#L839):**

```lm2
image\barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
```

**C implementation:** [dmtximage.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-255)

Source: [dmtximage.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-247) · [dmtx.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-602) · [LMX adapter: image.lm2:829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-829) · [dmtx.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-602) · [LMX adapter: image.lm2:829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-829)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:602 (libdmtx: dmtxImageGetByteOffset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-602) · [LMX adapter: image.lm2:829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-829)


<a id="method-capi_d9b8083b7747732c"></a>
## `dmtxImageGetPixelValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | Image descriptor containing the pixel buffer, dimensions and packing. † |
| `x` | `int` | Pixel coordinate on the x axis. † |
| `y` | `int` | Pixel coordinate on the y axis. † |
| `channel` | `int` | @out@ |
| `value` | `@int` | Result location for the selected pixel-channel value. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageGetPixelValue ( DmtxImage * img , int x , int y , int channel , int * value )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxImageGetPixelValue`](../image.lm2#L886):**

```lm2
image\barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
```

**C implementation:** [dmtximage.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-274)

Source: [dmtx.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-603) · [LMX adapter: image.lm2:875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-875) · [dmtx.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-603) · [LMX adapter: image.lm2:875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-875)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:603 (libdmtx: dmtxImageGetPixelValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-603) · [LMX adapter: image.lm2:875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-875)


<a id="method-capi_dbf5a3fce9eee00e"></a>
## `dmtxImageGetProp`

Get image width

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | pointer to image |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |

**LMX result type:** `int`.

```c
extern int dmtxImageGetProp ( DmtxImage * img , int prop )
```

**Result:** image width

**Call shape [`dmtxImageGetProp`](../image.lm2#L785):**

```lm2
image\barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
```

<a id="worked-capi_dbf5a3fce9eee00e"></a>
**LMX example · `dmtxImageGetProp`**

Compare the result of `dmtxImageGetProp` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\barcode\libdmtx\dmtxImageGetProp(img prop)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [dmtximage.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-216)

Source: [dmtximage.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-210) · [dmtx.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-601) · [LMX adapter: image.lm2:776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-776) · [dmtx.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-601) · [LMX adapter: image.lm2:776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-776)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:601 (libdmtx: dmtxImageGetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-601) · [LMX adapter: image.lm2:776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-776)


<a id="method-capi_9bc446ebcad97666"></a>
## `dmtxImageSetChannel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | Image descriptor containing the pixel buffer, dimensions and packing. † |
| `channelStart` | `int` | Bit offset of the color channel within a packed pixel. † |
| `bitsPerChannel` | `int` | Number of bits occupied by the color channel. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageSetChannel ( DmtxImage * img , int channelStart , int bitsPerChannel )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxImageSetChannel`](../image.lm2#L811):**

```lm2
image\barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
```

**C implementation:** [dmtximage.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-168)

Source: [dmtx.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-599) · [LMX adapter: image.lm2:803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-803) · [dmtx.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-599) · [LMX adapter: image.lm2:803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-803)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:599 (libdmtx: dmtxImageSetChannel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-599) · [LMX adapter: image.lm2:803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-803)


<a id="method-capi_f573d7f515c0e254"></a>
## `dmtxImageSetPixelValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | Image descriptor containing the pixel buffer, dimensions and packing. † |
| `x` | `int` | Pixel coordinate on the x axis. † |
| `y` | `int` | Pixel coordinate on the y axis. † |
| `channel` | `int` | Index of the pixel channel to modify. † |
| `value` | `int` | New value for the selected pixel channel. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageSetPixelValue ( DmtxImage * img , int x , int y , int channel , int value )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxImageSetPixelValue`](../image.lm2#L870):**

```lm2
image\barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
```

**C implementation:** [dmtximage.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-319)

Source: [dmtx.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-604) · [LMX adapter: image.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-860) · [dmtx.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-604) · [LMX adapter: image.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-860)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:604 (libdmtx: dmtxImageSetPixelValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-604) · [LMX adapter: image.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-860)


<a id="method-capi_4ca0dafc5897e3fe"></a>
## `dmtxImageSetProp`

Set image property

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | pointer to image |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |
| `value` | `int` | New value for the selected codec or image property. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageSetProp ( DmtxImage * img , int prop , int value )
```

**Result:** image width

**Call shape [`dmtxImageSetProp`](../image.lm2#L825):**

```lm2
image\barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
```

**C implementation:** [dmtximage.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-190)

Source: [dmtximage.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-184) · [dmtx.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-600) · [LMX adapter: image.lm2:815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-815) · [dmtx.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-600) · [LMX adapter: image.lm2:815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-815)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:600 (libdmtx: dmtxImageSetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-600) · [LMX adapter: image.lm2:815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-815)


<a id="method-capi_c03cec2705390606"></a>
## `dmtxMatrix3Copy`

dmtxmatrix3.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m0` | `DmtxMatrix3` | Copy target |
| `m1` | `DmtxMatrix3` | Copy source |

```c
extern void dmtxMatrix3Copy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

**Result:** void

**Call shape [`dmtxMatrix3Copy`](../image.lm2#L125):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
```

<details>
<summary>Details from the library documentation</summary>

Copy matrix contents

</details>

**C implementation:** [dmtxmatrix3.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-24)

Source: [dmtxmatrix3.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-17) · [dmtx.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-624) · [LMX adapter: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-118) · [dmtx.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-625) · [LMX adapter: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:625 (libdmtx: dmtxMatrix3Copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-625) · [LMX adapter: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-118)


<a id="method-capi_63649bda649e8012"></a>
## `dmtxMatrix3Identity`

Generate identity transformation matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |

```c
extern void dmtxMatrix3Identity ( DmtxMatrix3 m )
```

**Result:** void

| 1  0  0 |
m = | 0  1  0 |
| 0  0  1 |

Transform "m"
(doesn't change anything)
|\
(0,1)  x----o     +--+ \    (0,1)  x----o
|    |     |     \          |    |
|    |     |     /          |    |
+----*     +--+ /           +----*
(0,0)     (1,0)      |/     (0,0)     (1,0)

**Call shape [`dmtxMatrix3Identity`](../image.lm2#L156):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Identity(input_m)
```

**C implementation:** [dmtxmatrix3.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-49)

Source: [dmtxmatrix3.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-29) · [dmtx.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-626) · [LMX adapter: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-149)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:626 (libdmtx: dmtxMatrix3Identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-626) · [LMX adapter: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-149)


<a id="method-capi_15ca52e08d9342b7"></a>
## `dmtxMatrix3LineSkewSide`

Generate side line skew transformation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Destination matrix receiving the projective line-skew transform. † |
| `b0` | `double` | First boundary scale used to construct the projective line-skew transform. † |
| `b1` | `double` | Second boundary scale used to construct the projective line-skew transform. † |
| `sz` | `double` | Reference size used to normalize the projective line-skew transform. † |

```c
extern void dmtxMatrix3LineSkewSide ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

**Result:** void

**Call shape [`dmtxMatrix3LineSkewSide`](../image.lm2#L379):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
```

**C implementation:** [dmtxmatrix3.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-232)

Source: [dmtxmatrix3.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-223) · [dmtx.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-633) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369) · [dmtx.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-633) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:633 (libdmtx: dmtxMatrix3LineSkewSide)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-633) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369)


<a id="method-capi_f0facdc64d9636b2"></a>
## `dmtxMatrix3LineSkewSideInv`

Generate side line skew transformation (inverse)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Destination matrix receiving the projective line-skew transform. † |
| `b0` | `double` | First boundary scale used to construct the projective line-skew transform. † |
| `b1` | `double` | Second boundary scale used to construct the projective line-skew transform. † |
| `sz` | `double` | Reference size used to normalize the projective line-skew transform. † |

```c
extern void dmtxMatrix3LineSkewSideInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

**Result:** void

**Call shape [`dmtxMatrix3LineSkewSideInv`](../image.lm2#L389):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
```

**C implementation:** [dmtxmatrix3.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-251)

Source: [dmtxmatrix3.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-242) · [dmtx.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-634) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369) · [dmtx.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-634) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:634 (libdmtx: dmtxMatrix3LineSkewSideInv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-634) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369)


<a id="method-capi_d513c255d4a820c9"></a>
## `dmtxMatrix3LineSkewTop`

Generate top line skew transformation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Destination matrix receiving the projective line-skew transform. † |
| `b0` | `double` | First boundary scale used to construct the projective line-skew transform. † |
| `b1` | `double` | Second boundary scale used to construct the projective line-skew transform. † |
| `sz` | `double` | Reference size used to normalize the projective line-skew transform. † |

```c
extern void dmtxMatrix3LineSkewTop ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

**Result:** void

| b1/b0    0    (b1-b0)/(sz*b0) |
m = |   0    sz/b0         0        |
|   0      0           1        |

(sz,b1)  o
/|    Transform "m"
/ |
/  |        +--+
/   |        |  |
(0,b0)  x    |        |  |
|    |      +-+  +-+
(0,sz)  +----+       \    /    (0,sz)  x----o
|    |        \  /             |    |
|    |         \/              |    |
+----+                         +----+
(0,0)    (sz,0)                (0,0)    (sz,0)

**Call shape [`dmtxMatrix3LineSkewTop`](../image.lm2#L401):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
```

**C implementation:** [dmtxmatrix3.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-194)

Source: [dmtxmatrix3.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-167) · [dmtx.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-631) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369) · [dmtx.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-631) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:631 (libdmtx: dmtxMatrix3LineSkewTop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-631) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369)


<a id="method-capi_dfe68026b2ed4295"></a>
## `dmtxMatrix3LineSkewTopInv`

Generate top line skew transformation (inverse)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Destination matrix receiving the projective line-skew transform. † |
| `b0` | `double` | First boundary scale used to construct the projective line-skew transform. † |
| `b1` | `double` | Second boundary scale used to construct the projective line-skew transform. † |
| `sz` | `double` | Reference size used to normalize the projective line-skew transform. † |

```c
extern void dmtxMatrix3LineSkewTopInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

**Result:** void

**Call shape [`dmtxMatrix3LineSkewTopInv`](../image.lm2#L411):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
```

**C implementation:** [dmtxmatrix3.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-213)

Source: [dmtxmatrix3.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-204) · [dmtx.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-632) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369) · [dmtx.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-632) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:632 (libdmtx: dmtxMatrix3LineSkewTopInv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-632) · [LMX adapter: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-369)


<a id="method-capi_3af9503dcb229e93"></a>
## `dmtxMatrix3Multiply`

Multiply two matrices to create a third

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mOut` | `DmtxMatrix3` | Destination matrix receiving the matrix product. † |
| `m0` | `DmtxMatrix3` | First matrix operand; the in-place variant also stores the result here. † |
| `m1` | `DmtxMatrix3` | Second matrix operand. † |

```c
extern void dmtxMatrix3Multiply ( DmtxMatrix3 mOut , DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

**Result:** void

**Call shape [`dmtxMatrix3Multiply`](../image.lm2#L145):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
```

**C implementation:** [dmtxmatrix3.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-269)

Source: [dmtxmatrix3.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-261) · [dmtx.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-635) · [LMX adapter: image.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-137) · [dmtx.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-635) · [LMX adapter: image.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-137)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:635 (libdmtx: dmtxMatrix3Multiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-635) · [LMX adapter: image.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-137)


<a id="method-capi_ee11bca1f4f5cc1b"></a>
## `dmtxMatrix3MultiplyBy`

Multiply two matrices in place

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m0` | `DmtxMatrix3` | First matrix operand; the in-place variant also stores the result here. † |
| `m1` | `DmtxMatrix3` | Second matrix operand. † |

```c
extern void dmtxMatrix3MultiplyBy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

**Result:** void

**Call shape [`dmtxMatrix3MultiplyBy`](../image.lm2#L133):**

```lm2
image\barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
```

**C implementation:** [dmtxmatrix3.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-292)

Source: [dmtxmatrix3.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-285) · [dmtx.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-636) · [LMX adapter: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-118) · [dmtx.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-636) · [LMX adapter: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:636 (libdmtx: dmtxMatrix3MultiplyBy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-636) · [LMX adapter: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-118)


<a id="method-capi_a127f70923637aac"></a>
## `dmtxMatrix3Print`

Print matrix contents to STDOUT

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Matrix to print. † |

```c
extern void dmtxMatrix3Print ( DmtxMatrix3 m )
```

**Result:** void

**Call shape [`dmtxMatrix3Print`](../image.lm2#L163):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Print(input_m)
```

<a id="worked-capi_a127f70923637aac"></a>
**LMX example · `dmtxMatrix3Print`**

Count calls to `dmtxMatrix3Print` while processing the next item.

```lm2
if: hasItem
    image\barcode\libdmtx\dmtxMatrix3Print(m)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [dmtxmatrix3.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-349)

Source: [dmtxmatrix3.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-343) · [dmtx.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-639) · [LMX adapter: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-149) · [dmtx.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-639) · [LMX adapter: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-149)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:639 (libdmtx: dmtxMatrix3Print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-639) · [LMX adapter: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-149)


<a id="method-capi_75bcf077e25771d9"></a>
## `dmtxMatrix3Rotate`

Generate rotate transformation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `angle` | `double` | Rotation angle in radians. † |

```c
extern void dmtxMatrix3Rotate ( DmtxMatrix3 m , double angle )
```

**Result:** void

|  cos(a)  sin(a)  0 |
m = | -sin(a)  cos(a)  0 |
|  0       0       1 |
o
Transform "m"      /   `
___         /       `
(0,1)  x----o      |/   \       x          *  (cos(a),sin(a))
|    |      '--   |       `        /
|    |        ___/          `    /  a
+----*                        `+  - - - - - -
(0,0)     (1,0)                     (0,0)

**Call shape [`dmtxMatrix3Rotate`](../image.lm2#L322):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
```

**C implementation:** [dmtxmatrix3.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-105)

Source: [dmtxmatrix3.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-85) · [dmtx.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-628) · [LMX adapter: image.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-313) · [dmtx.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-628) · [LMX adapter: image.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-313)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:628 (libdmtx: dmtxMatrix3Rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-628) · [LMX adapter: image.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-313)


<a id="method-capi_43c2b81dd4cc312e"></a>
## `dmtxMatrix3Scale`

Generate scale transformation matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `sx` | `double` | Horizontal scale factor. † |
| `sy` | `double` | Vertical scale factor. † |

```c
extern void dmtxMatrix3Scale ( DmtxMatrix3 m , double sx , double sy )
```

**Result:** void

| sx 0  0 |
m = | 0  sy 0 |
| 0  0  1 |

Transform "m"
_____     (0,sy)  x-------o (sx,sy)
\   |             |       |
(0,1)  x----o       /   |      (0,1)  +----+  |
|    |      /  /\|             |    |  |
|    |      \ /                |    |  |
+----*       `                 +----+--*
(0,0)     (1,0)                (0,0)            (sx,0)

**Call shape [`dmtxMatrix3Scale`](../image.lm2#L350):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
```

**C implementation:** [dmtxmatrix3.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-141)

Source: [dmtxmatrix3.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-119) · [dmtx.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-629) · [LMX adapter: image.lm2:340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-340) · [dmtx.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-629) · [LMX adapter: image.lm2:340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-340)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:629 (libdmtx: dmtxMatrix3Scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-629) · [LMX adapter: image.lm2:340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-340)


<a id="method-capi_68ed74521f21ea13"></a>
## `dmtxMatrix3Shear`

Generate shear transformation matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `shx` | `double` | Horizontal shear factor. † |
| `shy` | `double` | Vertical shear factor. † |

```c
extern void dmtxMatrix3Shear ( DmtxMatrix3 m , double shx , double shy )
```

**Result:** void

| 0    shy  0 |
m = | shx  0    0 |
| 0    0    1 |

**Call shape [`dmtxMatrix3Shear`](../image.lm2#L336):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
```

**C implementation:** [dmtxmatrix3.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-160)

Source: [dmtxmatrix3.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-148) · [dmtx.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-630) · [LMX adapter: image.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-327) · [dmtx.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-630) · [LMX adapter: image.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-327)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:630 (libdmtx: dmtxMatrix3Shear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-630) · [LMX adapter: image.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-327)


<a id="method-capi_36d1c3c63166b090"></a>
## `dmtxMatrix3Translate`

Generate translate transformation matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `tx` | `double` | Horizontal translation. † |
| `ty` | `double` | Vertical translation. † |

```c
extern void dmtxMatrix3Translate ( DmtxMatrix3 m , double tx , double ty )
```

**Result:** void

| 1  0  0 |
m = | 0  1  0 |
| tx ty 1 |

Transform "m"
_____    (tx,1+ty)  x----o  (1+tx,1+ty)
\   |               |    |
(0,1)  x----o       /   |      (0,1)  +-|--+ |
|    |      /  /\|             | +----*  (1+tx,ty)
|    |      \ /                |    |
+----*       `                 +----+
(0,0)     (1,0)                (0,0)     (1,0)

**Call shape [`dmtxMatrix3Translate`](../image.lm2#L364):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
```

**C implementation:** [dmtxmatrix3.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-78)

Source: [dmtxmatrix3.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-57) · [dmtx.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-627) · [LMX adapter: image.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-354) · [dmtx.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-627) · [LMX adapter: image.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-354)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:627 (libdmtx: dmtxMatrix3Translate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-627) · [LMX adapter: image.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-354)


<a id="method-capi_74bde690f89d3b5b"></a>
## `dmtxMatrix3VMultiply`

Multiply vector and matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vOut` | `@DmtxVector2` | Vector (output) |
| `vIn` | `@DmtxVector2` | Vector (input) |
| `m` | `DmtxMatrix3` | Matrix to be multiplied |

**LMX result type:** `int`.

```c
extern int dmtxMatrix3VMultiply ( DmtxVector2 * vOut , DmtxVector2 * vIn , DmtxMatrix3 m )
```

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxMatrix3VMultiply`](../image.lm2#L942):**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
```

**C implementation:** [dmtxmatrix3.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-308)

Source: [dmtxmatrix3.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-300) · [dmtx.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-637) · [LMX adapter: image.lm2:932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-932)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:637 (libdmtx: dmtxMatrix3VMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-637) · [LMX adapter: image.lm2:932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-932)


<a id="method-capi_f8603487c9610a5b"></a>
## `dmtxMatrix3VMultiplyBy`

Multiply vector and matrix in place

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@DmtxVector2` | Vector (input and output) |
| `m` | `DmtxMatrix3` | Matrix to be multiplied |

**LMX result type:** `int`.

```c
extern int dmtxMatrix3VMultiplyBy ( DmtxVector2 * v , DmtxMatrix3 m )
```

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxMatrix3VMultiplyBy`](../image.lm2#L915):**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
```

**C implementation:** [dmtxmatrix3.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-332)

Source: [dmtxmatrix3.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-325) · [dmtx.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-638) · [LMX adapter: image.lm2:906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-906)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:638 (libdmtx: dmtxMatrix3VMultiplyBy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-638) · [LMX adapter: image.lm2:906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-906)


<a id="method-capi_c93e7f2e99869a44"></a>
## `dmtxMessageCreate`

dmtxmessage.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sizeIdx` | `int` | Index of the Data Matrix symbol size in the library symbol table. † |
| `symbolFormat` | `int` | DmtxFormatMatrix \| DmtxFormatMosaic |

**LMX result type:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxMessageCreate ( int sizeIdx , int symbolFormat )
```

**Result:** Address of allocated memory

**Call shape [`dmtxMessageCreate`](../image.lm2#L308):**

```lm2
image\barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
```

<details>
<summary>Details from the library documentation</summary>

Allocate memory for message

</details>

**C implementation:** [dmtxmessage.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-24)

Source: [dmtxmessage.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-17) · [dmtx.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-592) · [LMX adapter: image.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-300) · [dmtx.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-593) · [LMX adapter: image.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-300) · [dmtx.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-593) · [LMX adapter: image.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-300)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:593 (libdmtx: dmtxMessageCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-593) · [LMX adapter: image.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-300)


<a id="method-capi_927a26ee470651e3"></a>
## `dmtxMessageDestroy`

Free memory previously allocated for message

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msg` | `@@DmtxMessage` | Address of the message handle to destroy and clear. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxMessageDestroy ( DmtxMessage * * msg )
```

**Result:** void

**Call shape [`dmtxMessageDestroy`](../image.lm2#L1210):**

```lm2
image\barcode\libdmtx\dmtxMessageDestroy(input_msg)
```

**C implementation:** [dmtxmessage.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-81)

Source: [dmtxmessage.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-75) · [dmtx.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-594) · [LMX adapter: image.lm2:1203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1203) · [dmtx.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-594) · [LMX adapter: image.lm2:1203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1203)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:594 (libdmtx: dmtxMessageDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-594) · [LMX adapter: image.lm2:1203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1203)


<a id="method-capi_9606d7e6aba6cb83"></a>
## `dmtxPointAlongRay2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `point` | `@DmtxVector2` | Result location for the point evaluated on the ray. † |
| `r` | `const: @DmtxRay2` | Ray defining the reference line and direction. † |
| `t` | `double` | Distance parameter locating the point along the ray. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxPointAlongRay2 ( DmtxVector2 * point , const DmtxRay2 * r , double t )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxPointAlongRay2`](../image.lm2#L956):**

```lm2
image\barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
```

**C implementation:** [dmtxvector2.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-200)

Source: [dmtx.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-622) · [LMX adapter: image.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947) · [dmtx.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-622) · [LMX adapter: image.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:622 (libdmtx: dmtxPointAlongRay2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-622) · [LMX adapter: image.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947)


<a id="method-capi_d4a228293a0a310b"></a>
## `dmtxRay2Intersect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `point` | `@DmtxVector2` | Result location for the ray intersection point. † |
| `p0` | `const: @DmtxRay2` | First ray participating in the intersection test. † |
| `p1` | `const: @DmtxRay2` | Second ray participating in the intersection test. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRay2Intersect ( DmtxVector2 * point , const DmtxRay2 * p0 , const DmtxRay2 * p1 )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxRay2Intersect`](../image.lm2#L969):**

```lm2
image\barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
```

**C implementation:** [dmtxvector2.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-180)

Source: [dmtx.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-621) · [LMX adapter: image.lm2:961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-961) · [dmtx.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-621) · [LMX adapter: image.lm2:961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-961)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:621 (libdmtx: dmtxRay2Intersect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-621) · [LMX adapter: image.lm2:961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-961)


<a id="method-capi_d4855e518f2adc86"></a>
## `dmtxRegionCreate`

dmtxregion.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reg` | `@DmtxRegion` | Existing detected-region structure copied into the new region. † |

**LMX result type:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionCreate ( DmtxRegion * reg )
```

**Result:** Initialized DmtxRegion struct

**Call shape [`dmtxRegionCreate`](../image.lm2#L1126):**

```lm2
image\barcode\libdmtx\dmtxRegionCreate(input_reg)
```

<details>
<summary>Details from the library documentation</summary>

Create copy of existing region struct

</details>

**C implementation:** [dmtxregion.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-26)

Source: [dmtxregion.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-20) · [dmtx.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-582) · [LMX adapter: image.lm2:1119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1119) · [dmtx.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-583) · [LMX adapter: image.lm2:1119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1119) · [dmtx.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-583) · [LMX adapter: image.lm2:1119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1119)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:583 (libdmtx: dmtxRegionCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-583) · [LMX adapter: image.lm2:1119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1119)


<a id="method-capi_447baded7695bb22"></a>
## `dmtxRegionDestroy`

Destroy region struct

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reg` | `@@DmtxRegion` | Address of the region handle to destroy and clear. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRegionDestroy ( DmtxRegion * * reg )
```

**Result:** void

**Call shape [`dmtxRegionDestroy`](../image.lm2#L1222):**

```lm2
image\barcode\libdmtx\dmtxRegionDestroy(input_reg)
```

<a id="worked-capi_447baded7695bb22"></a>
**LMX example · `dmtxRegionDestroy`**

Collect the inputs of `dmtxRegionDestroy` in one method description.

```lm2
ReadDmtxRegionDestroy:
    @@image\barcode\libdmtx\DmtxRegion: reg
    return: image\barcode\libdmtx\DmtxPassFail
    run:
        return: image\barcode\libdmtx\dmtxRegionDestroy(reg)
```

Calling `run` yields a `DmtxPassFail` value that another method of the same input type can receive.

**C implementation:** [dmtxregion.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-45)

Source: [dmtxregion.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-39) · [dmtx.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-584) · [LMX adapter: image.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1215) · [dmtx.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-584) · [LMX adapter: image.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1215)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:584 (libdmtx: dmtxRegionDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-584) · [LMX adapter: image.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1215)


<a id="method-capi_ef01c140b85f1eb8"></a>
## `dmtxRegionFindNext`

Find next barcode region

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Pointer to DmtxDecode information struct |
| `timeout` | `@DmtxTime` | Pointer to timeout time (NULL if none) |

**LMX result type:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionFindNext ( DmtxDecode * dec , DmtxTime * timeout )
```

**Result:** Detected region (if found)

**Call shape [`dmtxRegionFindNext`](../image.lm2#L679):**

```lm2
image\barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
```

**C implementation:** [dmtxregion.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-64)

Source: [dmtxregion.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-57) · [dmtx.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-585) · [LMX adapter: image.lm2:670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-670)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:585 (libdmtx: dmtxRegionFindNext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-585) · [LMX adapter: image.lm2:670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-670)


<a id="method-capi_259cd10453e5291b"></a>
## `dmtxRegionFindNextDeterministic`

Find next barcode region

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Pointer to DmtxDecode information struct |
| `constraint` | `@DmtxScanConstraint` | Pointer to constraint (NULL if no constraints) Constraint is an input/output structure. Limits will be considered independently. Set to zero/null to indicate no-constraint. Actual runtime and iterations, as well as termination reason will be filled in upon return if constraint is non-null. |

**LMX result type:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionFindNextDeterministic ( DmtxDecode * dec , DmtxScanConstraint * constraint )
```

**Result:** Detected region (if found)

**Call shape [`dmtxRegionFindNextDeterministic`](../image.lm2#L665):**

```lm2
image\barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
```

**C implementation:** [dmtxregion.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-94)

Source: [dmtxregion.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-81) · [dmtx.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-586) · [LMX adapter: image.lm2:653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:586 (libdmtx: dmtxRegionFindNextDeterministic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-586) · [LMX adapter: image.lm2:653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-653)


<a id="method-capi_a9b465d6566b0973"></a>
## `dmtxRegionScanPixel`

Scan individual pixel for presence of barcode edge

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Pointer to DmtxDecode information struct |
| `x` | `int` | Pixel coordinate on the x axis. † |
| `y` | `int` | Pixel coordinate on the y axis. † |

**LMX result type:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionScanPixel ( DmtxDecode * dec , int x , int y )
```

**Result:** Detected region (if any)

**Call shape [`dmtxRegionScanPixel`](../image.lm2#L562):**

```lm2
image\barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
```

**C implementation:** [dmtxregion.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-147)

Source: [dmtxregion.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-140) · [dmtx.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-587) · [LMX adapter: image.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-552) · [dmtx.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-587) · [LMX adapter: image.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-552)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:587 (libdmtx: dmtxRegionScanPixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-587) · [LMX adapter: image.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-552)


<a id="method-capi_a703e3047da0d579"></a>
## `dmtxRegionUpdateCorners`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `reg` | `@DmtxRegion` | Detected Data Matrix region and its geometric transforms. † |
| `p00` | `DmtxVector2` | Corner 00 of the detected quadrilateral. † |
| `p10` | `DmtxVector2` | Corner 10 of the detected quadrilateral. † |
| `p11` | `DmtxVector2` | Corner 11 of the detected quadrilateral. † |
| `p01` | `DmtxVector2` | Corner 01 of the detected quadrilateral. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRegionUpdateCorners ( DmtxDecode * dec , DmtxRegion * reg , DmtxVector2 p00 , DmtxVector2 p10 , DmtxVector2 p11 , DmtxVector2 p01 )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxRegionUpdateCorners`](../image.lm2#L621):**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
```

**C implementation:** [dmtxregion.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-427)

Source: [dmtx.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-588) · [LMX adapter: image.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-609) · [dmtx.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-588) · [LMX adapter: image.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-609)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:588 (libdmtx: dmtxRegionUpdateCorners)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-588) · [LMX adapter: image.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-609)


<a id="method-capi_e00a28cafb3bb6ef"></a>
## `dmtxRegionUpdateXfrms`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `reg` | `@DmtxRegion` | Detected Data Matrix region and its geometric transforms. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRegionUpdateXfrms ( DmtxDecode * dec , DmtxRegion * reg )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxRegionUpdateXfrms`](../image.lm2#L604):**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
```

**C implementation:** [dmtxregion.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-530)

Source: [dmtx.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-590) · [LMX adapter: image.lm2:597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-597) · [dmtx.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-590) · [LMX adapter: image.lm2:597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-597)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:590 (libdmtx: dmtxRegionUpdateXfrms)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-590) · [LMX adapter: image.lm2:597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-597)


<a id="method-capi_c04bec1efa55465d"></a>
## `dmtxSymbolModuleStatus`

dmtxsymbol.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mapping` | `@DmtxMessage` | Symbol module-map data. † |
| `sizeIdx` | `int` | Symbol-size table index. † |
| `row` | `int` | Row index of the symbol module. † |
| `col` | `int` | Column index of the symbol module. † |

**LMX result type:** `int`.

```c
extern int dmtxSymbolModuleStatus ( DmtxMessage * mapping , int sizeIdx , int row , int col )
```

**Native result:** `int`.

**Call shape [`dmtxSymbolModuleStatus`](../image.lm2#L901):**

```lm2
image\barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
```

<details>
<summary>Details from the library documentation</summary>

receives symbol row and col and returns status
DmtxModuleOn / !DmtxModuleOn (DmtxModuleOff)
DmtxModuleAssigned
DmtxModuleVisited
DmtxModuleData / !DmtxModuleData (DmtxModuleAlignment)
row and col are expressed in symbol coordinates, so (0,0) is the intersection of the "L"

</details>

**C implementation:** [dmtxplacemod.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=en#line-26)

Source: [dmtxplacemod.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=en#line-17) · [dmtx.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-641) · [LMX adapter: image.lm2:891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-891) · [dmtx.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-642) · [LMX adapter: image.lm2:891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-891) · [dmtx.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-642) · [LMX adapter: image.lm2:891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-891)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:642 (libdmtx: dmtxSymbolModuleStatus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-642) · [LMX adapter: image.lm2:891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-891)


<a id="method-capi_47222952ff8675e3"></a>
## `dmtxTimeAdd`

Add milliseconds to time t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `DmtxTime` | Initial time value. † |
| `msec` | `long` | Time increment in milliseconds. † |

**LMX result type:** `DmtxTime`.

```c
extern DmtxTime dmtxTimeAdd ( DmtxTime t , long msec )
```

**Result:** Adjusted time

**Call shape [`dmtxTimeAdd`](../image.lm2#L425):**

```lm2
image\barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
```

**C implementation:** [dmtxtime.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-109)

Source: [dmtxtime.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-102) · [dmtx.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-555) · [LMX adapter: image.lm2:416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-416) · [dmtx.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-555) · [LMX adapter: image.lm2:416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-416)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:555 (libdmtx: dmtxTimeAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-555) · [LMX adapter: image.lm2:416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-416)


<a id="method-capi_349fde8f40c73756"></a>
## `dmtxTimeExceeded`

Determine whether the received timeout has been exceeded

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `timeout` | `DmtxTime` | Deadline compared with the current time. † |

**LMX result type:** `int`.

```c
extern int dmtxTimeExceeded ( DmtxTime timeout )
```

**Result:** 1 (true) | 0 (false)

**Call shape [`dmtxTimeExceeded`](../image.lm2#L247):**

```lm2
image\barcode\libdmtx\dmtxTimeExceeded(input_timeout)
```

<a id="worked-capi_349fde8f40c73756"></a>
**LMX example · `dmtxTimeExceeded`**

Compare the result of `dmtxTimeExceeded` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\barcode\libdmtx\dmtxTimeExceeded(timeout)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [dmtxtime.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-138)

Source: [dmtxtime.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-132) · [dmtx.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-556) · [LMX adapter: image.lm2:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-240) · [dmtx.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-556) · [LMX adapter: image.lm2:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-240)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:556 (libdmtx: dmtxTimeExceeded)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-556) · [LMX adapter: image.lm2:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-240)


<a id="method-capi_df5e28a86cfddacc"></a>
## `dmtxTimeNow`

dmtxtime.c

### Arguments

No arguments.

**LMX result type:** `DmtxTime`.

```c
extern DmtxTime dmtxTimeNow ( void )
```

**Native result:** `DmtxTime`.

**Call shape [`dmtxTimeNow`](../image.lm2#L1074):**

```lm2
image\barcode\libdmtx\dmtxTimeNow()
```

**C implementation — source variants:** [dmtxtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-30) · [dmtxtime.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-56) · [dmtxtime.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-85)

Source: [dmtx.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-553) · [LMX adapter: image.lm2:1068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1068) · [dmtx.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-554) · [LMX adapter: image.lm2:1068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1068)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:554 (libdmtx: dmtxTimeNow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-554) · [LMX adapter: image.lm2:1068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1068)


<a id="method-capi_452f2bfc5acdc409"></a>
## `dmtxVector2Add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vOut` | `@DmtxVector2` | Destination vector receiving the operation result. † |
| `v1` | `const: @DmtxVector2` | First addend vector. † |
| `v2` | `const: @DmtxVector2` | Second addend vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Add ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2Add`](../image.lm2#L1015):**

```lm2
image\barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
```

**C implementation:** [dmtxvector2.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-35)

Source: [dmtx.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-610) · [LMX adapter: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1007) · [dmtx.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-610) · [LMX adapter: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1007)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:610 (libdmtx: dmtxVector2Add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-610) · [LMX adapter: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1007)


<a id="method-capi_91c7ef2a7ef6cfcf"></a>
## `dmtxVector2AddTo`

dmtxvector2.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v1` | `@DmtxVector2` | First addend vector. † |
| `v2` | `const: @DmtxVector2` | Second addend vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2AddTo ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2AddTo`](../image.lm2#L982):**

```lm2
image\barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
```

**C implementation:** [dmtxvector2.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-22)

Source: [dmtx.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-608) · [LMX adapter: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-974) · [dmtx.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-609) · [LMX adapter: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-974) · [dmtx.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-609) · [LMX adapter: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-974)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:609 (libdmtx: dmtxVector2AddTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-609) · [LMX adapter: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-974)


<a id="method-capi_c7c79190f6c24956"></a>
## `dmtxVector2Cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v1` | `const: @DmtxVector2` | First vector of the planar cross product. † |
| `v2` | `const: @DmtxVector2` | Second vector of the planar cross product. † |

**LMX result type:** `double`.

```c
extern double dmtxVector2Cross ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `double`.

**Call shape [`dmtxVector2Cross`](../image.lm2#L1147):**

```lm2
image\barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
```

**C implementation:** [dmtxvector2.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-97)

Source: [dmtx.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-615) · [LMX adapter: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1141) · [dmtx.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-615) · [LMX adapter: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1141)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:615 (libdmtx: dmtxVector2Cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-615) · [LMX adapter: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1141)


<a id="method-capi_0bf5c967c78049b2"></a>
## `dmtxVector2Dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v1` | `const: @DmtxVector2` | First vector of the dot product. † |
| `v2` | `const: @DmtxVector2` | Second vector of the dot product. † |

**LMX result type:** `double`.

```c
extern double dmtxVector2Dot ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `double`.

**Call shape [`dmtxVector2Dot`](../image.lm2#L1153):**

```lm2
image\barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
```

**C implementation:** [dmtxvector2.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-126)

Source: [dmtx.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-617) · [LMX adapter: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1141) · [dmtx.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-617) · [LMX adapter: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1141)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:617 (libdmtx: dmtxVector2Dot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-617) · [LMX adapter: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1141)


<a id="method-capi_8ce0865f63ab68ef"></a>
## `dmtxVector2Mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: @DmtxVector2` | Vector whose magnitude, normalized value or scaled value is computed. † |

**LMX result type:** `double`.

```c
extern double dmtxVector2Mag ( const DmtxVector2 * v )
```

**Native result:** `double`.

**Call shape [`dmtxVector2Mag`](../image.lm2#L1162):**

```lm2
image\barcode\libdmtx\dmtxVector2Mag(input_v)
```

**C implementation:** [dmtxvector2.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-136)

Source: [dmtx.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-618) · [LMX adapter: image.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1157) · [dmtx.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-618) · [LMX adapter: image.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1157)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:618 (libdmtx: dmtxVector2Mag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-618) · [LMX adapter: image.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1157)


<a id="method-capi_9dba7c51be2d0216"></a>
## `dmtxVector2Norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@DmtxVector2` | Vector whose magnitude, normalized value or scaled value is computed. † |

**LMX result type:** `double`.

```c
extern double dmtxVector2Norm ( DmtxVector2 * v )
```

**Native result:** `double`.

**Call shape [`dmtxVector2Norm`](../image.lm2#L1136):**

```lm2
image\barcode\libdmtx\dmtxVector2Norm(input_v)
```

<a id="worked-capi_9dba7c51be2d0216"></a>
**LMX example · `dmtxVector2Norm`**

The vector edge along a barcode has components 3 and 4. Normalize it to unit length.

```lm2
double: original := image\barcode\libdmtx\dmtxVector2Norm(edge)
int: usable := original > 0.0
```

The function returns the original length of 5. The vector now holds 0.6 and 0.8.

**C implementation:** [dmtxvector2.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-107)

Source: [dmtx.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-616) · [LMX adapter: image.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1131) · [dmtx.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-616) · [LMX adapter: image.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1131)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:616 (libdmtx: dmtxVector2Norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-616) · [LMX adapter: image.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1131)


<a id="method-capi_665ebd17ac428e67"></a>
## `dmtxVector2Scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vOut` | `@DmtxVector2` | Destination vector receiving the operation result. † |
| `v` | `const: @DmtxVector2` | Vector whose magnitude, normalized value or scaled value is computed. † |
| `s` | `double` | Scalar factor multiplying the vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Scale ( DmtxVector2 * vOut , const DmtxVector2 * v , double s )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2Scale`](../image.lm2#L1002):**

```lm2
image\barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
```

**C implementation:** [dmtxvector2.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-85)

Source: [dmtx.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-614) · [LMX adapter: image.lm2:993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-993) · [dmtx.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-614) · [LMX adapter: image.lm2:993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-993)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:614 (libdmtx: dmtxVector2Scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-614) · [LMX adapter: image.lm2:993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-993)


<a id="method-capi_11042d47fc00b341"></a>
## `dmtxVector2ScaleBy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@DmtxVector2` | Vector whose magnitude, normalized value or scaled value is computed. † |
| `s` | `double` | Scalar factor multiplying the vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2ScaleBy ( DmtxVector2 * v , double s )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2ScaleBy`](../image.lm2#L927):**

```lm2
image\barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
```

**C implementation:** [dmtxvector2.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-72)

Source: [dmtx.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-613) · [LMX adapter: image.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-920) · [dmtx.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-613) · [LMX adapter: image.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-920)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:613 (libdmtx: dmtxVector2ScaleBy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-613) · [LMX adapter: image.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-920)


<a id="method-capi_695b6186a4d543bb"></a>
## `dmtxVector2Sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vOut` | `@DmtxVector2` | Destination vector receiving the operation result. † |
| `v1` | `const: @DmtxVector2` | Minuend vector. † |
| `v2` | `const: @DmtxVector2` | Subtrahend vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Sub ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2Sub`](../image.lm2#L1022):**

```lm2
image\barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
```

**C implementation:** [dmtxvector2.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-60)

Source: [dmtx.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-612) · [LMX adapter: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1007) · [dmtx.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-612) · [LMX adapter: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1007)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:612 (libdmtx: dmtxVector2Sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-612) · [LMX adapter: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1007)


<a id="method-capi_f50f96545e23eaa0"></a>
## `dmtxVector2SubFrom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v1` | `@DmtxVector2` | Minuend vector. † |
| `v2` | `const: @DmtxVector2` | Subtrahend vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2SubFrom ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2SubFrom`](../image.lm2#L988):**

```lm2
image\barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
```

**C implementation:** [dmtxvector2.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-47)

Source: [dmtx.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-611) · [LMX adapter: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-974) · [dmtx.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-611) · [LMX adapter: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-974)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:611 (libdmtx: dmtxVector2SubFrom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-611) · [LMX adapter: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-974)


<a id="method-capi_55b1ffb777e83f32"></a>
## `dmtxVersion`

Use #include to merge the individual .c source files into a single combined file during preprocessing. This allows the project to be organized in files of like-functionality while still keeping a clean namespace. Specifically, internal functions can be static without losing the ability to access them "externally" from the other source files in this list.

### Arguments

No arguments.

**LMX result type:** `@char`.

```c
extern char * dmtxVersion ( void )
```

**Native result:** `char *`.

**Call shape [`dmtxVersion`](../image.lm2#L1096):**

```lm2
image\barcode\libdmtx\dmtxVersion()
```

<a id="worked-capi_55b1ffb777e83f32"></a>
**LMX example · `dmtxVersion`**

Save the address returned by `dmtxVersion` and check it before accessing the data.

```lm2
@char: address := image\barcode\libdmtx\dmtxVersion()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [dmtx.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-89)

Source: [dmtx.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-55) · [dmtx.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-657) · [LMX adapter: image.lm2:1087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1087)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:657 (libdmtx: dmtxVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-657) · [LMX adapter: image.lm2:1087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1087)


<a id="method-capi_b51ca44463021d88"></a>
## `getSizeIdxFromSymbolDimension`

Retrieve symbol index from rows and columns

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rows` | `int` | Number of module rows in the symbol. † |
| `cols` | `int` | Number of module columns in the symbol. † |

**LMX result type:** `int`.

```c
extern int getSizeIdxFromSymbolDimension ( int rows , int cols )
```

**Result:** sizeIdx value

**Call shape [`getSizeIdxFromSymbolDimension`](../image.lm2#L284):**

```lm2
image\barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
```

**C implementation:** [dmtxsymbol.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-26)

Source: [dmtxsymbol.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-19) · [dmtx.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-645) · [LMX adapter: image.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-276) · [dmtx.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-645) · [LMX adapter: image.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-276)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:645 (libdmtx: getSizeIdxFromSymbolDimension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-645) · [LMX adapter: image.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-276)
