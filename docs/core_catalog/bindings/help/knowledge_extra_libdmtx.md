# knowledge_extra:libdmtx — method reference

Pinned source version: `0.7.9 snapshot`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_b9ab17455496c1f0"></a>
## `dmtxByteListBuild`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `storage` | `DmtxByte *` | Parameter of the source C declaration. |
| `capacity` | `int` | Parameter of the source C declaration. |

```c
extern DmtxByteList dmtxByteListBuild ( DmtxByte * storage , int capacity )
```

dmtxbytelist.c

**Native result:** `DmtxByteList`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxByteListBuild(storage := input_storage; capacity := input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:647](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L647) · [dmtx.h:648](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)


<a id="method-capi_3e15c70ff2d76e68"></a>
## `dmtxByteListClear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `DmtxByteList *` | Parameter of the source C declaration. |

```c
extern void dmtxByteListClear ( DmtxByteList * list )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxByteListClear(list := input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:650](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ed4ffd5c707fce5"></a>
## `dmtxByteListCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `DmtxByteList *` | Parameter of the source C declaration. |
| `src` | `const DmtxByteList *` | Parameter of the source C declaration. |
| `passFail` | `DmtxPassFail *` | Parameter of the source C declaration. |

```c
extern void dmtxByteListCopy ( DmtxByteList * dst , const DmtxByteList * src , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxByteListCopy(dst := input_dst; src := input_src; passFail := input_passFail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:652](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be0ed761f58da80f"></a>
## `dmtxByteListHasCapacity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `DmtxByteList *` | Parameter of the source C declaration. |

```c
extern DmtxBoolean dmtxByteListHasCapacity ( DmtxByteList * list )
```

**Native result:** `DmtxBoolean`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxByteListHasCapacity(list := input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:651](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e7ebe8bdf05fd6e"></a>
## `dmtxByteListInit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `DmtxByteList *` | Parameter of the source C declaration. |
| `length` | `int` | Parameter of the source C declaration. |
| `value` | `DmtxByte` | Parameter of the source C declaration. |
| `passFail` | `DmtxPassFail *` | Parameter of the source C declaration. |

```c
extern void dmtxByteListInit ( DmtxByteList * list , int length , DmtxByte value , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxByteListInit(list := input_list; length := input_length; value := input_value; passFail := input_passFail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:649](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a6566c49f31763b6"></a>
## `dmtxByteListPop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `DmtxByteList *` | Parameter of the source C declaration. |
| `passFail` | `DmtxPassFail *` | Parameter of the source C declaration. |

```c
extern DmtxByte dmtxByteListPop ( DmtxByteList * list , DmtxPassFail * passFail )
```

**Native result:** `DmtxByte`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxByteListPop(list := input_list; passFail := input_passFail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:654](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae9ccc1d5c893b30"></a>
## `dmtxByteListPrint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `DmtxByteList *` | Parameter of the source C declaration. |
| `prefix` | `char *` | Parameter of the source C declaration. |

```c
extern void dmtxByteListPrint ( DmtxByteList * list , char * prefix )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxByteListPrint(list := input_list; prefix := input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:655](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_92b20e13cda773b7"></a>
## `dmtxByteListPush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `DmtxByteList *` | Parameter of the source C declaration. |
| `value` | `DmtxByte` | Parameter of the source C declaration. |
| `passFail` | `DmtxPassFail *` | Parameter of the source C declaration. |

```c
extern void dmtxByteListPush ( DmtxByteList * list , DmtxByte value , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxByteListPush(list := input_list; value := input_value; passFail := input_passFail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:653](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7225e271e8875c8"></a>
## `dmtxDecodeCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | Parameter of the source C declaration. |
| `scale` | `int` | Parameter of the source C declaration. |

```c
extern DmtxDecode * dmtxDecodeCreate ( DmtxImage * img , int scale )
```

dmtxdecode.c

Initialize decode struct with default values

**Result:** Initialized DmtxDecode struct

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeCreate(img := input_img; scale := input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxdecode.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L19) · [dmtx.h:570](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L570) · [dmtx.h:571](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L571)


<a id="method-capi_237c9a7a3cd8cfe4"></a>
## `dmtxDecodeCreateDiagnostic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `totalBytes` | `int *` | Parameter of the source C declaration. |
| `headerBytes` | `int *` | Parameter of the source C declaration. |
| `style` | `int` | Parameter of the source C declaration. |

```c
extern unsigned char * dmtxDecodeCreateDiagnostic ( DmtxDecode * dec , int * totalBytes , int * headerBytes , int style )
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(dec := input_dec; totalBytes := input_totalBytes; headerBytes := input_headerBytes; style := input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:580](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1c1dbd849b3b6ff"></a>
## `dmtxDecodeDestroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode * *` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxDecodeDestroy ( DmtxDecode * * dec )
```

Deinitialize decode struct

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeDestroy(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxdecode.c:67](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L67) · [dmtx.h:572](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)


<a id="method-capi_34ad71dea0863802"></a>
## `dmtxDecodeGetCache`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
extern unsigned char * dmtxDecodeGetCache ( DmtxDecode * dec , int x , int y )
```

Returns xxx

**Result:** Scaled pixel offset

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeGetCache(dec := input_dec; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxdecode.c:197](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L197) · [dmtx.h:575](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)


<a id="method-capi_68c8e11bf2195c81"></a>
## `dmtxDecodeGetPixelValue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `channel` | `int` | Parameter of the source C declaration. |
| `value` | `int *` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxDecodeGetPixelValue ( DmtxDecode * dec , int x , int y , int channel , int * value )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeGetPixelValue(dec := input_dec; x := input_x; y := input_y; channel := input_channel; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:576](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13f85e5700306751"></a>
## `dmtxDecodeGetProp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `prop` | `int` | Parameter of the source C declaration. |

```c
extern int dmtxDecodeGetProp ( DmtxDecode * dec , int prop )
```

Get decoding behavior property

**Result:** value

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeGetProp(dec := input_dec; prop := input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxdecode.c:152](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L152) · [dmtx.h:574](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)


<a id="method-capi_eda68b000bd64755"></a>
## `dmtxDecodeMatrixRegion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `reg` | `DmtxRegion *` | Parameter of the source C declaration. |
| `fix` | `int` | Parameter of the source C declaration. |

```c
extern DmtxMessage * dmtxDecodeMatrixRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )
```

Convert fitted Data Matrix region into a decoded message

**Result:** Decoded message

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeMatrixRegion(dec := input_dec; reg := input_reg; fix := input_fix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxdecode.c:323](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L323) · [dmtx.h:577](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)


<a id="method-capi_1773d0f0bb1828b5"></a>
## `dmtxDecodeMosaicRegion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `reg` | `DmtxRegion *` | Parameter of the source C declaration. |
| `fix` | `int` | Parameter of the source C declaration. |

```c
extern DmtxMessage * dmtxDecodeMosaicRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )
```

Convert fitted Data Mosaic region into a decoded message

**Result:** Decoded message

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeMosaicRegion(dec := input_dec; reg := input_reg; fix := input_fix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxdecode.c:420](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L420) · [dmtx.h:579](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)


<a id="method-capi_50075891edf00b90"></a>
## `dmtxDecodePopulatedArray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sizeIdx` | `int` | Parameter of the source C declaration. |
| `msg` | `DmtxMessage *` | Parameter of the source C declaration. |
| `fix` | `int` | Parameter of the source C declaration. |

```c
extern DmtxMessage * dmtxDecodePopulatedArray ( int sizeIdx , DmtxMessage * msg , int fix )
```

Ripped out a part of dmtxDecodeMatrixRegion function to this one to parse own array

**Result:** Decoded message (msg pointer) or NULL in case of failure.

note: You should reaffect msg with the result of this call
since a NULL result means msg gets freed and should not be used anymore.
ex: msg = dmtxDecodePopulatedArray(sizeidx, msg, fix);

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodePopulatedArray(sizeIdx := input_sizeIdx; msg := input_msg; fix := input_fix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxdecode.c:371](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L371) · [dmtx.h:578](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)


<a id="method-capi_4f66f7892ad1395e"></a>
## `dmtxDecodeSetProp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `prop` | `int` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxDecodeSetProp ( DmtxDecode * dec , int prop , int value )
```

Set decoding behavior property

**Result:** DmtxPass | DmtxFail

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDecodeSetProp(dec := input_dec; prop := input_prop; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxdecode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L88) · [dmtx.h:573](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)


<a id="method-capi_61cb6c7fffd4bddf"></a>
## `dmtxDistanceAlongRay2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `const DmtxRay2 *` | Parameter of the source C declaration. |
| `q` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern double dmtxDistanceAlongRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Native result:** `double`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDistanceAlongRay2(r := input_r; q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:620](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9bf6be919f125d2d"></a>
## `dmtxDistanceFromRay2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `const DmtxRay2 *` | Parameter of the source C declaration. |
| `q` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern double dmtxDistanceFromRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Native result:** `double`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxDistanceFromRay2(r := input_r; q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:619](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_45263ec6cfa2e18e"></a>
## `dmtxEncodeCreate`

### Arguments

No arguments.

```c
extern DmtxEncode * dmtxEncodeCreate ( void )
```

dmtxencode.c

Initialize encode struct with default values

**Result:** Initialized DmtxEncode struct

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxEncodeCreate()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dmtxencode.c:24](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L24) · [dmtx.h:558](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L558) · [dmtx.h:559](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L559)


<a id="method-capi_15a8f4fbedf8fb5c"></a>
## `dmtxEncodeDataMatrix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `DmtxEncode *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `s` | `unsigned char *` | Parameter of the source C declaration. |
| `bReaderProgramming` | `DmtxBoolean` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxEncodeDataMatrix ( DmtxEncode * enc , int n , unsigned char * s , DmtxBoolean bReaderProgramming )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMatrix(enc := input_enc; n := input_n; s := input_s; bReaderProgramming := input_bReaderProgramming)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:564](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_01b5a759f523a2c6"></a>
## `dmtxEncodeDataMosaic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `DmtxEncode *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `s` | `unsigned char *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMosaic(enc := input_enc; n := input_n; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxencode.c:263](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L263) · [dmtx.h:568](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)


<a id="method-capi_4aa440bacc989740"></a>
## `dmtxEncodeDestroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `DmtxEncode * *` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxEncodeDestroy ( DmtxEncode * * enc )
```

Deinitialize encode struct

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxEncodeDestroy(enc := input_enc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxencode.c:61](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L61) · [dmtx.h:560](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)


<a id="method-capi_95e595b61076b3d5"></a>
## `dmtxEncodeGetProp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `DmtxEncode *` | Parameter of the source C declaration. |
| `prop` | `int` | Parameter of the source C declaration. |

```c
extern int dmtxEncodeGetProp ( DmtxEncode * enc , int prop )
```

Get encoding behavior property

**Result:** value

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxEncodeGetProp(enc := input_enc; prop := input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxencode.c:137](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L137) · [dmtx.h:562](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)


<a id="method-capi_488b76f6bd9ac52d"></a>
## `dmtxEncodeSetProp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `DmtxEncode *` | Parameter of the source C declaration. |
| `prop` | `int` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxEncodeSetProp ( DmtxEncode * enc , int prop , int value )
```

Set encoding behavior property

**Result:** DmtxPass | DmtxFail

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxEncodeSetProp(enc := input_enc; prop := input_prop; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxencode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L88) · [dmtx.h:561](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)


<a id="method-capi_1ae0e69ff7a5d2c0"></a>
## `dmtxGetBlockDataSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sizeIdx` | `int` | Parameter of the source C declaration. |
| `blockIdx` | `int` | Parameter of the source C declaration. |

```c
extern int dmtxGetBlockDataSize ( int sizeIdx , int blockIdx )
```

Retrieve data size for a specific symbol size and block number

**Result:** Attribute value

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxGetBlockDataSize(sizeIdx := input_sizeIdx; blockIdx := input_blockIdx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxsymbol.c:141](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L141) · [dmtx.h:644](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)


<a id="method-capi_331e3a548b20198f"></a>
## `dmtxGetSymbolAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attribute` | `int` | Parameter of the source C declaration. |
| `sizeIdx` | `int` | Parameter of the source C declaration. |

```c
extern int dmtxGetSymbolAttribute ( int attribute , int sizeIdx )
```

Retrieve property based on symbol size

**Result:** Attribute value

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxGetSymbolAttribute(attribute := input_attribute; sizeIdx := input_sizeIdx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxsymbol.c:40](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L40) · [dmtx.h:643](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)


<a id="method-capi_42365e4ea50f203a"></a>
## `dmtxHasReaderProgramming`

### Arguments

No arguments.

```c
extern DmtxBoolean dmtxHasReaderProgramming ( void )
```

**Native result:** `DmtxBoolean`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxHasReaderProgramming()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dmtx.h:658](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4f56e7c95ae3a32"></a>
## `dmtxImageContainsFloat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | Parameter of the source C declaration. |
| `x` | `double` | coordinate |
| `y` | `double` | coordinate |

```c
extern DmtxBoolean dmtxImageContainsFloat ( DmtxImage * img , double x , double y )
```

Test whether image contains a coordinate expressed in floating points

**Result:** DmtxTrue | DmtxFalse

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageContainsFloat(img := input_img; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtximage.c:379](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L379) · [dmtx.h:606](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)


<a id="method-capi_d4821525b82c4228"></a>
## `dmtxImageContainsInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | Parameter of the source C declaration. |
| `margin` | `int` | width |
| `x` | `int` | coordinate |
| `y` | `int` | coordinate |

```c
extern DmtxBoolean dmtxImageContainsInt ( DmtxImage * img , int margin , int x , int y )
```

Test whether image contains a coordinate expressed in integers

**Result:** DmtxTrue | DmtxFalse

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageContainsInt(img := input_img; margin := input_margin; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtximage.c:359](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L359) · [dmtx.h:605](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)


<a id="method-capi_947bfe090bc035c0"></a>
## `dmtxImageCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pxl` | `unsigned char *` | Parameter of the source C declaration. |
| `width` | `int` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |
| `pack` | `int` | Parameter of the source C declaration. |

```c
extern DmtxImage * dmtxImageCreate ( unsigned char * pxl , int width , int height , int pack )
```

dmtximage.c

XXX

**Result:** XXX

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageCreate(pxl := input_pxl; width := input_width; height := input_height; pack := input_pack)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtximage.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L57) · [dmtx.h:596](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L596) · [dmtx.h:597](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L597)


<a id="method-capi_b4b66f24e900201d"></a>
## `dmtxImageDestroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage * *` | pointer to img location |

```c
extern DmtxPassFail dmtxImageDestroy ( DmtxImage * * img )
```

Free libdmtx image memory

**Result:** DmtxFail | DmtxPass

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageDestroy(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtximage.c:145](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L145) · [dmtx.h:598](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)


<a id="method-capi_a5d2a99909236144"></a>
## `dmtxImageGetByteOffset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | Parameter of the source C declaration. |
| `x` | `int` | coordinate |
| `y` | `int` | coordinate |

```c
extern int dmtxImageGetByteOffset ( DmtxImage * img , int x , int y )
```

Returns pixel offset for image

**Result:** pixel byte offset

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageGetByteOffset(img := input_img; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtximage.c:247](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L247) · [dmtx.h:602](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)


<a id="method-capi_d9b8083b7747732c"></a>
## `dmtxImageGetPixelValue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `channel` | `int` | Parameter of the source C declaration. |
| `value` | `int *` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxImageGetPixelValue ( DmtxImage * img , int x , int y , int channel , int * value )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageGetPixelValue(img := input_img; x := input_x; y := input_y; channel := input_channel; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:603](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dbf5a3fce9eee00e"></a>
## `dmtxImageGetProp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | pointer to image |
| `prop` | `int` | Parameter of the source C declaration. |

```c
extern int dmtxImageGetProp ( DmtxImage * img , int prop )
```

Get image width

**Result:** image width

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageGetProp(img := input_img; prop := input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtximage.c:210](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L210) · [dmtx.h:601](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)


<a id="method-capi_9bc446ebcad97666"></a>
## `dmtxImageSetChannel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | Parameter of the source C declaration. |
| `channelStart` | `int` | Parameter of the source C declaration. |
| `bitsPerChannel` | `int` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxImageSetChannel ( DmtxImage * img , int channelStart , int bitsPerChannel )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageSetChannel(img := input_img; channelStart := input_channelStart; bitsPerChannel := input_bitsPerChannel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:599](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f573d7f515c0e254"></a>
## `dmtxImageSetPixelValue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `channel` | `int` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxImageSetPixelValue ( DmtxImage * img , int x , int y , int channel , int value )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageSetPixelValue(img := input_img; x := input_x; y := input_y; channel := input_channel; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:604](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ca0dafc5897e3fe"></a>
## `dmtxImageSetProp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `DmtxImage *` | pointer to image |
| `prop` | `int` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxImageSetProp ( DmtxImage * img , int prop , int value )
```

Set image property

**Result:** image width

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxImageSetProp(img := input_img; prop := input_prop; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtximage.c:184](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L184) · [dmtx.h:600](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)


<a id="method-capi_c03cec2705390606"></a>
## `dmtxMatrix3Copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m0` | `DmtxMatrix3` | Copy target |
| `m1` | `DmtxMatrix3` | Copy source |

```c
extern void dmtxMatrix3Copy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

dmtxmatrix3.c

Copy matrix contents

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Copy(m0 := input_m0; m1 := input_m1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L17) · [dmtx.h:624](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L624) · [dmtx.h:625](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L625)


<a id="method-capi_63649bda649e8012"></a>
## `dmtxMatrix3Identity`

### Arguments

| Name | Native type | Meaning |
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

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Identity(m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:29](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L29) · [dmtx.h:626](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)


<a id="method-capi_15ca52e08d9342b7"></a>
## `dmtxMatrix3LineSkewSide`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Parameter of the source C declaration. |
| `b0` | `double` | Parameter of the source C declaration. |
| `b1` | `double` | Parameter of the source C declaration. |
| `sz` | `double` | Parameter of the source C declaration. |

```c
extern void dmtxMatrix3LineSkewSide ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Generate side line skew transformation

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSide(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:223](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L223) · [dmtx.h:633](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)


<a id="method-capi_f0facdc64d9636b2"></a>
## `dmtxMatrix3LineSkewSideInv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Parameter of the source C declaration. |
| `b0` | `double` | Parameter of the source C declaration. |
| `b1` | `double` | Parameter of the source C declaration. |
| `sz` | `double` | Parameter of the source C declaration. |

```c
extern void dmtxMatrix3LineSkewSideInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Generate side line skew transformation (inverse)

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:242](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L242) · [dmtx.h:634](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)


<a id="method-capi_d513c255d4a820c9"></a>
## `dmtxMatrix3LineSkewTop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Parameter of the source C declaration. |
| `b0` | `double` | Parameter of the source C declaration. |
| `b1` | `double` | Parameter of the source C declaration. |
| `sz` | `double` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTop(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:167](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L167) · [dmtx.h:631](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)


<a id="method-capi_dfe68026b2ed4295"></a>
## `dmtxMatrix3LineSkewTopInv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Parameter of the source C declaration. |
| `b0` | `double` | Parameter of the source C declaration. |
| `b1` | `double` | Parameter of the source C declaration. |
| `sz` | `double` | Parameter of the source C declaration. |

```c
extern void dmtxMatrix3LineSkewTopInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Generate top line skew transformation (inverse)

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:204](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L204) · [dmtx.h:632](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)


<a id="method-capi_3af9503dcb229e93"></a>
## `dmtxMatrix3Multiply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mOut` | `DmtxMatrix3` | Parameter of the source C declaration. |
| `m0` | `DmtxMatrix3` | Parameter of the source C declaration. |
| `m1` | `DmtxMatrix3` | Parameter of the source C declaration. |

```c
extern void dmtxMatrix3Multiply ( DmtxMatrix3 mOut , DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

Multiply two matrices to create a third

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Multiply(mOut := input_mOut; m0 := input_m0; m1 := input_m1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:261](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L261) · [dmtx.h:635](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)


<a id="method-capi_ee11bca1f4f5cc1b"></a>
## `dmtxMatrix3MultiplyBy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m0` | `DmtxMatrix3` | Parameter of the source C declaration. |
| `m1` | `DmtxMatrix3` | Parameter of the source C declaration. |

```c
extern void dmtxMatrix3MultiplyBy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

Multiply two matrices in place

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3MultiplyBy(m0 := input_m0; m1 := input_m1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:285](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L285) · [dmtx.h:636](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)


<a id="method-capi_a127f70923637aac"></a>
## `dmtxMatrix3Print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Parameter of the source C declaration. |

```c
extern void dmtxMatrix3Print ( DmtxMatrix3 m )
```

Print matrix contents to STDOUT

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Print(m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:343](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L343) · [dmtx.h:639](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)


<a id="method-capi_75bcf077e25771d9"></a>
## `dmtxMatrix3Rotate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `angle` | `double` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Rotate(m := input_m; angle := input_angle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:85](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L85) · [dmtx.h:628](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)


<a id="method-capi_43c2b81dd4cc312e"></a>
## `dmtxMatrix3Scale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `sx` | `double` | Parameter of the source C declaration. |
| `sy` | `double` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Scale(m := input_m; sx := input_sx; sy := input_sy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:119](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L119) · [dmtx.h:629](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)


<a id="method-capi_68ed74521f21ea13"></a>
## `dmtxMatrix3Shear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `shx` | `double` | Parameter of the source C declaration. |
| `shy` | `double` | Parameter of the source C declaration. |

```c
extern void dmtxMatrix3Shear ( DmtxMatrix3 m , double shx , double shy )
```

Generate shear transformation matrix

**Result:** void

| 0    shy  0 |
m = | shx  0    0 |
| 0    0    1 |

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Shear(m := input_m; shx := input_shx; shy := input_shy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:148](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L148) · [dmtx.h:630](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)


<a id="method-capi_36d1c3c63166b090"></a>
## `dmtxMatrix3Translate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `DmtxMatrix3` | Generated matrix |
| `tx` | `double` | Parameter of the source C declaration. |
| `ty` | `double` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Translate(m := input_m; tx := input_tx; ty := input_ty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L57) · [dmtx.h:627](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)


<a id="method-capi_74bde690f89d3b5b"></a>
## `dmtxMatrix3VMultiply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vOut` | `DmtxVector2 *` | Vector (output) |
| `vIn` | `DmtxVector2 *` | Vector (input) |
| `m` | `DmtxMatrix3` | Matrix to be multiplied |

```c
extern int dmtxMatrix3VMultiply ( DmtxVector2 * vOut , DmtxVector2 * vIn , DmtxMatrix3 m )
```

Multiply vector and matrix

**Result:** DmtxPass | DmtxFail

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiply(vOut := input_vOut; vIn := input_vIn; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:300](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L300) · [dmtx.h:637](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)


<a id="method-capi_f8603487c9610a5b"></a>
## `dmtxMatrix3VMultiplyBy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `DmtxVector2 *` | Vector (input and output) |
| `m` | `DmtxMatrix3` | Matrix to be multiplied |

```c
extern int dmtxMatrix3VMultiplyBy ( DmtxVector2 * v , DmtxMatrix3 m )
```

Multiply vector and matrix in place

**Result:** DmtxPass | DmtxFail

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(v := input_v; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmatrix3.c:325](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L325) · [dmtx.h:638](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)


<a id="method-capi_c93e7f2e99869a44"></a>
## `dmtxMessageCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sizeIdx` | `int` | Parameter of the source C declaration. |
| `symbolFormat` | `int` | DmtxFormatMatrix \| DmtxFormatMosaic |

```c
extern DmtxMessage * dmtxMessageCreate ( int sizeIdx , int symbolFormat )
```

dmtxmessage.c

Allocate memory for message

**Result:** Address of allocated memory

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMessageCreate(sizeIdx := input_sizeIdx; symbolFormat := input_symbolFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmessage.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L17) · [dmtx.h:592](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L592) · [dmtx.h:593](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L593)


<a id="method-capi_927a26ee470651e3"></a>
## `dmtxMessageDestroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `msg` | `DmtxMessage * *` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxMessageDestroy ( DmtxMessage * * msg )
```

Free memory previously allocated for message

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxMessageDestroy(msg := input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxmessage.c:75](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L75) · [dmtx.h:594](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)


<a id="method-capi_9606d7e6aba6cb83"></a>
## `dmtxPointAlongRay2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `point` | `DmtxVector2 *` | Parameter of the source C declaration. |
| `r` | `const DmtxRay2 *` | Parameter of the source C declaration. |
| `t` | `double` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxPointAlongRay2 ( DmtxVector2 * point , const DmtxRay2 * r , double t )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxPointAlongRay2(point := input_point; r := input_r; t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:622](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4a228293a0a310b"></a>
## `dmtxRay2Intersect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `point` | `DmtxVector2 *` | Parameter of the source C declaration. |
| `p0` | `const DmtxRay2 *` | Parameter of the source C declaration. |
| `p1` | `const DmtxRay2 *` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxRay2Intersect ( DmtxVector2 * point , const DmtxRay2 * p0 , const DmtxRay2 * p1 )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxRay2Intersect(point := input_point; p0 := input_p0; p1 := input_p1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:621](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4855e518f2adc86"></a>
## `dmtxRegionCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `reg` | `DmtxRegion *` | Parameter of the source C declaration. |

```c
extern DmtxRegion * dmtxRegionCreate ( DmtxRegion * reg )
```

dmtxregion.c

Create copy of existing region struct

**Result:** Initialized DmtxRegion struct

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxRegionCreate(reg := input_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxregion.c:20](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L20) · [dmtx.h:582](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L582) · [dmtx.h:583](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L583)


<a id="method-capi_447baded7695bb22"></a>
## `dmtxRegionDestroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `reg` | `DmtxRegion * *` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxRegionDestroy ( DmtxRegion * * reg )
```

Destroy region struct

**Result:** void

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxRegionDestroy(reg := input_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxregion.c:39](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L39) · [dmtx.h:584](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)


<a id="method-capi_ef01c140b85f1eb8"></a>
## `dmtxRegionFindNext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Pointer to DmtxDecode information struct |
| `timeout` | `DmtxTime *` | Pointer to timeout time (NULL if none) |

```c
extern DmtxRegion * dmtxRegionFindNext ( DmtxDecode * dec , DmtxTime * timeout )
```

Find next barcode region

**Result:** Detected region (if found)

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxRegionFindNext(dec := input_dec; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxregion.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L57) · [dmtx.h:585](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)


<a id="method-capi_259cd10453e5291b"></a>
## `dmtxRegionFindNextDeterministic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Pointer to DmtxDecode information struct |
| `constraint` | `DmtxScanConstraint *` | Pointer to constraint (NULL if no constraints) Constraint is an input/output structure. Limits will be considered independently. Set to zero/null to indicate no-constraint. Actual runtime and iterations, as well as termination reason will be filled in upon return if constraint is non-null. |

```c
extern DmtxRegion * dmtxRegionFindNextDeterministic ( DmtxDecode * dec , DmtxScanConstraint * constraint )
```

Find next barcode region

**Result:** Detected region (if found)

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxRegionFindNextDeterministic(dec := input_dec; constraint := input_constraint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxregion.c:81](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L81) · [dmtx.h:586](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)


<a id="method-capi_a9b465d6566b0973"></a>
## `dmtxRegionScanPixel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Pointer to DmtxDecode information struct |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
extern DmtxRegion * dmtxRegionScanPixel ( DmtxDecode * dec , int x , int y )
```

Scan individual pixel for presence of barcode edge

**Result:** Detected region (if any)

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxRegionScanPixel(dec := input_dec; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxregion.c:140](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L140) · [dmtx.h:587](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)


<a id="method-capi_a703e3047da0d579"></a>
## `dmtxRegionUpdateCorners`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `reg` | `DmtxRegion *` | Parameter of the source C declaration. |
| `p00` | `DmtxVector2` | Parameter of the source C declaration. |
| `p10` | `DmtxVector2` | Parameter of the source C declaration. |
| `p11` | `DmtxVector2` | Parameter of the source C declaration. |
| `p01` | `DmtxVector2` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxRegionUpdateCorners ( DmtxDecode * dec , DmtxRegion * reg , DmtxVector2 p00 , DmtxVector2 p10 , DmtxVector2 p11 , DmtxVector2 p01 )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateCorners(dec := input_dec; reg := input_reg; p00 := input_p00; p10 := input_p10; p11 := input_p11; p01 := input_p01)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:588](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e00a28cafb3bb6ef"></a>
## `dmtxRegionUpdateXfrms`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `DmtxDecode *` | Parameter of the source C declaration. |
| `reg` | `DmtxRegion *` | Parameter of the source C declaration. |

```c
extern DmtxPassFail dmtxRegionUpdateXfrms ( DmtxDecode * dec , DmtxRegion * reg )
```

**Native result:** `DmtxPassFail`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateXfrms(dec := input_dec; reg := input_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:590](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c04bec1efa55465d"></a>
## `dmtxSymbolModuleStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mapping` | `DmtxMessage *` | Parameter of the source C declaration. |
| `sizeIdx` | `int` | Parameter of the source C declaration. |
| `row` | `int` | Parameter of the source C declaration. |
| `col` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxSymbolModuleStatus(mapping := input_mapping; sizeIdx := input_sizeIdx; row := input_row; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxplacemod.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxplacemod.c#L17) · [dmtx.h:641](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L641) · [dmtx.h:642](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L642)


<a id="method-capi_47222952ff8675e3"></a>
## `dmtxTimeAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `DmtxTime` | Parameter of the source C declaration. |
| `msec` | `long` | Parameter of the source C declaration. |

```c
extern DmtxTime dmtxTimeAdd ( DmtxTime t , long msec )
```

Add milliseconds to time t

**Result:** Adjusted time

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxTimeAdd(t := input_t; msec := input_msec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxtime.c:102](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L102) · [dmtx.h:555](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)


<a id="method-capi_349fde8f40c73756"></a>
## `dmtxTimeExceeded`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `timeout` | `DmtxTime` | Parameter of the source C declaration. |

```c
extern int dmtxTimeExceeded ( DmtxTime timeout )
```

Determine whether the received timeout has been exceeded

**Result:** 1 (true) | 0 (false)

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxTimeExceeded(timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxtime.c:132](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L132) · [dmtx.h:556](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)


<a id="method-capi_df5e28a86cfddacc"></a>
## `dmtxTimeNow`

### Arguments

No arguments.

```c
extern DmtxTime dmtxTimeNow ( void )
```

dmtxtime.c

**Native result:** `DmtxTime`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxTimeNow()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dmtx.h:553](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L553) · [dmtx.h:554](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)


<a id="method-capi_452f2bfc5acdc409"></a>
## `dmtxVector2Add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vOut` | `DmtxVector2 *` | Parameter of the source C declaration. |
| `v1` | `const DmtxVector2 *` | Parameter of the source C declaration. |
| `v2` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern DmtxVector2 * dmtxVector2Add ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2Add(vOut := input_vOut; v1 := input_v1; v2 := input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:610](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91c7ef2a7ef6cfcf"></a>
## `dmtxVector2AddTo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v1` | `DmtxVector2 *` | Parameter of the source C declaration. |
| `v2` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern DmtxVector2 * dmtxVector2AddTo ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

dmtxvector2.c

**Native result:** `DmtxVector2 *`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2AddTo(v1 := input_v1; v2 := input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:608](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L608) · [dmtx.h:609](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)


<a id="method-capi_c7c79190f6c24956"></a>
## `dmtxVector2Cross`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v1` | `const DmtxVector2 *` | Parameter of the source C declaration. |
| `v2` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern double dmtxVector2Cross ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `double`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2Cross(v1 := input_v1; v2 := input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:615](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0bf5c967c78049b2"></a>
## `dmtxVector2Dot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v1` | `const DmtxVector2 *` | Parameter of the source C declaration. |
| `v2` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern double dmtxVector2Dot ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `double`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2Dot(v1 := input_v1; v2 := input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:617](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ce0865f63ab68ef"></a>
## `dmtxVector2Mag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern double dmtxVector2Mag ( const DmtxVector2 * v )
```

**Native result:** `double`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2Mag(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:618](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9dba7c51be2d0216"></a>
## `dmtxVector2Norm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern double dmtxVector2Norm ( DmtxVector2 * v )
```

**Native result:** `double`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2Norm(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:616](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_665ebd17ac428e67"></a>
## `dmtxVector2Scale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vOut` | `DmtxVector2 *` | Parameter of the source C declaration. |
| `v` | `const DmtxVector2 *` | Parameter of the source C declaration. |
| `s` | `double` | Parameter of the source C declaration. |

```c
extern DmtxVector2 * dmtxVector2Scale ( DmtxVector2 * vOut , const DmtxVector2 * v , double s )
```

**Native result:** `DmtxVector2 *`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2Scale(vOut := input_vOut; v := input_v; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:614](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11042d47fc00b341"></a>
## `dmtxVector2ScaleBy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `DmtxVector2 *` | Parameter of the source C declaration. |
| `s` | `double` | Parameter of the source C declaration. |

```c
extern DmtxVector2 * dmtxVector2ScaleBy ( DmtxVector2 * v , double s )
```

**Native result:** `DmtxVector2 *`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2ScaleBy(v := input_v; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:613](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_695b6186a4d543bb"></a>
## `dmtxVector2Sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vOut` | `DmtxVector2 *` | Parameter of the source C declaration. |
| `v1` | `const DmtxVector2 *` | Parameter of the source C declaration. |
| `v2` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern DmtxVector2 * dmtxVector2Sub ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2Sub(vOut := input_vOut; v1 := input_v1; v2 := input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:612](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f50f96545e23eaa0"></a>
## `dmtxVector2SubFrom`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v1` | `DmtxVector2 *` | Parameter of the source C declaration. |
| `v2` | `const DmtxVector2 *` | Parameter of the source C declaration. |

```c
extern DmtxVector2 * dmtxVector2SubFrom ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVector2SubFrom(v1 := input_v1; v2 := input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtx.h:611](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55b1ffb777e83f32"></a>
## `dmtxVersion`

### Arguments

No arguments.

```c
extern char * dmtxVersion ( void )
```

Use #include to merge the individual .c source files into a single combined file during preprocessing. This allows the project to be organized in files of like-functionality while still keeping a clean namespace. Specifically, internal functions can be static without losing the ability to access them "externally" from the other source files in this list.

**Native result:** `char *`.

**Call shape:**

```lm2
image\barcode\libdmtx\dmtxVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dmtx.c:55](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.c#L55) · [dmtx.h:657](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)


<a id="method-capi_b51ca44463021d88"></a>
## `getSizeIdxFromSymbolDimension`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rows` | `int` | Parameter of the source C declaration. |
| `cols` | `int` | Parameter of the source C declaration. |

```c
extern int getSizeIdxFromSymbolDimension ( int rows , int cols )
```

Retrieve symbol index from rows and columns

**Result:** sizeIdx value

**Call shape:**

```lm2
image\barcode\libdmtx\getSizeIdxFromSymbolDimension(rows := input_rows; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dmtxsymbol.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L19) · [dmtx.h:645](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)
