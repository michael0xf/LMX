# knowledge_extra:libdmtx — method reference

Pinned source version: `0.7.9 snapshot`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_b9ab17455496c1f0"></a>
## `dmtxByteListBuild`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `storage` | `@DmtxByte` | Backing byte storage for the list. † |
| `capacity` | `int` | Maximum number of byte elements in the list storage. † |

**LMX result type:** `DmtxByteList`.

```c
extern DmtxByteList dmtxByteListBuild ( DmtxByte * storage , int capacity )
```

dmtxbytelist.c

**Native result:** `DmtxByteList`.

**Call shape [`dmtxByteListBuild`](../image.lm2#L522):**

```lm2
image\barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxbytelist.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-21)

Source: [dmtx.h:647](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L647) · [dmtx.h:648](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648) · [dmtx.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L648)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListBuild](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)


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

**Call shape [`dmtxByteListClear`](../image.lm2#L1142):**

```lm2
image\barcode\libdmtx\dmtxByteListClear(input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxbytelist.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-56)

Source: [dmtx.h:650](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650) · [dmtx.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L650)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListClear](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650)


<a id="method-capi_1ed4ffd5c707fce5"></a>
## `dmtxByteListCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@DmtxByteList` | Destination storage for the operation result. † |
| `src` | `@const_DmtxByteList` | Source data used by the operation. † |
| `passFail` | `@DmtxPassFail` | Result location reporting whether the byte-list operation succeeded. † |

```c
extern void dmtxByteListCopy ( DmtxByteList * dst , const DmtxByteList * src , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Call shape [`dmtxByteListCopy`](../image.lm2#L509):**

```lm2
image\barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxbytelist.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-77)

Source: [dmtx.h:652](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652) · [dmtx.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L652)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListCopy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652)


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

**Call shape [`dmtxByteListHasCapacity`](../image.lm2#L1134):**

```lm2
image\barcode\libdmtx\dmtxByteListHasCapacity(input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxbytelist.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-67)

Source: [dmtx.h:651](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651) · [dmtx.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L651)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListHasCapacity](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651)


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

**Call shape [`dmtxByteListInit`](../image.lm2#L473):**

```lm2
image\barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxbytelist.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-37)

Source: [dmtx.h:649](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649) · [dmtx.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L649)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListInit](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649)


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

**Call shape [`dmtxByteListPop`](../image.lm2#L485):**

```lm2
image\barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxbytelist.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-119)

Source: [dmtx.h:654](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654) · [dmtx.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L654)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListPop](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654)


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

**Call shape [`dmtxByteListPrint`](../image.lm2#L496):**

```lm2
image\barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxbytelist.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-131)

Source: [dmtx.h:655](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655) · [dmtx.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L655)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListPrint](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655)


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

**Call shape [`dmtxByteListPush`](../image.lm2#L458):**

```lm2
image\barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxbytelist.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-101)

Source: [dmtx.h:653](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653) · [dmtx.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListPush](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653)


<a id="method-capi_a7225e271e8875c8"></a>
## `dmtxDecodeCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | Image descriptor containing the pixel buffer, dimensions and packing. † |
| `scale` | `int` | Image scale factor used by the region scanner. † |

**LMX result type:** `@DmtxDecode`.

```c
extern DmtxDecode * dmtxDecodeCreate ( DmtxImage * img , int scale )
```

dmtxdecode.c

Initialize decode struct with default values

**Result:** Initialized DmtxDecode struct

**Call shape [`dmtxDecodeCreate`](../image.lm2#L809):**

```lm2
image\barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-28)

Source: [dmtxdecode.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L19) · [dmtx.h:570](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L570) · [dmtx.h:571](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L571) · [dmtx.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L571)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L571)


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

**Call shape [`dmtxDecodeCreateDiagnostic`](../image.lm2#L704):**

```lm2
image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-492)

Source: [dmtx.h:580](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580) · [dmtx.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L580)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeCreateDiagnostic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580)


<a id="method-capi_d1c1dbd849b3b6ff"></a>
## `dmtxDecodeDestroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@@DmtxDecode` | Address of the decoder handle to destroy and clear. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxDecodeDestroy ( DmtxDecode * * dec )
```

Deinitialize decode struct

**Result:** void

**Call shape [`dmtxDecodeDestroy`](../image.lm2#L1203):**

```lm2
image\barcode\libdmtx\dmtxDecodeDestroy(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-73)

Source: [dmtxdecode.c:67](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L67) · [dmtx.h:572](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572) · [dmtx.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L572)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)


<a id="method-capi_34ad71dea0863802"></a>
## `dmtxDecodeGetCache`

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

Returns xxx

**Result:** Scaled pixel offset

**Call shape [`dmtxDecodeGetCache`](../image.lm2#L582):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-205)

Source: [dmtxdecode.c:197](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L197) · [dmtx.h:575](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575) · [dmtx.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L575)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeGetCache](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)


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

**Call shape [`dmtxDecodeGetPixelValue`](../image.lm2#L600):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-228)

Source: [dmtx.h:576](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576) · [dmtx.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L576)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeGetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576)


<a id="method-capi_13f85e5700306751"></a>
## `dmtxDecodeGetProp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Data Matrix decoder state and image-scanning settings. † |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |

**LMX result type:** `int`.

```c
extern int dmtxDecodeGetProp ( DmtxDecode * dec , int prop )
```

Get decoding behavior property

**Result:** value

**Call shape [`dmtxDecodeGetProp`](../image.lm2#L536):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-159)

Source: [dmtxdecode.c:152](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L152) · [dmtx.h:574](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574) · [dmtx.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L574)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)


<a id="method-capi_eda68b000bd64755"></a>
## `dmtxDecodeMatrixRegion`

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

Convert fitted Data Matrix region into a decoded message

**Result:** Decoded message

**Call shape [`dmtxDecodeMatrixRegion`](../image.lm2#L648):**

```lm2
image\barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-331)

Source: [dmtxdecode.c:323](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L323) · [dmtx.h:577](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577) · [dmtx.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L577)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeMatrixRegion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)


<a id="method-capi_1773d0f0bb1828b5"></a>
## `dmtxDecodeMosaicRegion`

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

Convert fitted Data Mosaic region into a decoded message

**Result:** Decoded message

**Call shape [`dmtxDecodeMosaicRegion`](../image.lm2#L657):**

```lm2
image\barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-428)

Source: [dmtxdecode.c:420](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L420) · [dmtx.h:579](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579) · [dmtx.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L579)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeMosaicRegion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)


<a id="method-capi_50075891edf00b90"></a>
## `dmtxDecodePopulatedArray`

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

Ripped out a part of dmtxDecodeMatrixRegion function to this one to parse own array

**Result:** Decoded message (msg pointer) or NULL in case of failure.

note: You should reaffect msg with the result of this call
since a NULL result means msg gets freed and should not be used anymore.
ex: msg = dmtxDecodePopulatedArray(sizeidx, msg, fix);

**Call shape [`dmtxDecodePopulatedArray`](../image.lm2#L445):**

```lm2
image\barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-382)

Source: [dmtxdecode.c:371](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L371) · [dmtx.h:578](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578) · [dmtx.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L578)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodePopulatedArray](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)


<a id="method-capi_4f66f7892ad1395e"></a>
## `dmtxDecodeSetProp`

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

Set decoding behavior property

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxDecodeSetProp`](../image.lm2#L552):**

```lm2
image\barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxdecode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-96)

Source: [dmtxdecode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L88) · [dmtx.h:573](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573) · [dmtx.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L573)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)


<a id="method-capi_61cb6c7fffd4bddf"></a>
## `dmtxDistanceAlongRay2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@const_DmtxRay2` | Ray defining the reference line and direction. † |
| `q` | `@const_DmtxVector2` | Point whose distance along or from the ray is measured. † |

**LMX result type:** `double`.

```c
extern double dmtxDistanceAlongRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Native result:** `double`.

**Call shape [`dmtxDistanceAlongRay2`](../image.lm2#L1060):**

```lm2
image\barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-161)

Source: [dmtx.h:620](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620) · [dmtx.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L620)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDistanceAlongRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620)


<a id="method-capi_9bf6be919f125d2d"></a>
## `dmtxDistanceFromRay2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@const_DmtxRay2` | Ray defining the reference line and direction. † |
| `q` | `@const_DmtxVector2` | Point whose distance along or from the ray is measured. † |

**LMX result type:** `double`.

```c
extern double dmtxDistanceFromRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Native result:** `double`.

**Call shape [`dmtxDistanceFromRay2`](../image.lm2#L1066):**

```lm2
image\barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-146)

Source: [dmtx.h:619](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619) · [dmtx.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L619)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDistanceFromRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619)


<a id="method-capi_45263ec6cfa2e18e"></a>
## `dmtxEncodeCreate`

### Arguments

No arguments.

**LMX result type:** `@DmtxEncode`.

```c
extern DmtxEncode * dmtxEncodeCreate ( void )
```

dmtxencode.c

Initialize encode struct with default values

**Result:** Initialized DmtxEncode struct

**Call shape [`dmtxEncodeCreate`](../image.lm2#L1112):**

```lm2
image\barcode\libdmtx\dmtxEncodeCreate()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [dmtxencode.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-29)

Source: [dmtxencode.c:24](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L24) · [dmtx.h:558](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L558) · [dmtx.h:559](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L559)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L559)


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

**Call shape [`dmtxEncodeDataMatrix`](../image.lm2#L766):**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:564](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564) · [dmtx.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L564)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeDataMatrix](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564)


<a id="method-capi_01b5a759f523a2c6"></a>
## `dmtxEncodeDataMosaic`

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

Convert message into Data Mosaic image

1) count how many codewords it would take to encode the whole thing
2) take ceiling N of codeword count divided by 3
3) using minimum symbol size that can accomodate N codewords:
4) create several barcodes over iterations of increasing numbers of
input codewords until you go one too far
5) if codewords remain after filling R, G, and B barcodes then go back
to 3 and try with next larger size
6) take the 3 different images you created and write out a new barcode

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxEncodeDataMosaic`](../image.lm2#L750):**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxencode.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-282)

Source: [dmtxencode.c:263](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L263) · [dmtx.h:568](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568) · [dmtx.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L568)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeDataMosaic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)


<a id="method-capi_4aa440bacc989740"></a>
## `dmtxEncodeDestroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@@DmtxEncode` | Address of the encoder handle to destroy and clear. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeDestroy ( DmtxEncode * * enc )
```

Deinitialize encode struct

**Result:** void

**Call shape [`dmtxEncodeDestroy`](../image.lm2#L1215):**

```lm2
image\barcode\libdmtx\dmtxEncodeDestroy(input_enc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxencode.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-67)

Source: [dmtxencode.c:61](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L61) · [dmtx.h:560](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560) · [dmtx.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L560)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)


<a id="method-capi_95e595b61076b3d5"></a>
## `dmtxEncodeGetProp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@DmtxEncode` | Data Matrix encoder state and encoding settings. † |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |

**LMX result type:** `int`.

```c
extern int dmtxEncodeGetProp ( DmtxEncode * enc , int prop )
```

Get encoding behavior property

**Result:** value

**Call shape [`dmtxEncodeGetProp`](../image.lm2#L718):**

```lm2
image\barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxencode.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-144)

Source: [dmtxencode.c:137](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L137) · [dmtx.h:562](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562) · [dmtx.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L562)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)


<a id="method-capi_488b76f6bd9ac52d"></a>
## `dmtxEncodeSetProp`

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

Set encoding behavior property

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxEncodeSetProp`](../image.lm2#L734):**

```lm2
image\barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxencode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-96)

Source: [dmtxencode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L88) · [dmtx.h:561](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561) · [dmtx.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L561)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)


<a id="method-capi_1ae0e69ff7a5d2c0"></a>
## `dmtxGetBlockDataSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sizeIdx` | `int` | Symbol-size table index. † |
| `blockIdx` | `int` | Index of the interleaved data block within the symbol. † |

**LMX result type:** `int`.

```c
extern int dmtxGetBlockDataSize ( int sizeIdx , int blockIdx )
```

Retrieve data size for a specific symbol size and block number

**Result:** Attribute value

**Call shape [`dmtxGetBlockDataSize`](../image.lm2#L294):**

```lm2
image\barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxsymbol.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-148)

Source: [dmtxsymbol.c:141](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L141) · [dmtx.h:644](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644) · [dmtx.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L644)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxGetBlockDataSize](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)


<a id="method-capi_331e3a548b20198f"></a>
## `dmtxGetSymbolAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attribute` | `int` | Symbol-table attribute to retrieve. † |
| `sizeIdx` | `int` | Symbol-size table index. † |

**LMX result type:** `int`.

```c
extern int dmtxGetSymbolAttribute ( int attribute , int sizeIdx )
```

Retrieve property based on symbol size

**Result:** Attribute value

**Call shape [`dmtxGetSymbolAttribute`](../image.lm2#L268):**

```lm2
image\barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxsymbol.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-47)

Source: [dmtxsymbol.c:40](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L40) · [dmtx.h:643](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643) · [dmtx.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L643)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxGetSymbolAttribute](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)


<a id="method-capi_42365e4ea50f203a"></a>
## `dmtxHasReaderProgramming`

### Arguments

No arguments.

**LMX result type:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxHasReaderProgramming ( void )
```

**Native result:** `DmtxBoolean`.

**Call shape [`dmtxHasReaderProgramming`](../image.lm2#L1093):**

```lm2
image\barcode\libdmtx\dmtxHasReaderProgramming()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [dmtx.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-95)

Source: [dmtx.h:658](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxHasReaderProgramming](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)


<a id="method-capi_c4f56e7c95ae3a32"></a>
## `dmtxImageContainsFloat`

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

Test whether image contains a coordinate expressed in floating points

**Result:** DmtxTrue | DmtxFalse

**Call shape [`dmtxImageContainsFloat`](../image.lm2#L782):**

```lm2
image\barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-387)

Source: [dmtximage.c:379](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L379) · [dmtx.h:606](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606) · [dmtx.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L606)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageContainsFloat](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)


<a id="method-capi_d4821525b82c4228"></a>
## `dmtxImageContainsInt`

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

Test whether image contains a coordinate expressed in integers

**Result:** DmtxTrue | DmtxFalse

**Call shape [`dmtxImageContainsInt`](../image.lm2#L871):**

```lm2
image\barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-368)

Source: [dmtximage.c:359](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L359) · [dmtx.h:605](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605) · [dmtx.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L605)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageContainsInt](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)


<a id="method-capi_947bfe090bc035c0"></a>
## `dmtxImageCreate`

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

dmtximage.c

XXX

**Result:** XXX

**Call shape [`dmtxImageCreate`](../image.lm2#L1084):**

```lm2
image\barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-63)

Source: [dmtximage.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L57) · [dmtx.h:596](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L596) · [dmtx.h:597](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L597) · [dmtx.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L597)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L597)


<a id="method-capi_b4b66f24e900201d"></a>
## `dmtxImageDestroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@@DmtxImage` | pointer to img location |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageDestroy ( DmtxImage * * img )
```

Free libdmtx image memory

**Result:** DmtxFail | DmtxPass

**Call shape [`dmtxImageDestroy`](../image.lm2#L1227):**

```lm2
image\barcode\libdmtx\dmtxImageDestroy(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-151)

Source: [dmtximage.c:145](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L145) · [dmtx.h:598](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)


<a id="method-capi_a5d2a99909236144"></a>
## `dmtxImageGetByteOffset`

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

Returns pixel offset for image

**Result:** pixel byte offset

**Call shape [`dmtxImageGetByteOffset`](../image.lm2#L853):**

```lm2
image\barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-255)

Source: [dmtximage.c:247](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L247) · [dmtx.h:602](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602) · [dmtx.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L602)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageGetByteOffset](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)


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

**Call shape [`dmtxImageGetPixelValue`](../image.lm2#L907):**

```lm2
image\barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-274)

Source: [dmtx.h:603](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603) · [dmtx.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L603)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageGetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603)


<a id="method-capi_dbf5a3fce9eee00e"></a>
## `dmtxImageGetProp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@DmtxImage` | pointer to image |
| `prop` | `int` | Property identifier selecting the image or codec setting. † |

**LMX result type:** `int`.

```c
extern int dmtxImageGetProp ( DmtxImage * img , int prop )
```

Get image width

**Result:** image width

**Call shape [`dmtxImageGetProp`](../image.lm2#L796):**

```lm2
image\barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-216)

Source: [dmtximage.c:210](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L210) · [dmtx.h:601](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601) · [dmtx.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L601)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)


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

**Call shape [`dmtxImageSetChannel`](../image.lm2#L823):**

```lm2
image\barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-168)

Source: [dmtx.h:599](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599) · [dmtx.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L599)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageSetChannel](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599)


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

**Call shape [`dmtxImageSetPixelValue`](../image.lm2#L889):**

```lm2
image\barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-319)

Source: [dmtx.h:604](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604) · [dmtx.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L604)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageSetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604)


<a id="method-capi_4ca0dafc5897e3fe"></a>
## `dmtxImageSetProp`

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

Set image property

**Result:** image width

**Call shape [`dmtxImageSetProp`](../image.lm2#L838):**

```lm2
image\barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtximage.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-190)

Source: [dmtximage.c:184](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L184) · [dmtx.h:600](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600) · [dmtx.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L600)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)


<a id="method-capi_c03cec2705390606"></a>
## `dmtxMatrix3Copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m0` | `DmtxMatrix3` | Copy target |
| `m1` | `DmtxMatrix3` | Copy source |

```c
extern void dmtxMatrix3Copy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

dmtxmatrix3.c

Copy matrix contents

**Result:** void

**Call shape [`dmtxMatrix3Copy`](../image.lm2#L112):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-24)

Source: [dmtxmatrix3.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L17) · [dmtx.h:624](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L624) · [dmtx.h:625](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L625)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Copy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L625)


<a id="method-capi_63649bda649e8012"></a>
## `dmtxMatrix3Identity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |

```c
extern void dmtxMatrix3Identity ( DmtxMatrix3 m )
```

Generate identity transformation matrix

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

**Call shape [`dmtxMatrix3Identity`](../image.lm2#L145):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Identity(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-49)

Source: [dmtxmatrix3.c:29](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L29) · [dmtx.h:626](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Identity](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)


<a id="method-capi_15ca52e08d9342b7"></a>
## `dmtxMatrix3LineSkewSide`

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

Generate side line skew transformation

**Result:** void

**Call shape [`dmtxMatrix3LineSkewSide`](../image.lm2#L383):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-232)

Source: [dmtxmatrix3.c:223](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L223) · [dmtx.h:633](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633) · [dmtx.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L633)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3LineSkewSide](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)


<a id="method-capi_f0facdc64d9636b2"></a>
## `dmtxMatrix3LineSkewSideInv`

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

Generate side line skew transformation (inverse)

**Result:** void

**Call shape [`dmtxMatrix3LineSkewSideInv`](../image.lm2#L393):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-251)

Source: [dmtxmatrix3.c:242](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L242) · [dmtx.h:634](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634) · [dmtx.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L634)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3LineSkewSideInv](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)


<a id="method-capi_d513c255d4a820c9"></a>
## `dmtxMatrix3LineSkewTop`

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

Generate top line skew transformation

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

**Call shape [`dmtxMatrix3LineSkewTop`](../image.lm2#L405):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-194)

Source: [dmtxmatrix3.c:167](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L167) · [dmtx.h:631](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631) · [dmtx.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L631)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3LineSkewTop](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)


<a id="method-capi_dfe68026b2ed4295"></a>
## `dmtxMatrix3LineSkewTopInv`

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

Generate top line skew transformation (inverse)

**Result:** void

**Call shape [`dmtxMatrix3LineSkewTopInv`](../image.lm2#L415):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-213)

Source: [dmtxmatrix3.c:204](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L204) · [dmtx.h:632](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632) · [dmtx.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L632)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3LineSkewTopInv](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)


<a id="method-capi_3af9503dcb229e93"></a>
## `dmtxMatrix3Multiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mOut` | `DmtxMatrix3` | Destination matrix receiving the matrix product. † |
| `m0` | `DmtxMatrix3` | First matrix operand; the in-place variant also stores the result here. † |
| `m1` | `DmtxMatrix3` | Second matrix operand. † |

```c
extern void dmtxMatrix3Multiply ( DmtxMatrix3 mOut , DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

Multiply two matrices to create a third

**Result:** void

**Call shape [`dmtxMatrix3Multiply`](../image.lm2#L134):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-269)

Source: [dmtxmatrix3.c:261](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L261) · [dmtx.h:635](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635) · [dmtx.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L635)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Multiply](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)


<a id="method-capi_ee11bca1f4f5cc1b"></a>
## `dmtxMatrix3MultiplyBy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m0` | `DmtxMatrix3` | First matrix operand; the in-place variant also stores the result here. † |
| `m1` | `DmtxMatrix3` | Second matrix operand. † |

```c
extern void dmtxMatrix3MultiplyBy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

Multiply two matrices in place

**Result:** void

**Call shape [`dmtxMatrix3MultiplyBy`](../image.lm2#L120):**

```lm2
image\barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-292)

Source: [dmtxmatrix3.c:285](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L285) · [dmtx.h:636](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636) · [dmtx.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L636)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3MultiplyBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)


<a id="method-capi_a127f70923637aac"></a>
## `dmtxMatrix3Print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Matrix to print. † |

```c
extern void dmtxMatrix3Print ( DmtxMatrix3 m )
```

Print matrix contents to STDOUT

**Result:** void

**Call shape [`dmtxMatrix3Print`](../image.lm2#L152):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Print(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-349)

Source: [dmtxmatrix3.c:343](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L343) · [dmtx.h:639](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639) · [dmtx.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L639)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Print](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)


<a id="method-capi_75bcf077e25771d9"></a>
## `dmtxMatrix3Rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `angle` | `double` | Rotation angle in radians. † |

```c
extern void dmtxMatrix3Rotate ( DmtxMatrix3 m , double angle )
```

Generate rotate transformation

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

**Call shape [`dmtxMatrix3Rotate`](../image.lm2#L321):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-105)

Source: [dmtxmatrix3.c:85](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L85) · [dmtx.h:628](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628) · [dmtx.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L628)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Rotate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)


<a id="method-capi_43c2b81dd4cc312e"></a>
## `dmtxMatrix3Scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `sx` | `double` | Horizontal scale factor. † |
| `sy` | `double` | Vertical scale factor. † |

```c
extern void dmtxMatrix3Scale ( DmtxMatrix3 m , double sx , double sy )
```

Generate scale transformation matrix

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

**Call shape [`dmtxMatrix3Scale`](../image.lm2#L351):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-141)

Source: [dmtxmatrix3.c:119](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L119) · [dmtx.h:629](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629) · [dmtx.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L629)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Scale](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)


<a id="method-capi_68ed74521f21ea13"></a>
## `dmtxMatrix3Shear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `shx` | `double` | Horizontal shear factor. † |
| `shy` | `double` | Vertical shear factor. † |

```c
extern void dmtxMatrix3Shear ( DmtxMatrix3 m , double shx , double shy )
```

Generate shear transformation matrix

**Result:** void

| 0    shy  0 |
m = | shx  0    0 |
| 0    0    1 |

**Call shape [`dmtxMatrix3Shear`](../image.lm2#L336):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-160)

Source: [dmtxmatrix3.c:148](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L148) · [dmtx.h:630](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630) · [dmtx.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L630)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Shear](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)


<a id="method-capi_36d1c3c63166b090"></a>
## `dmtxMatrix3Translate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `tx` | `double` | Horizontal translation. † |
| `ty` | `double` | Vertical translation. † |

```c
extern void dmtxMatrix3Translate ( DmtxMatrix3 m , double tx , double ty )
```

Generate translate transformation matrix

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

**Call shape [`dmtxMatrix3Translate`](../image.lm2#L366):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-78)

Source: [dmtxmatrix3.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L57) · [dmtx.h:627](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627) · [dmtx.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L627)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Translate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)


<a id="method-capi_74bde690f89d3b5b"></a>
## `dmtxMatrix3VMultiply`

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

Multiply vector and matrix

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxMatrix3VMultiply`](../image.lm2#L966):**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-308)

Source: [dmtxmatrix3.c:300](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L300) · [dmtx.h:637](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3VMultiply](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)


<a id="method-capi_f8603487c9610a5b"></a>
## `dmtxMatrix3VMultiplyBy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@DmtxVector2` | Vector (input and output) |
| `m` | `DmtxMatrix3` | Matrix to be multiplied |

**LMX result type:** `int`.

```c
extern int dmtxMatrix3VMultiplyBy ( DmtxVector2 * v , DmtxMatrix3 m )
```

Multiply vector and matrix in place

**Result:** DmtxPass | DmtxFail

**Call shape [`dmtxMatrix3VMultiplyBy`](../image.lm2#L938):**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmatrix3.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-332)

Source: [dmtxmatrix3.c:325](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L325) · [dmtx.h:638](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3VMultiplyBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)


<a id="method-capi_c93e7f2e99869a44"></a>
## `dmtxMessageCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sizeIdx` | `int` | Index of the Data Matrix symbol size in the library symbol table. † |
| `symbolFormat` | `int` | DmtxFormatMatrix \| DmtxFormatMosaic |

**LMX result type:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxMessageCreate ( int sizeIdx , int symbolFormat )
```

dmtxmessage.c

Allocate memory for message

**Result:** Address of allocated memory

**Call shape [`dmtxMessageCreate`](../image.lm2#L307):**

```lm2
image\barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmessage.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-24)

Source: [dmtxmessage.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L17) · [dmtx.h:592](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L592) · [dmtx.h:593](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L593) · [dmtx.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L593)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMessageCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L593)


<a id="method-capi_927a26ee470651e3"></a>
## `dmtxMessageDestroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msg` | `@@DmtxMessage` | Address of the message handle to destroy and clear. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxMessageDestroy ( DmtxMessage * * msg )
```

Free memory previously allocated for message

**Result:** void

**Call shape [`dmtxMessageDestroy`](../image.lm2#L1239):**

```lm2
image\barcode\libdmtx\dmtxMessageDestroy(input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxmessage.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-81)

Source: [dmtxmessage.c:75](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L75) · [dmtx.h:594](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594) · [dmtx.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L594)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMessageDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)


<a id="method-capi_9606d7e6aba6cb83"></a>
## `dmtxPointAlongRay2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `point` | `@DmtxVector2` | Result location for the point evaluated on the ray. † |
| `r` | `@const_DmtxRay2` | Ray defining the reference line and direction. † |
| `t` | `double` | Distance parameter locating the point along the ray. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxPointAlongRay2 ( DmtxVector2 * point , const DmtxRay2 * r , double t )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxPointAlongRay2`](../image.lm2#L980):**

```lm2
image\barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-200)

Source: [dmtx.h:622](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622) · [dmtx.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L622)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxPointAlongRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622)


<a id="method-capi_d4a228293a0a310b"></a>
## `dmtxRay2Intersect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `point` | `@DmtxVector2` | Result location for the ray intersection point. † |
| `p0` | `@const_DmtxRay2` | First ray participating in the intersection test. † |
| `p1` | `@const_DmtxRay2` | Second ray participating in the intersection test. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRay2Intersect ( DmtxVector2 * point , const DmtxRay2 * p0 , const DmtxRay2 * p1 )
```

**Native result:** `DmtxPassFail`.

**Call shape [`dmtxRay2Intersect`](../image.lm2#L994):**

```lm2
image\barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-180)

Source: [dmtx.h:621](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621) · [dmtx.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L621)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRay2Intersect](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621)


<a id="method-capi_d4855e518f2adc86"></a>
## `dmtxRegionCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reg` | `@DmtxRegion` | Existing detected-region structure copied into the new region. † |

**LMX result type:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionCreate ( DmtxRegion * reg )
```

dmtxregion.c

Create copy of existing region struct

**Result:** Initialized DmtxRegion struct

**Call shape [`dmtxRegionCreate`](../image.lm2#L1154):**

```lm2
image\barcode\libdmtx\dmtxRegionCreate(input_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxregion.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-26)

Source: [dmtxregion.c:20](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L20) · [dmtx.h:582](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L582) · [dmtx.h:583](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L583) · [dmtx.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L583)


<a id="method-capi_447baded7695bb22"></a>
## `dmtxRegionDestroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reg` | `@@DmtxRegion` | Address of the region handle to destroy and clear. † |

**LMX result type:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRegionDestroy ( DmtxRegion * * reg )
```

Destroy region struct

**Result:** void

**Call shape [`dmtxRegionDestroy`](../image.lm2#L1251):**

```lm2
image\barcode\libdmtx\dmtxRegionDestroy(input_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxregion.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-45)

Source: [dmtxregion.c:39](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L39) · [dmtx.h:584](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584) · [dmtx.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L584)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)


<a id="method-capi_ef01c140b85f1eb8"></a>
## `dmtxRegionFindNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Pointer to DmtxDecode information struct |
| `timeout` | `@DmtxTime` | Pointer to timeout time (NULL if none) |

**LMX result type:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionFindNext ( DmtxDecode * dec , DmtxTime * timeout )
```

Find next barcode region

**Result:** Detected region (if found)

**Call shape [`dmtxRegionFindNext`](../image.lm2#L688):**

```lm2
image\barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxregion.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-64)

Source: [dmtxregion.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L57) · [dmtx.h:585](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionFindNext](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)


<a id="method-capi_259cd10453e5291b"></a>
## `dmtxRegionFindNextDeterministic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@DmtxDecode` | Pointer to DmtxDecode information struct |
| `constraint` | `@DmtxScanConstraint` | Pointer to constraint (NULL if no constraints) Constraint is an input/output structure. Limits will be considered independently. Set to zero/null to indicate no-constraint. Actual runtime and iterations, as well as termination reason will be filled in upon return if constraint is non-null. |

**LMX result type:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionFindNextDeterministic ( DmtxDecode * dec , DmtxScanConstraint * constraint )
```

Find next barcode region

**Result:** Detected region (if found)

**Call shape [`dmtxRegionFindNextDeterministic`](../image.lm2#L674):**

```lm2
image\barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxregion.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-94)

Source: [dmtxregion.c:81](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L81) · [dmtx.h:586](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionFindNextDeterministic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)


<a id="method-capi_a9b465d6566b0973"></a>
## `dmtxRegionScanPixel`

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

Scan individual pixel for presence of barcode edge

**Result:** Detected region (if any)

**Call shape [`dmtxRegionScanPixel`](../image.lm2#L567):**

```lm2
image\barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxregion.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-147)

Source: [dmtxregion.c:140](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L140) · [dmtx.h:587](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587) · [dmtx.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L587)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionScanPixel](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)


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

**Call shape [`dmtxRegionUpdateCorners`](../image.lm2#L632):**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxregion.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-427)

Source: [dmtx.h:588](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588) · [dmtx.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L588)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionUpdateCorners](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588)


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

**Call shape [`dmtxRegionUpdateXfrms`](../image.lm2#L612):**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxregion.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-530)

Source: [dmtx.h:590](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590) · [dmtx.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L590)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionUpdateXfrms](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590)


<a id="method-capi_c04bec1efa55465d"></a>
## `dmtxSymbolModuleStatus`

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

dmtxsymbol.c

receives symbol row and col and returns status
DmtxModuleOn / !DmtxModuleOn (DmtxModuleOff)
DmtxModuleAssigned
DmtxModuleVisited
DmtxModuleData / !DmtxModuleData (DmtxModuleAlignment)
row and col are expressed in symbol coordinates, so (0,0) is the intersection of the "L"

**Native result:** `int`.

**Call shape [`dmtxSymbolModuleStatus`](../image.lm2#L924):**

```lm2
image\barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxplacemod.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=en#line-26)

Source: [dmtxplacemod.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxplacemod.c#L17) · [dmtx.h:641](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L641) · [dmtx.h:642](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L642) · [dmtx.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L642)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxSymbolModuleStatus](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L642)


<a id="method-capi_47222952ff8675e3"></a>
## `dmtxTimeAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `DmtxTime` | Initial time value. † |
| `msec` | `long` | Time increment in milliseconds. † |

**LMX result type:** `DmtxTime`.

```c
extern DmtxTime dmtxTimeAdd ( DmtxTime t , long msec )
```

Add milliseconds to time t

**Result:** Adjusted time

**Call shape [`dmtxTimeAdd`](../image.lm2#L429):**

```lm2
image\barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxtime.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-109)

Source: [dmtxtime.c:102](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L102) · [dmtx.h:555](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555) · [dmtx.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L555)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxTimeAdd](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)


<a id="method-capi_349fde8f40c73756"></a>
## `dmtxTimeExceeded`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `timeout` | `DmtxTime` | Deadline compared with the current time. † |

**LMX result type:** `int`.

```c
extern int dmtxTimeExceeded ( DmtxTime timeout )
```

Determine whether the received timeout has been exceeded

**Result:** 1 (true) | 0 (false)

**Call shape [`dmtxTimeExceeded`](../image.lm2#L214):**

```lm2
image\barcode\libdmtx\dmtxTimeExceeded(input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxtime.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-138)

Source: [dmtxtime.c:132](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L132) · [dmtx.h:556](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556) · [dmtx.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L556)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxTimeExceeded](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)


<a id="method-capi_df5e28a86cfddacc"></a>
## `dmtxTimeNow`

### Arguments

No arguments.

**LMX result type:** `DmtxTime`.

```c
extern DmtxTime dmtxTimeNow ( void )
```

dmtxtime.c

**Native result:** `DmtxTime`.

**Call shape [`dmtxTimeNow`](../image.lm2#L1102):**

```lm2
image\barcode\libdmtx\dmtxTimeNow()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [dmtxtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-30) · [dmtxtime.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-56) · [dmtxtime.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-85)

Source: [dmtx.h:553](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L553) · [dmtx.h:554](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxTimeNow](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)


<a id="method-capi_452f2bfc5acdc409"></a>
## `dmtxVector2Add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vOut` | `@DmtxVector2` | Destination vector receiving the operation result. † |
| `v1` | `@const_DmtxVector2` | First addend vector. † |
| `v2` | `@const_DmtxVector2` | Second addend vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Add ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2Add`](../image.lm2#L1041):**

```lm2
image\barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-35)

Source: [dmtx.h:610](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610) · [dmtx.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L610)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Add](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610)


<a id="method-capi_91c7ef2a7ef6cfcf"></a>
## `dmtxVector2AddTo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v1` | `@DmtxVector2` | First addend vector. † |
| `v2` | `@const_DmtxVector2` | Second addend vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2AddTo ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

dmtxvector2.c

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2AddTo`](../image.lm2#L1007):**

```lm2
image\barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-22)

Source: [dmtx.h:608](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L608) · [dmtx.h:609](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609) · [dmtx.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L609)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2AddTo](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)


<a id="method-capi_c7c79190f6c24956"></a>
## `dmtxVector2Cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v1` | `@const_DmtxVector2` | First vector of the planar cross product. † |
| `v2` | `@const_DmtxVector2` | Second vector of the planar cross product. † |

**LMX result type:** `double`.

```c
extern double dmtxVector2Cross ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `double`.

**Call shape [`dmtxVector2Cross`](../image.lm2#L1176):**

```lm2
image\barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-97)

Source: [dmtx.h:615](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615) · [dmtx.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L615)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Cross](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615)


<a id="method-capi_0bf5c967c78049b2"></a>
## `dmtxVector2Dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v1` | `@const_DmtxVector2` | First vector of the dot product. † |
| `v2` | `@const_DmtxVector2` | Second vector of the dot product. † |

**LMX result type:** `double`.

```c
extern double dmtxVector2Dot ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `double`.

**Call shape [`dmtxVector2Dot`](../image.lm2#L1182):**

```lm2
image\barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-126)

Source: [dmtx.h:617](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617) · [dmtx.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L617)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Dot](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617)


<a id="method-capi_8ce0865f63ab68ef"></a>
## `dmtxVector2Mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@const_DmtxVector2` | Vector whose magnitude, normalized value or scaled value is computed. † |

**LMX result type:** `double`.

```c
extern double dmtxVector2Mag ( const DmtxVector2 * v )
```

**Native result:** `double`.

**Call shape [`dmtxVector2Mag`](../image.lm2#L1191):**

```lm2
image\barcode\libdmtx\dmtxVector2Mag(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-136)

Source: [dmtx.h:618](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618) · [dmtx.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L618)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Mag](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618)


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

**Call shape [`dmtxVector2Norm`](../image.lm2#L1164):**

```lm2
image\barcode\libdmtx\dmtxVector2Norm(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-107)

Source: [dmtx.h:616](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616) · [dmtx.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L616)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Norm](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616)


<a id="method-capi_665ebd17ac428e67"></a>
## `dmtxVector2Scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vOut` | `@DmtxVector2` | Destination vector receiving the operation result. † |
| `v` | `@const_DmtxVector2` | Vector whose magnitude, normalized value or scaled value is computed. † |
| `s` | `double` | Scalar factor multiplying the vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Scale ( DmtxVector2 * vOut , const DmtxVector2 * v , double s )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2Scale`](../image.lm2#L1027):**

```lm2
image\barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-85)

Source: [dmtx.h:614](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614) · [dmtx.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Scale](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614)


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

**Call shape [`dmtxVector2ScaleBy`](../image.lm2#L950):**

```lm2
image\barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-72)

Source: [dmtx.h:613](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613) · [dmtx.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L613)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2ScaleBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613)


<a id="method-capi_695b6186a4d543bb"></a>
## `dmtxVector2Sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vOut` | `@DmtxVector2` | Destination vector receiving the operation result. † |
| `v1` | `@const_DmtxVector2` | Minuend vector. † |
| `v2` | `@const_DmtxVector2` | Subtrahend vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Sub ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2Sub`](../image.lm2#L1048):**

```lm2
image\barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-60)

Source: [dmtx.h:612](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612) · [dmtx.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L612)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Sub](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612)


<a id="method-capi_f50f96545e23eaa0"></a>
## `dmtxVector2SubFrom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v1` | `@DmtxVector2` | Minuend vector. † |
| `v2` | `@const_DmtxVector2` | Subtrahend vector. † |

**LMX result type:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2SubFrom ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape [`dmtxVector2SubFrom`](../image.lm2#L1013):**

```lm2
image\barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxvector2.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-47)

Source: [dmtx.h:611](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611) · [dmtx.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L611)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2SubFrom](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611)


<a id="method-capi_55b1ffb777e83f32"></a>
## `dmtxVersion`

### Arguments

No arguments.

**LMX result type:** `@char`.

```c
extern char * dmtxVersion ( void )
```

Use #include to merge the individual .c source files into a single combined file during preprocessing. This allows the project to be organized in files of like-functionality while still keeping a clean namespace. Specifically, internal functions can be static without losing the ability to access them "externally" from the other source files in this list.

**Native result:** `char *`.

**Call shape [`dmtxVersion`](../image.lm2#L1124):**

```lm2
image\barcode\libdmtx\dmtxVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [dmtx.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-89)

Source: [dmtx.c:55](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.c#L55) · [dmtx.h:657](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVersion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)


<a id="method-capi_b51ca44463021d88"></a>
## `getSizeIdxFromSymbolDimension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rows` | `int` | Number of module rows in the symbol. † |
| `cols` | `int` | Number of module columns in the symbol. † |

**LMX result type:** `int`.

```c
extern int getSizeIdxFromSymbolDimension ( int rows , int cols )
```

Retrieve symbol index from rows and columns

**Result:** sizeIdx value

**Call shape [`getSizeIdxFromSymbolDimension`](../image.lm2#L281):**

```lm2
image\barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dmtxsymbol.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-26)

Source: [dmtxsymbol.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L19) · [dmtx.h:645](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645) · [dmtx.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L645)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: getSizeIdxFromSymbolDimension](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)
