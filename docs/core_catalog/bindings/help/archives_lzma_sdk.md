# archives:lzma_sdk — method reference

Pinned source version: `26.06`. License: Public domain with explicit unrestricted SDK permission grant.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_2ad73c6d2b3f9ad9"></a>
## `AesCbc_Decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `numBlocks` | `size_t` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL AesCbc_Decode ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCbc_Decode(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_942b95dff400e6b2"></a>
## `AesCbc_Decode_HW`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `numBlocks` | `size_t` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL AesCbc_Decode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a269f099b0dce42"></a>
## `AesCbc_Decode_HW_256`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `numBlocks` | `size_t` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL AesCbc_Decode_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW_256(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c112a4d19b29c3e"></a>
## `AesCbc_Encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `numBlocks` | `size_t` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL AesCbc_Encode ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCbc_Encode(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27a1ccc3c5d43a84"></a>
## `AesCbc_Encode_HW`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `numBlocks` | `size_t` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL AesCbc_Encode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCbc_Encode_HW(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2676b74105034e19"></a>
## `AesCbc_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `iv` | `const Byte *` | Parameter of the source C declaration. |

```c
void AesCbc_Init ( UInt32 * ivAes , const Byte * iv )
```

ivAes - 16-byte aligned pointer to iv+keyMode+roundKeys sequence: UInt32[AES_NUM_IVMRK_WORDS]

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCbc_Init(ivAes := input_ivAes; iv := input_iv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L27) · [Aes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L28)


<a id="method-capi_20946b57b8db9665"></a>
## `AesCtr_Code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `numBlocks` | `size_t` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL AesCtr_Code ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCtr_Code(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05da4b3a9aca36f0"></a>
## `AesCtr_Code_HW`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `numBlocks` | `size_t` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL AesCtr_Code_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCtr_Code_HW(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0c674a8a37988a6"></a>
## `AesCtr_Code_HW_256`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ivAes` | `UInt32 *` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `numBlocks` | `size_t` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL AesCtr_Code_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\AesCtr_Code_HW_256(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc7b57454c26dcce"></a>
## `AesGenTables`

### Arguments

No arguments.

```c
EXTERN_C_BEGIN void AesGenTables ( void )
```

Call AesGenTables one time before other AES functions

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape:**

```lm2
archive\lzma_sdk\AesGenTables()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [Aes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L13) · [Aes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L14)


<a id="method-capi_7892b6e326a9b602"></a>
## `Aes_SetKey_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `aes` | `UInt32 *` | Parameter of the source C declaration. |
| `key` | `const Byte *` | Parameter of the source C declaration. |
| `keySize` | `unsigned` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL Aes_SetKey_Dec ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\Aes_SetKey_Dec(aes := input_aes; key := input_key; keySize := input_keySize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d846925604349a1c"></a>
## `Aes_SetKey_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `aes` | `UInt32 *` | Parameter of the source C declaration. |
| `key` | `const Byte *` | Parameter of the source C declaration. |
| `keySize` | `unsigned` | Parameter of the source C declaration. |

```c
void Z7_FASTCALL Aes_SetKey_Enc ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\Aes_SetKey_Enc(aes := input_aes; key := input_key; keySize := input_keySize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a840e354f802908e"></a>
## `AlignOffsetAlloc_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CAlignOffsetAlloc *` | Parameter of the source C declaration. |

```c
void AlignOffsetAlloc_CreateVTable ( CAlignOffsetAlloc * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90914f9d3a13ff56"></a>
## `AutoResetEvent_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CAutoResetEvent *` | Parameter of the source C declaration. |
| `signaled` | `int` | Parameter of the source C declaration. |

```c
WRes AutoResetEvent_Create ( CAutoResetEvent * p , int signaled )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\AutoResetEvent_Create(p := input_p; signaled := input_signaled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L173)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_45ec1972e46fec82"></a>
## `AutoResetEvent_CreateNotSignaled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CAutoResetEvent *` | Parameter of the source C declaration. |

```c
WRes AutoResetEvent_CreateNotSignaled ( CAutoResetEvent * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L174)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28d847c3263ec752"></a>
## `AutoResetEvent_OptCreate_And_Reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CAutoResetEvent *` | Parameter of the source C declaration. |

```c
WRes AutoResetEvent_OptCreate_And_Reset ( CAutoResetEvent * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L256)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7fbb0305abbd0f6"></a>
## `Bcj2Dec_Decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CBcj2Dec *` | Parameter of the source C declaration. |

```c
SRes Bcj2Dec_Decode ( CBcj2Dec * p )
```

**Result:** SZ_OK
SZ_ERROR_DATA : if data in 5 starting bytes of BCJ2_STREAM_RC stream are not correct

**Call shape:**

```lm2
archive\lzma_sdk\Bcj2Dec_Decode(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bcj2.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L117) · [Bcj2.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L122)


<a id="method-capi_3e211903061412d0"></a>
## `Bcj2Dec_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CBcj2Dec *` | Parameter of the source C declaration. |

```c
void Bcj2Dec_Init ( CBcj2Dec * p )
```

Note: Bcj2Dec_Init() sets (CBcj2Dec::ip = 0) if (ip != 0) property is required, the caller must set CBcj2Dec::ip after Bcj2Dec_Init()

UInt32 bcj2_stats[256 + 2][2];

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Bcj2Dec_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bcj2.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.c#L14) · [Bcj2.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L110) · [Bcj2.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L114)


<a id="method-capi_8059e7128a56d11b"></a>
## `Bcj2Enc_Encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CBcj2Enc *` | Parameter of the source C declaration. |

```c
void Bcj2Enc_Encode ( CBcj2Enc * p )
```

at exit: p->State < BCJ2_NUM_STREAMS : we need more buffer space for output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : after fully encoded stream

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Bcj2Enc_Encode(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bcj2.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L294) · [Bcj2.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L302)


<a id="method-capi_df1b693f0808e2ca"></a>
## `Bcj2Enc_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CBcj2Enc *` | Parameter of the source C declaration. |

```c
void Bcj2Enc_Init ( CBcj2Enc * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Bcj2Enc_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bcj2.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L291)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eae20e335b424a73"></a>
## `BigAlloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * BigAlloc ( size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\lzma_sdk\BigAlloc(size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_81c2d4af3b85613f"></a>
## `BigFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `void *` | Parameter of the source C declaration. |

```c
void BigFree ( void * address )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\BigFree(address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f66efaa964e1378f"></a>
## `Bt3Zip_MatchFinder_GetMatches`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |
| `distances` | `UInt32 *` | Parameter of the source C declaration. |

```c
UInt32 * Bt3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )
```

**Native result:** `UInt32 *`.

**Call shape:**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(p := input_p; distances := input_distances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L150)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f5de13fc57269c4c"></a>
## `Bt3Zip_MatchFinder_Skip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |
| `num` | `UInt32` | Parameter of the source C declaration. |

```c
void Bt3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(p := input_p; num := input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L153)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c38f24d9a2682f0"></a>
## `Buf_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CBuf *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
int Buf_Create ( CBuf * p , size_t size , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\Buf_Create(p := input_p; size := input_size; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zBuf.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b70b6dc7a2d51c0"></a>
## `Buf_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CBuf *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void Buf_Free ( CBuf * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Buf_Free(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zBuf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63c5cf29c35b6006"></a>
## `Buf_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CBuf *` | Parameter of the source C declaration. |

```c
void Buf_Init ( CBuf * p )
```

7zBuf.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Buf_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zBuf.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.c#L1) · [7zBuf.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L17)


<a id="method-capi_c582f59ae58c28ad"></a>
## `CPU_IsSupported_AES`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_AES ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_AES()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L679)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52cfaa9f009e8a94"></a>
## `CPU_IsSupported_AVX`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_AVX ( void )
```

#define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L638) · [CpuArch.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L680)


<a id="method-capi_a47506ef3bc93ebb"></a>
## `CPU_IsSupported_AVX2`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_AVX2 ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L681)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7824457f35ea9ff"></a>
## `CPU_IsSupported_AVX512F_AVX512VL`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_AVX512F_AVX512VL ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L682)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f04d01dd518d977e"></a>
## `CPU_IsSupported_CMOV`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_CMOV ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_CMOV()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L684)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_95ae6796c331c2a8"></a>
## `CPU_IsSupported_CRC32`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_CRC32 ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRC32()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_565a367ae57cb878"></a>
## `CPU_IsSupported_CRYPTO`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_CRYPTO ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRYPTO()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L699)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8150c777608f132"></a>
## `CPU_IsSupported_NEON`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_NEON ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_NEON()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L696)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c7518aadd760ace"></a>
## `CPU_IsSupported_PageGB`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_PageGB ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_PageGB()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L691)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c05ee90bf75eca6f"></a>
## `CPU_IsSupported_SHA`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_SHA ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a61c69e3932e676"></a>
## `CPU_IsSupported_SHA1`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_SHA1 ( void )
```

BoolInt CPU_IsSupported_SHA3(void) { return z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA1()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)


<a id="method-capi_604b8db1da78dfef"></a>
## `CPU_IsSupported_SHA2`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_SHA2 ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d09769f6217928f5"></a>
## `CPU_IsSupported_SHA512`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_SHA512 ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA512()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9da3ab7cee06be3a"></a>
## `CPU_IsSupported_SSE`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_SSE ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L685)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4af4cf51e493b35e"></a>
## `CPU_IsSupported_SSE2`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_SSE2 ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L686)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ffccfa8f4b710e81"></a>
## `CPU_IsSupported_SSE41`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_SSE41 ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE41()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L688)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb2ed2a38975b3de"></a>
## `CPU_IsSupported_SSSE3`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_SSSE3 ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSSE3()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L687)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8010c6263cdb9338"></a>
## `CPU_IsSupported_VAES_AVX2`

### Arguments

No arguments.

```c
BoolInt CPU_IsSupported_VAES_AVX2 ( void )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L683)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bdf8aa0eb25c6746"></a>
## `Crc64GenerateTable`

### Arguments

No arguments.

```c
EXTERN_C_BEGIN void Z7_FASTCALL Crc64GenerateTable ( void )
```

extern UInt64 g_Crc64Table[];

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\Crc64GenerateTable()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)


<a id="method-capi_d653177390a6a770"></a>
## `Crc64Update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `crc` | `UInt64` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
UInt64 Z7_FASTCALL Crc64Update ( UInt64 crc , const void * data , size_t size )
```

#define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

**Native result:** `UInt64 Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\Crc64Update(crc := input_crc; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)


<a id="method-capi_bbee104113a18a45"></a>
## `CrcCalc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
UInt32 Z7_FASTCALL CrcCalc ( const void * data , size_t size )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\CrcCalc(data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_191acfa161c0b61d"></a>
## `CrcGenerateTable`

### Arguments

No arguments.

```c
void Z7_FASTCALL CrcGenerateTable ( void )
```

Call CrcGenerateTable one time before other CRC functions

**Native result:** `void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\CrcGenerateTable()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)


<a id="method-capi_ab260654a8551074"></a>
## `CrcUpdate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `crc` | `UInt32` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
UInt32 Z7_FASTCALL CrcUpdate ( UInt32 crc , const void * data , size_t size )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\CrcUpdate(crc := input_crc; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f75c164ad7ec90b1"></a>
## `CriticalSection_Delete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cs` | `CCriticalSection *` | Parameter of the source C declaration. |

```c
void CriticalSection_Delete ( CCriticalSection * cs )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\CriticalSection_Delete(cs := input_cs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L247)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c069425a15a5aea"></a>
## `CriticalSection_Enter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cs` | `CCriticalSection *` | Parameter of the source C declaration. |

```c
void CriticalSection_Enter ( CCriticalSection * cs )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\CriticalSection_Enter(cs := input_cs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e29c4cc0e1cc50d"></a>
## `CriticalSection_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CCriticalSection *` | Parameter of the source C declaration. |

```c
WRes CriticalSection_Init ( CCriticalSection * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\CriticalSection_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L187)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_154423e34bfa02f4"></a>
## `CriticalSection_Leave`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cs` | `CCriticalSection *` | Parameter of the source C declaration. |

```c
void CriticalSection_Leave ( CCriticalSection * cs )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\CriticalSection_Leave(cs := input_cs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_144eadfc0744a1b0"></a>
## `Delta_Decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `Byte *` | Parameter of the source C declaration. |
| `delta` | `unsigned` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |

```c
void Delta_Decode ( Byte * state , unsigned delta , Byte * data , SizeT size )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Delta_Decode(state := input_state; delta := input_delta; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Delta.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc446e375607c66a"></a>
## `Delta_Encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `Byte *` | Parameter of the source C declaration. |
| `delta` | `unsigned` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |

```c
void Delta_Encode ( Byte * state , unsigned delta , Byte * data , SizeT size )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Delta_Encode(state := input_state; delta := input_delta; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Delta.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5ff9fe9acfe68f4"></a>
## `Delta_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `Byte *` | Parameter of the source C declaration. |

```c
EXTERN_C_BEGIN void Delta_Init ( Byte * state )
```

Delta.h -- Delta converter 2023-03-03 : Igor Pavlov : Public domain

Delta.c -- Delta converter
2021-02-09 : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape:**

```lm2
archive\lzma_sdk\Delta_Init(state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Delta.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.c#L1) · [Delta.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L1) · [Delta.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L13)


<a id="method-capi_c48af674e304c716"></a>
## `DynBuf_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CDynBuf *` | Parameter of the source C declaration. |

```c
void DynBuf_Construct ( CDynBuf * p )
```

7zBuf2.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\DynBuf_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zBuf2.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf2.c#L1) · [7zBuf.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L28)


<a id="method-capi_80f32b08facb9c83"></a>
## `DynBuf_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CDynBuf *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void DynBuf_Free ( CDynBuf * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\DynBuf_Free(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zBuf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14104f65dd6358ab"></a>
## `DynBuf_SeekToBeg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CDynBuf *` | Parameter of the source C declaration. |

```c
void DynBuf_SeekToBeg ( CDynBuf * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\DynBuf_SeekToBeg(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zBuf.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_98a720ba8fdfaefb"></a>
## `DynBuf_Write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CDynBuf *` | Parameter of the source C declaration. |
| `buf` | `const Byte *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
int DynBuf_Write ( CDynBuf * p , const Byte * buf , size_t size , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\DynBuf_Write(p := input_p; buf := input_buf; size := input_size; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zBuf.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_019441e4d53cf820"></a>
## `Event_Close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CEvent *` | Parameter of the source C declaration. |

```c
WRes Event_Close ( CEvent * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Event_Close(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L218)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a6c750fdea97b767"></a>
## `Event_Reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CEvent *` | Parameter of the source C declaration. |

```c
WRes Event_Reset ( CEvent * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Event_Reset(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L170)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_42860ba0a64c2595"></a>
## `Event_Set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CEvent *` | Parameter of the source C declaration. |

```c
WRes Event_Set ( CEvent * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Event_Set(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ccd7fff138dfe5b"></a>
## `Event_Wait`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CEvent *` | Parameter of the source C declaration. |

```c
WRes Event_Wait ( CEvent * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Event_Wait(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ae921a255d716a5"></a>
## `FileInStream_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CFileInStream *` | Parameter of the source C declaration. |

```c
void FileInStream_CreateVTable ( CFileInStream * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\FileInStream_CreateVTable(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5c38d8c75813511"></a>
## `FileOutStream_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CFileOutStream *` | Parameter of the source C declaration. |

```c
void FileOutStream_CreateVTable ( CFileOutStream * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\FileOutStream_CreateVTable(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba03e4c3ec966d20"></a>
## `FileSeqInStream_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CFileSeqInStream *` | Parameter of the source C declaration. |

```c
void FileSeqInStream_CreateVTable ( CFileSeqInStream * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\FileSeqInStream_CreateVTable(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfcf00c1bb1e0d60"></a>
## `File_Close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |

```c
WRes File_Close ( CSzFile * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\File_Close(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cef4c69fcb86a3ed"></a>
## `File_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |

```c
void File_Construct ( CSzFile * p )
```

ReadFile and WriteFile functions in Windows have BUG: If you Read or Write 64MB or more (probably min_failure_size = 64MB - 32KB + 1) from/to Network file, it returns ERROR_NO_SYSTEM_RESOURCES (Insufficient system resources exist to complete the requested service). Probably in some version of Windows there are problems with other sizes: for 32 MB (maybe also for 16 MB). And message can be "Network connection was lost"

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\File_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.c#L26) · [7zFile.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L37)


<a id="method-capi_1c281f14de85fefe"></a>
## `File_GetLength`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |
| `length` | `UInt64 *` | Parameter of the source C declaration. |

```c
WRes File_GetLength ( CSzFile * p , UInt64 * length )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\File_GetLength(p := input_p; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_88b7ec68c55a7bc7"></a>
## `File_Read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t *` | Parameter of the source C declaration. |

```c
WRes File_Read ( CSzFile * p , void * data , size_t * size )
```

reads max(*size, remain file's size) bytes

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\File_Read(p := input_p; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L48) · [7zFile.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L49)


<a id="method-capi_8adcec46ac4d9fed"></a>
## `File_Seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |
| `pos` | `Int64 *` | Parameter of the source C declaration. |
| `origin` | `ESzSeek` | Parameter of the source C declaration. |

```c
WRes File_Seek ( CSzFile * p , Int64 * pos , ESzSeek origin )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\File_Seek(p := input_p; pos := input_pos; origin := input_origin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ac31661116890ca"></a>
## `File_Write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t *` | Parameter of the source C declaration. |

```c
WRes File_Write ( CSzFile * p , const void * data , size_t * size )
```

writes *size bytes

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\File_Write(p := input_p; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L51) · [7zFile.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L52)


<a id="method-capi_76e59a883c275a6a"></a>
## `GetMatchesSpec1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lenLimit` | `UInt32` | Parameter of the source C declaration. |
| `curMatch` | `UInt32` | Parameter of the source C declaration. |
| `pos` | `UInt32` | Parameter of the source C declaration. |
| `buffer` | `const Byte *` | Parameter of the source C declaration. |
| `son` | `CLzRef *` | Parameter of the source C declaration. |
| `_cyclicBufferPos` | `size_t` | Parameter of the source C declaration. |
| `_cyclicBufferSize` | `UInt32` | Parameter of the source C declaration. |
| `_cutValue` | `UInt32` | Parameter of the source C declaration. |
| `distances` | `UInt32 *` | Parameter of the source C declaration. |
| `maxLen` | `UInt32` | Parameter of the source C declaration. |

```c
UInt32 * GetMatchesSpec1 ( UInt32 lenLimit , UInt32 curMatch , UInt32 pos , const Byte * buffer , CLzRef * son , size_t _cyclicBufferPos , UInt32 _cyclicBufferSize , UInt32 _cutValue , UInt32 * distances , UInt32 maxLen )
```

**Native result:** `UInt32 *`.

**Call shape:**

```lm2
archive\lzma_sdk\GetMatchesSpec1(lenLimit := input_lenLimit; curMatch := input_curMatch; pos := input_pos; buffer := input_buffer; son := input_son; _cyclicBufferPos := input__cyclicBufferPos; _cyclicBufferSize := input__cyclicBufferSize; _cutValue := input__cutValue; distances := input_distances; maxLen := input_maxLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_231a075e47eb45ea"></a>
## `HandlePtr_Close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `HANDLE *` | Parameter of the source C declaration. |

```c
Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes HandlePtr_Close ( HANDLE * h )
```

#pragma message(" ==== _GNU_SOURCE set") we need _GNU_SOURCE for cpu_set_t, if we compile for MUSL

**Native result:** `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\HandlePtr_Close(h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L21) · [Threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L41)


<a id="method-capi_0e9f6d0a4fac6cf0"></a>
## `Handle_WaitObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `HANDLE` | Parameter of the source C declaration. |

```c
WRes Handle_WaitObject ( HANDLE h )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Handle_WaitObject(h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d5cb52426b75b50"></a>
## `Hc3Zip_MatchFinder_GetMatches`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |
| `distances` | `UInt32 *` | Parameter of the source C declaration. |

```c
UInt32 * Hc3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )
```

**Native result:** `UInt32 *`.

**Call shape:**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(p := input_p; distances := input_distances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L151)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3dc5590b434607c3"></a>
## `Hc3Zip_MatchFinder_Skip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |
| `num` | `UInt32` | Parameter of the source C declaration. |

```c
void Hc3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(p := input_p; num := input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L154)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c92c38cdfc7401b4"></a>
## `HeapSort`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `UInt32 *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
EXTERN_C_BEGIN void Z7_FASTCALL HeapSort ( UInt32 * p , size_t size )
```

Sort.h -- Sort functions : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\HeapSort(p := input_p; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sort.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L1) · [Sort.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L11)


<a id="method-capi_9230b9fb3288f6ac"></a>
## `InFile_Open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
WRes InFile_Open ( CSzFile * p , const char * name )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\InFile_Open(p := input_p; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9e19c1fd3036a0a"></a>
## `InFile_OpenW`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |
| `name` | `const WCHAR *` | Parameter of the source C declaration. |

```c
WRes InFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\InFile_OpenW(p := input_p; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b50c3dff15bacb2e"></a>
## `InterlockedDecrement`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `addend` | `LONG volatile *` | Parameter of the source C declaration. |

```c
LONG InterlockedDecrement ( LONG volatile * addend )
```

**Native result:** `LONG`.

**Call shape:**

```lm2
archive\lzma_sdk\InterlockedDecrement(addend := input_addend)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8619afe34679b9b0"></a>
## `InterlockedIncrement`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `addend` | `LONG volatile *` | Parameter of the source C declaration. |

```c
LONG InterlockedIncrement ( LONG volatile * addend )
```

**Native result:** `LONG`.

**Call shape:**

```lm2
archive\lzma_sdk\InterlockedIncrement(addend := input_addend)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c8db74485af222b"></a>
## `LoadSecurityDlls`

### Arguments

No arguments.

```c
void LoadSecurityDlls ( void )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LoadSecurityDlls()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [DllSecur.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_601d0a1570807f6a"></a>
## `LookInStream_LookRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t *` | Parameter of the source C declaration. |

```c
SRes LookInStream_LookRead ( ILookInStreamPtr stream , void * buf , size_t * size )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LookInStream_LookRead(stream := input_stream; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zTypes.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L402)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d8f69b62c82dc20"></a>
## `LookInStream_Read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
SRes LookInStream_Read ( ILookInStreamPtr stream , void * buf , size_t size )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LookInStream_Read(stream := input_stream; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zTypes.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L407)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56f634c61f74c9bb"></a>
## `LookInStream_Read2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `errorType` | `SRes` | Parameter of the source C declaration. |

```c
SRes LookInStream_Read2 ( ILookInStreamPtr stream , void * buf , size_t size , SRes errorType )
```

reads via ILookInStream::Read

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LookInStream_Read2(stream := input_stream; buf := input_buf; size := input_size; errorType := input_errorType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zTypes.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L405) · [7zTypes.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L406)


<a id="method-capi_abcac241f253cb48"></a>
## `LookInStream_SeekTo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Parameter of the source C declaration. |
| `offset` | `UInt64` | Parameter of the source C declaration. |

```c
SRes LookInStream_SeekTo ( ILookInStreamPtr stream , UInt64 offset )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LookInStream_SeekTo(stream := input_stream; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zTypes.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L403)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e185c0c5cb4c4dcc"></a>
## `LookToRead2_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLookToRead2 *` | Parameter of the source C declaration. |
| `lookahead` | `int` | Parameter of the source C declaration. |

```c
void LookToRead2_CreateVTable ( CLookToRead2 * p , int lookahead )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LookToRead2_CreateVTable(p := input_p; lookahead := input_lookahead)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zTypes.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L423)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83e70464d4cc3ad9"></a>
## `LzFindPrepare`

### Arguments

No arguments.

```c
void LzFindPrepare ( void )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LzFindPrepare()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [LzFind.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2564707aa1fc50d4"></a>
## `Lzma2DecMtProps_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2DecMtProps *` | Parameter of the source C declaration. |

```c
void Lzma2DecMtProps_Init ( CLzma2DecMtProps * p )
```

init to single-thread mode

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2DecMtProps_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L24) · [Lzma2DecMt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L25)


<a id="method-capi_74f1966981851baf"></a>
## `Lzma2DecMt_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocMid` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
CLzma2DecMtHandle Lzma2DecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

**Native result:** `CLzma2DecMtHandle`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Create(alloc := input_alloc; allocMid := input_allocMid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L43) · [Lzma2DecMt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L45)


<a id="method-capi_69d76e2ac2570be0"></a>
## `Lzma2DecMt_Decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Parameter of the source C declaration. |
| `prop` | `Byte` | Parameter of the source C declaration. |
| `props` | `const CLzma2DecMtProps *` | Parameter of the source C declaration. |
| `outStream` | `ISeqOutStreamPtr` | Parameter of the source C declaration. |
| `outDataSize` | `const UInt64 *` | Parameter of the source C declaration. |
| `finishMode` | `int` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `inProcessed` | `UInt64 *` | Parameter of the source C declaration. |
| `isMT` | `int *` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |

```c
SRes Lzma2DecMt_Decode ( CLzma2DecMtHandle p , Byte prop , const CLzma2DecMtProps * props , ISeqOutStreamPtr outStream , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream , UInt64 * inProcessed , int * isMT , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Decode(p := input_p; prop := input_prop; props := input_props; outStream := input_outStream; outDataSize := input_outDataSize; finishMode := input_finishMode; inStream := input_inStream; inProcessed := input_inProcessed; isMT := input_isMT; progress := input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6cceee999a5a539"></a>
## `Lzma2DecMt_Destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Parameter of the source C declaration. |

```c
void Lzma2DecMt_Destroy ( CLzma2DecMtHandle p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Destroy(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7421b40f79c0dbc"></a>
## `Lzma2DecMt_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Parameter of the source C declaration. |
| `prop` | `Byte` | Parameter of the source C declaration. |
| `props` | `const CLzma2DecMtProps *` | Parameter of the source C declaration. |
| `outDataSize` | `const UInt64 *` | Parameter of the source C declaration. |
| `finishMode` | `int` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |

```c
SRes Lzma2DecMt_Init ( CLzma2DecMtHandle pp , Byte prop , const CLzma2DecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Init(pp := input_pp; prop := input_prop; props := input_props; outDataSize := input_outDataSize; finishMode := input_finishMode; inStream := input_inStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f776b3e127290b3f"></a>
## `Lzma2DecMt_Read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Parameter of the source C declaration. |
| `data` | `Byte *` | Parameter of the source C declaration. |
| `outSize` | `size_t *` | Parameter of the source C declaration. |
| `inStreamProcessed` | `UInt64 *` | Parameter of the source C declaration. |

```c
SRes Lzma2DecMt_Read ( CLzma2DecMtHandle pp , Byte * data , size_t * outSize , UInt64 * inStreamProcessed )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Read(pp := input_pp; data := input_data; outSize := input_outSize; inStreamProcessed := input_inStreamProcessed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4215bfaa6c8fa089"></a>
## `Lzma2Dec_Allocate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2Dec *` | Parameter of the source C declaration. |
| `prop` | `Byte` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes Lzma2Dec_Allocate ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Dec_Allocate(p := input_p; prop := input_prop; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Dec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e732bab9cfc1b56"></a>
## `Lzma2Dec_AllocateProbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2Dec *` | Parameter of the source C declaration. |
| `prop` | `Byte` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes Lzma2Dec_AllocateProbs ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Dec_AllocateProbs(p := input_p; prop := input_prop; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Dec.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ad8be639ead7ed24"></a>
## `Lzma2Dec_DecodeToBuf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2Dec *` | Parameter of the source C declaration. |
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `finishMode` | `ELzmaFinishMode` | Parameter of the source C declaration. |
| `status` | `ELzmaStatus *` | Parameter of the source C declaration. |

```c
SRes Lzma2Dec_DecodeToBuf ( CLzma2Dec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToBuf(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Dec.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33284b84197f5bcf"></a>
## `Lzma2Dec_DecodeToDic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2Dec *` | Parameter of the source C declaration. |
| `dicLimit` | `SizeT` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `finishMode` | `ELzmaFinishMode` | Parameter of the source C declaration. |
| `status` | `ELzmaStatus *` | Parameter of the source C declaration. |

```c
SRes Lzma2Dec_DecodeToDic ( CLzma2Dec * p , SizeT dicLimit , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

finishMode: It has meaning only if the decoding reaches output limit (*destLen or dicLimit). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

**Result:** SZ_OK
status:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
LZMA_STATUS_NEEDS_MORE_INPUT
SZ_ERROR_DATA - Data error

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToDic(p := input_p; dicLimit := input_dicLimit; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Dec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L34) · [Lzma2Dec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L49)


<a id="method-capi_4454b1bca4fa2361"></a>
## `Lzma2Dec_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2Dec *` | Parameter of the source C declaration. |

```c
void Lzma2Dec_Init ( CLzma2Dec * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Dec_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Dec.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af80a79fc8a3bcc2"></a>
## `Lzma2Dec_Parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2Dec *` | Parameter of the source C declaration. |
| `outSize` | `SizeT` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `checkFinishBlock` | `int` | Parameter of the source C declaration. |

```c
ELzma2ParseStatus Lzma2Dec_Parse ( CLzma2Dec * p , SizeT outSize , const Byte * src , SizeT * srcLen , int checkFinishBlock )
```

**Native result:** `ELzma2ParseStatus`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Dec_Parse(p := input_p; outSize := input_outSize; src := input_src; srcLen := input_srcLen; checkFinishBlock := input_checkFinishBlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Dec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8abfc8ac2ef4898"></a>
## `Lzma2Decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `prop` | `Byte` | Parameter of the source C declaration. |
| `finishMode` | `ELzmaFinishMode` | Parameter of the source C declaration. |
| `status` | `ELzmaStatus *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes Lzma2Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , Byte prop , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )
```

finishMode: It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

**Result:** SZ_OK
status:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
SZ_ERROR_DATA - Data error
SZ_ERROR_MEM  - Memory allocation error
SZ_ERROR_UNSUPPORTED - Unsupported properties
SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Decode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; prop := input_prop; finishMode := input_finishMode; status := input_status; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Dec.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L99) · [Lzma2Dec.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L116)


<a id="method-capi_e2b0589698563d9d"></a>
## `Lzma2EncProps_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2EncProps *` | Parameter of the source C declaration. |

```c
void Lzma2EncProps_Init ( CLzma2EncProps * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2EncProps_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51f8e6813c822bd5"></a>
## `Lzma2EncProps_Normalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2EncProps *` | Parameter of the source C declaration. |

```c
void Lzma2EncProps_Normalize ( CLzma2EncProps * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2EncProps_Normalize(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_756b24afadc650b9"></a>
## `Lzma2Enc_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocBig` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
CLzma2EncHandle Lzma2Enc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

Z7_DECLARE_HANDLE(CLzma2EncHandle)

**Native result:** `CLzma2EncHandle`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Enc_Create(alloc := input_alloc; allocBig := input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L42) · [Lzma2Enc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L44)


<a id="method-capi_c0d11dec3f9aa958"></a>
## `Lzma2Enc_Destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | Parameter of the source C declaration. |

```c
void Lzma2Enc_Destroy ( CLzma2EncHandle p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Enc_Destroy(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbff482c048867b0"></a>
## `Lzma2Enc_Encode2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | Parameter of the source C declaration. |
| `outStream` | `ISeqOutStreamPtr` | Parameter of the source C declaration. |
| `outBuf` | `Byte *` | Parameter of the source C declaration. |
| `outBufSize` | `size_t *` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `inData` | `const Byte *` | Parameter of the source C declaration. |
| `inDataSize` | `size_t` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |

```c
SRes Lzma2Enc_Encode2 ( CLzma2EncHandle p , ISeqOutStreamPtr outStream , Byte * outBuf , size_t * outBufSize , ISeqInStreamPtr inStream , const Byte * inData , size_t inDataSize , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Enc_Encode2(p := input_p; outStream := input_outStream; outBuf := input_outBuf; outBufSize := input_outBufSize; inStream := input_inStream; inData := input_inData; inDataSize := input_inDataSize; progress := input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_151d319bdff3ecf1"></a>
## `Lzma2Enc_SetDataSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | Parameter of the source C declaration. |
| `expectedDataSiize` | `UInt64` | Parameter of the source C declaration. |

```c
void Lzma2Enc_SetDataSize ( CLzma2EncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Enc_SetDataSize(p := input_p; expectedDataSiize := input_expectedDataSiize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca29934f029a232d"></a>
## `Lzma2Enc_SetProps`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | Parameter of the source C declaration. |
| `props` | `const CLzma2EncProps *` | Parameter of the source C declaration. |

```c
SRes Lzma2Enc_SetProps ( CLzma2EncHandle p , const CLzma2EncProps * props )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Enc_SetProps(p := input_p; props := input_props)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebd4f68894271d78"></a>
## `Lzma2Enc_WriteProperties`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | Parameter of the source C declaration. |

```c
Byte Lzma2Enc_WriteProperties ( CLzma2EncHandle p )
```

**Native result:** `Byte`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma2Enc_WriteProperties(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1342c6a681d7eaa"></a>
## `Lzma86_Decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |

```c
SRes Lzma86_Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen )
```

Lzma86_Decode: In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma86_Decode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma86.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L89) · [Lzma86.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L107)


<a id="method-capi_85de16af4b40dca2"></a>
## `Lzma86_Encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `size_t *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `size_t` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `dictSize` | `UInt32` | Parameter of the source C declaration. |
| `filterMode` | `int` | Parameter of the source C declaration. |

```c
SRes Lzma86_Encode ( Byte * dest , size_t * destLen , const Byte * src , size_t srcLen , int level , UInt32 dictSize , int filterMode )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma86_Encode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; level := input_level; dictSize := input_dictSize; filterMode := input_filterMode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma86.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41feba63899392cc"></a>
## `Lzma86_GetUnpackSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT` | Parameter of the source C declaration. |
| `unpackSize` | `UInt64 *` | Parameter of the source C declaration. |

```c
SRes Lzma86_GetUnpackSize ( const Byte * src , SizeT srcLen , UInt64 * unpackSize )
```

Lzma86_GetUnpackSize: In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Lzma86_GetUnpackSize(src := input_src; srcLen := input_srcLen; unpackSize := input_unpackSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma86.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L75) · [Lzma86.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L87)


<a id="method-capi_dbb5fe3d0f1a2708"></a>
## `LzmaCompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `unsigned char *` | Parameter of the source C declaration. |
| `destLen` | `size_t *` | Parameter of the source C declaration. |
| `src` | `const unsigned char *` | Parameter of the source C declaration. |
| `srcLen` | `size_t` | Parameter of the source C declaration. |
| `outProps` | `unsigned char *` | Parameter of the source C declaration. |
| `outPropsSize` | `size_t *` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `dictSize` | `unsigned` | Parameter of the source C declaration. |
| `lc` | `int` | Parameter of the source C declaration. |
| `lp` | `int` | Parameter of the source C declaration. |
| `pb` | `int` | Parameter of the source C declaration. |
| `fb` | `int` | Parameter of the source C declaration. |
| `numThreads` | `int` | Parameter of the source C declaration. |

```c
EXTERN_C_BEGIN Z7_STDAPI LzmaCompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , size_t srcLen , unsigned char * outProps , size_t * outPropsSize , int level , unsigned dictSize , int lc , int lp , int pb , int fb , int numThreads )
```

LzmaCompress ------------

outPropsSize -
In:  the pointer to the size of outProps buffer; *outPropsSize = LZMA_PROPS_SIZE = 5.
Out: the pointer to the size of written properties in outProps buffer; *outPropsSize = LZMA_PROPS_SIZE = 5.

LZMA Encoder will use defult values for any parameter, if it is
-1  for any from: level, loc, lp, pb, fb, numThreads
0  for dictSize

level - compression level: 0 <= level <= 9;

level dictSize algo  fb
0:    64 KB   0    32
1:   256 KB   0    32
2:     1 MB   0    32
3:     4 MB   0    32
4:    16 MB   0    32
5:    16 MB   1    32
6:    32 MB   1    32
7:    32 MB   1    64
8:    64 MB   1    64
9:    64 MB   1    64

The default value for "level" is 5.

algo = 0 means fast method
algo = 1 means normal method

dictSize - The dictionary size in bytes. The maximum value is
128 MB = (1 << 27) bytes for 32-bit version
1 GB = (1 << 30) bytes for 64-bit version
The default value is 16 MB = (1 << 24) bytes.
It's recommended to use the dictionary that is larger than 4 KB and
that can be calculated as (1 << N) or (3 << N) sizes.

lc - The number of literal context bits (high bits of previous literal).
It can be in the range from 0 to 8. The default value is 3.
Sometimes lc=4 gives the gain for big files.

lp - The number of literal pos bits (low bits of current position for literals).
It can be in the range from 0 to 4. The default value is 0.
The lp switch is intended for periodical data when the period is equal to 2^lp.
For example, for 32-bit (4 bytes) periodical data you can use lp=2. Often it's
better to set lc=0, if you change lp switch.

pb - The number of pos bits (low bits of current position).
It can be in the range from 0 to 4. The default value is 2.
The pb switch is intended for periodical data when the period is equal 2^pb.

fb - Word size (the number of fast bytes).
It can be in the range from 5 to 273. The default value is 32.
Usually, a big number gives a little bit better compression ratio and
slower compression process.

numThreads - The number of thereads. 1 or 2. The default value is 2.
Fast mode (algo = 0) can use only 1 thread.

In:
dest     - output data buffer
destLen  - output data buffer size
src      - input data
srcLen   - input data size
Out:
destLen  - processed output size

**Result:** SZ_OK               - OK
SZ_ERROR_MEM        - Memory allocation error
SZ_ERROR_PARAM      - Incorrect paramater
SZ_ERROR_OUTPUT_EOF - output buffer overflow
SZ_ERROR_THREAD     - errors in multithreading functions (only for Mt version)

**Call shape:**

```lm2
archive\lzma_sdk\LzmaCompress(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; outProps := input_outProps; outPropsSize := input_outPropsSize; level := input_level; dictSize := input_dictSize; lc := input_lc; lp := input_lp; pb := input_pb; fb := input_fb; numThreads := input_numThreads)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaLib.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L28) · [LzmaLib.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L103)


<a id="method-capi_38050a1c80788e0f"></a>
## `LzmaDec_Allocate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaDec *` | Parameter of the source C declaration. |
| `props` | `const Byte *` | Parameter of the source C declaration. |
| `propsSize` | `unsigned` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes LzmaDec_Allocate ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaDec_Allocate(p := input_p; props := input_props; propsSize := input_propsSize; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfa5133ef6dbb568"></a>
## `LzmaDec_AllocateProbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaDec *` | Parameter of the source C declaration. |
| `props` | `const Byte *` | Parameter of the source C declaration. |
| `propsSize` | `unsigned` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes LzmaDec_AllocateProbs ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

There are two variants to allocate state for Dictionary Interface: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs You can use variant 2, if you set dictionary buffer manually. For Buffer Interface you must always use variant 1.

LzmaDec_Allocate* can return:
SZ_OK
SZ_ERROR_MEM         - Memory allocation error
SZ_ERROR_UNSUPPORTED - Unsupported properties

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaDec_AllocateProbs(p := input_p; props := input_props; propsSize := input_propsSize; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L128) · [LzmaDec.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L140)


<a id="method-capi_ee6c3eba5faf4fa7"></a>
## `LzmaDec_DecodeToBuf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaDec *` | Parameter of the source C declaration. |
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `finishMode` | `ELzmaFinishMode` | Parameter of the source C declaration. |
| `status` | `ELzmaStatus *` | Parameter of the source C declaration. |

```c
SRes LzmaDec_DecodeToBuf ( CLzmaDec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

It's zlib-like interface. See LzmaDec_DecodeToDic description for information about STEPS and return results, but you must use LzmaDec_DecodeToBuf instead of LzmaDec_DecodeToDic and you don't need to work with CLzmaDec variables manually.

finishMode:
It has meaning only if the decoding reaches output limit (*destLen).
LZMA_FINISH_ANY - Decode just destLen bytes.
LZMA_FINISH_END - Stream must be finished after (*destLen).

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToBuf(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L194) · [LzmaDec.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L205)


<a id="method-capi_ab84a067825a1aa5"></a>
## `LzmaDec_DecodeToDic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaDec *` | Parameter of the source C declaration. |
| `dicLimit` | `SizeT` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `finishMode` | `ELzmaFinishMode` | Parameter of the source C declaration. |
| `status` | `ELzmaStatus *` | Parameter of the source C declaration. |

```c
SRes LzmaDec_DecodeToDic ( CLzmaDec * p , SizeT dicLimit , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

LzmaDec_DecodeToDic

The decoding to internal dictionary buffer (CLzmaDec::dic).
You must manually update CLzmaDec::dicPos, if it reaches CLzmaDec::dicBufSize !!!

finishMode:
It has meaning only if the decoding reaches output limit (dicLimit).
LZMA_FINISH_ANY - Decode just dicLimit bytes.
LZMA_FINISH_END - Stream must be finished after dicLimit.

**Result:** SZ_OK
status:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
LZMA_STATUS_NEEDS_MORE_INPUT
LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
SZ_ERROR_DATA - Data error
SZ_ERROR_FAIL - Some unexpected error: internal error of code, memory corruption or hardware failure

**Call shape:**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToDic(p := input_p; dicLimit := input_dicLimit; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L167) · [LzmaDec.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L188)


<a id="method-capi_5a1efea6cb596ca7"></a>
## `LzmaDec_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaDec *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void LzmaDec_Free ( CLzmaDec * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaDec_Free(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0d7cab883232dacf"></a>
## `LzmaDec_FreeProbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaDec *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void LzmaDec_FreeProbs ( CLzmaDec * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaDec_FreeProbs(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0a58eb6bf2125ca"></a>
## `LzmaDec_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaDec *` | Parameter of the source C declaration. |

```c
void LzmaDec_Init ( CLzmaDec * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaDec_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_10053ab7084b6456"></a>
## `LzmaDecode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `propData` | `const Byte *` | Parameter of the source C declaration. |
| `propSize` | `unsigned` | Parameter of the source C declaration. |
| `finishMode` | `ELzmaFinishMode` | Parameter of the source C declaration. |
| `status` | `ELzmaStatus *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes LzmaDecode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , const Byte * propData , unsigned propSize , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )
```

LzmaDecode

finishMode:
It has meaning only if the decoding reaches output limit (*destLen).
LZMA_FINISH_ANY - Decode just destLen bytes.
LZMA_FINISH_END - Stream must be finished after (*destLen).

**Result:** SZ_OK
status:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
SZ_ERROR_DATA - Data error
SZ_ERROR_MEM  - Memory allocation error
SZ_ERROR_UNSUPPORTED - Unsupported properties
SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).
SZ_ERROR_FAIL - Some unexpected error: internal error of code, memory corruption or hardware failure

**Call shape:**

```lm2
archive\lzma_sdk\LzmaDecode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; propData := input_propData; propSize := input_propSize; finishMode := input_finishMode; status := input_status; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L211) · [LzmaDec.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L231)


<a id="method-capi_aa6ea01878db3f15"></a>
## `LzmaEncProps_GetDictSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `props2` | `const CLzmaEncProps *` | Parameter of the source C declaration. |

```c
UInt32 LzmaEncProps_GetDictSize ( const CLzmaEncProps * props2 )
```

**Native result:** `UInt32`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEncProps_GetDictSize(props2 := input_props2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34172ad2da898484"></a>
## `LzmaEncProps_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncProps *` | Parameter of the source C declaration. |

```c
void LzmaEncProps_Init ( CLzmaEncProps * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEncProps_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d33cd1e66e3ff8dd"></a>
## `LzmaEncProps_Normalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncProps *` | Parameter of the source C declaration. |

```c
void LzmaEncProps_Normalize ( CLzmaEncProps * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEncProps_Normalize(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_94339ddec32d49c6"></a>
## `LzmaEnc_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
CLzmaEncHandle LzmaEnc_Create ( ISzAllocPtr alloc )
```

Z7_DECLARE_HANDLE(CLzmaEncHandle)

**Native result:** `CLzmaEncHandle`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEnc_Create(alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L61) · [LzmaEnc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L63)


<a id="method-capi_932e9d642a4e8b86"></a>
## `LzmaEnc_Destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocBig` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void LzmaEnc_Destroy ( CLzmaEncHandle p , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEnc_Destroy(p := input_p; alloc := input_alloc; allocBig := input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c868520d8d317e5"></a>
## `LzmaEnc_Encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | Parameter of the source C declaration. |
| `outStream` | `ISeqOutStreamPtr` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocBig` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes LzmaEnc_Encode ( CLzmaEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEnc_Encode(p := input_p; outStream := input_outStream; inStream := input_inStream; progress := input_progress; alloc := input_alloc; allocBig := input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b51c9756c01df2e8"></a>
## `LzmaEnc_IsWriteEndMark`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | Parameter of the source C declaration. |

```c
unsigned LzmaEnc_IsWriteEndMark ( CLzmaEncHandle p )
```

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEnc_IsWriteEndMark(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_20ac83f2ab6dd867"></a>
## `LzmaEnc_MemEncode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | Parameter of the source C declaration. |
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT` | Parameter of the source C declaration. |
| `writeEndMark` | `int` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocBig` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes LzmaEnc_MemEncode ( CLzmaEncHandle p , Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEnc_MemEncode(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; writeEndMark := input_writeEndMark; progress := input_progress; alloc := input_alloc; allocBig := input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_00806b834bf773df"></a>
## `LzmaEnc_SetDataSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | Parameter of the source C declaration. |
| `expectedDataSiize` | `UInt64` | Parameter of the source C declaration. |

```c
void LzmaEnc_SetDataSize ( CLzmaEncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEnc_SetDataSize(p := input_p; expectedDataSiize := input_expectedDataSiize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_edbef6ce52337374"></a>
## `LzmaEnc_SetProps`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | Parameter of the source C declaration. |
| `props` | `const CLzmaEncProps *` | Parameter of the source C declaration. |

```c
SRes LzmaEnc_SetProps ( CLzmaEncHandle p , const CLzmaEncProps * props )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEnc_SetProps(p := input_p; props := input_props)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e44bc8909a8ba438"></a>
## `LzmaEnc_WriteProperties`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | Parameter of the source C declaration. |
| `properties` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT *` | Parameter of the source C declaration. |

```c
SRes LzmaEnc_WriteProperties ( CLzmaEncHandle p , Byte * properties , SizeT * size )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEnc_WriteProperties(p := input_p; properties := input_properties; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93b2bea978caf310"></a>
## `LzmaEncode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT` | Parameter of the source C declaration. |
| `props` | `const CLzmaEncProps *` | Parameter of the source C declaration. |
| `propsEncoded` | `Byte *` | Parameter of the source C declaration. |
| `propsSize` | `SizeT *` | Parameter of the source C declaration. |
| `writeEndMark` | `int` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocBig` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes LzmaEncode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , const CLzmaEncProps * props , Byte * propsEncoded , SizeT * propsSize , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\LzmaEncode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; props := input_props; propsEncoded := input_propsEncoded; propsSize := input_propsSize; writeEndMark := input_writeEndMark; progress := input_progress; alloc := input_alloc; allocBig := input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cba760168e78c782"></a>
## `LzmaProps_Decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CLzmaProps *` | Parameter of the source C declaration. |
| `data` | `const Byte *` | Parameter of the source C declaration. |
| `size` | `unsigned` | Parameter of the source C declaration. |

```c
SRes LzmaProps_Decode ( CLzmaProps * p , const Byte * data , unsigned size )
```

LzmaProps_Decode - decodes properties

**Result:** SZ_OK
SZ_ERROR_UNSUPPORTED - Unsupported properties

**Call shape:**

```lm2
archive\lzma_sdk\LzmaProps_Decode(p := input_p; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L37) · [LzmaDec.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L43)


<a id="method-capi_2c17b07ecf284df4"></a>
## `LzmaUncompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `unsigned char *` | Parameter of the source C declaration. |
| `destLen` | `size_t *` | Parameter of the source C declaration. |
| `src` | `const unsigned char *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `props` | `const unsigned char *` | Parameter of the source C declaration. |
| `propsSize` | `size_t` | Parameter of the source C declaration. |

```c
Z7_STDAPI LzmaUncompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , SizeT * srcLen , const unsigned char * props , size_t propsSize )
```

LzmaUncompress -------------- In: dest - output data buffer destLen - output data buffer size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size

**Result:** SZ_OK                - OK
SZ_ERROR_DATA        - Data error
SZ_ERROR_MEM         - Memory allocation arror
SZ_ERROR_UNSUPPORTED - Unsupported properties
SZ_ERROR_INPUT_EOF   - it needs more bytes in input buffer (src)

**Call shape:**

```lm2
archive\lzma_sdk\LzmaUncompress(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; props := input_props; propsSize := input_propsSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaLib.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L114) · [LzmaLib.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L133)


<a id="method-capi_fc64aeac41e0f916"></a>
## `ManualResetEvent_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CManualResetEvent *` | Parameter of the source C declaration. |
| `signaled` | `int` | Parameter of the source C declaration. |

```c
WRes ManualResetEvent_Create ( CManualResetEvent * p , int signaled )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\ManualResetEvent_Create(p := input_p; signaled := input_signaled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L171)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d3679c85b996b1f"></a>
## `ManualResetEvent_CreateNotSignaled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CManualResetEvent *` | Parameter of the source C declaration. |

```c
WRes ManualResetEvent_CreateNotSignaled ( CManualResetEvent * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L172)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2decd468b05e047f"></a>
## `MatchFinderMt_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinderMt *` | Parameter of the source C declaration. |

```c
void MatchFinderMt_Construct ( CMatchFinderMt * p )
```

only for Mt part

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinderMt_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L100) · [LzFindMt.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L101)


<a id="method-capi_15551a859b7b8309"></a>
## `MatchFinderMt_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinderMt *` | Parameter of the source C declaration. |
| `historySize` | `UInt32` | Parameter of the source C declaration. |
| `keepAddBufferBefore` | `UInt32` | Parameter of the source C declaration. |
| `matchMaxLen` | `UInt32` | Parameter of the source C declaration. |
| `keepAddBufferAfter` | `UInt32` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes MatchFinderMt_Create ( CMatchFinderMt * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinderMt_Create(p := input_p; historySize := input_historySize; keepAddBufferBefore := input_keepAddBufferBefore; matchMaxLen := input_matchMaxLen; keepAddBufferAfter := input_keepAddBufferAfter; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02ae59eb95277dff"></a>
## `MatchFinderMt_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinderMt *` | Parameter of the source C declaration. |
| `vTable` | `IMatchFinder2 *` | Parameter of the source C declaration. |

```c
void MatchFinderMt_CreateVTable ( CMatchFinderMt * p , IMatchFinder2 * vTable )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinderMt_CreateVTable(p := input_p; vTable := input_vTable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f85d5c0243dc442b"></a>
## `MatchFinderMt_Destruct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinderMt *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void MatchFinderMt_Destruct ( CMatchFinderMt * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinderMt_Destruct(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_653465804516f13d"></a>
## `MatchFinderMt_InitMt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinderMt *` | Parameter of the source C declaration. |

```c
SRes MatchFinderMt_InitMt ( CMatchFinderMt * p )
```

call MatchFinderMt_InitMt() before IMatchFinder::Init()

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinderMt_InitMt(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L108) · [LzFindMt.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L109)


<a id="method-capi_3f477c10165e161d"></a>
## `MatchFinderMt_ReleaseStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinderMt *` | Parameter of the source C declaration. |

```c
void MatchFinderMt_ReleaseStream ( CMatchFinderMt * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinderMt_ReleaseStream(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9386629ab08056eb"></a>
## `MatchFinder_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |

```c
void MatchFinder_Construct ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec1d568e1489a8eb"></a>
## `MatchFinder_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |
| `historySize` | `UInt32` | Parameter of the source C declaration. |
| `keepAddBufferBefore` | `UInt32` | Parameter of the source C declaration. |
| `matchMaxLen` | `UInt32` | Parameter of the source C declaration. |
| `keepAddBufferAfter` | `UInt32` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
int MatchFinder_Create ( CMatchFinder * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_Create(p := input_p; historySize := input_historySize; keepAddBufferBefore := input_keepAddBufferBefore; matchMaxLen := input_matchMaxLen; keepAddBufferAfter := input_keepAddBufferAfter; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9aee373ca7867b61"></a>
## `MatchFinder_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |
| `vTable` | `IMatchFinder2 *` | Parameter of the source C declaration. |

```c
void MatchFinder_CreateVTable ( CMatchFinder * p , IMatchFinder2 * vTable )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_CreateVTable(p := input_p; vTable := input_vTable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c2cdd034a93dcdfa"></a>
## `MatchFinder_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void MatchFinder_Free ( CMatchFinder * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_Free(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4a4fe4a12ab3a91"></a>
## `MatchFinder_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |

```c
void MatchFinder_Init ( void * p )
```

void MatchFinder_Init(CMatchFinder *p);

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L147) · [LzFind.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L148)


<a id="method-capi_7c5847136ffb4713"></a>
## `MatchFinder_Init_4`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |

```c
void MatchFinder_Init_4 ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_Init_4(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a85fa87d89593bbb"></a>
## `MatchFinder_Init_HighHash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |

```c
void MatchFinder_Init_HighHash ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_Init_HighHash(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4d3981d8c654952"></a>
## `MatchFinder_Init_LowHash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |

```c
void MatchFinder_Init_LowHash ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_Init_LowHash(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f61eaf6328d196d"></a>
## `MatchFinder_MoveBlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |

```c
void MatchFinder_MoveBlock ( CMatchFinder * p )
```

Byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_MoveBlock(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L68) · [LzFind.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L69)


<a id="method-capi_5101770240f841b1"></a>
## `MatchFinder_NeedMove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |

```c
int MatchFinder_NeedMove ( CMatchFinder * p )
```

#define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_NeedMove(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L60) · [LzFind.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L67)


<a id="method-capi_04364e121ba41e3d"></a>
## `MatchFinder_Normalize3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `subValue` | `UInt32` | Parameter of the source C declaration. |
| `items` | `CLzRef *` | Parameter of the source C declaration. |
| `numItems` | `size_t` | Parameter of the source C declaration. |

```c
void MatchFinder_Normalize3 ( UInt32 subValue , CLzRef * items , size_t numItems )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_Normalize3(subValue := input_subValue; items := input_items; numItems := input_numItems)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89f4e0a903af3406"></a>
## `MatchFinder_ReadIfRequired`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMatchFinder *` | Parameter of the source C declaration. |

```c
void MatchFinder_ReadIfRequired ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MatchFinder_ReadIfRequired(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35ec9d373ef14646"></a>
## `MidAlloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * MidAlloc ( size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\lzma_sdk\MidAlloc(size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dca5f3800472f9b"></a>
## `MidFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `void *` | Parameter of the source C declaration. |

```c
void MidFree ( void * address )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MidFree(address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c1e196b2e7279b82"></a>
## `MtCoder_Code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtCoder *` | Parameter of the source C declaration. |

```c
SRes MtCoder_Code ( CMtCoder * p )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\MtCoder_Code(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtCoder.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_996a3b21e3253d90"></a>
## `MtCoder_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtCoder *` | Parameter of the source C declaration. |

```c
void MtCoder_Construct ( CMtCoder * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MtCoder_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtCoder.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24b6c73f3d88ef09"></a>
## `MtCoder_Destruct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtCoder *` | Parameter of the source C declaration. |

```c
void MtCoder_Destruct ( CMtCoder * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MtCoder_Destruct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtCoder.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1105c1c6b05ecb5"></a>
## `MtDecThread_FreeInBufs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `CMtDecThread *` | Parameter of the source C declaration. |

```c
void MtDecThread_FreeInBufs ( CMtDecThread * t )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MtDecThread_FreeInBufs(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53230e60128dc070"></a>
## `MtDec_Code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtDec *` | Parameter of the source C declaration. |

```c
SRes MtDec_Code ( CMtDec * p )
```

MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\MtDec_Code(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L186) · [MtDec.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L192)


<a id="method-capi_721336b99185d769"></a>
## `MtDec_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtDec *` | Parameter of the source C declaration. |

```c
void MtDec_Construct ( CMtDec * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MtDec_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75ecb90ac962c66b"></a>
## `MtDec_Destruct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtDec *` | Parameter of the source C declaration. |

```c
void MtDec_Destruct ( CMtDec * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MtDec_Destruct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L184)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_756fca6f956a5b3c"></a>
## `MtDec_GetCrossBuff`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtDec *` | Parameter of the source C declaration. |

```c
Byte * MtDec_GetCrossBuff ( CMtDec * p )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\MtDec_GetCrossBuff(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L193)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf4c6e3472bfa8b7"></a>
## `MtDec_PrepareRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtDec *` | Parameter of the source C declaration. |

```c
int MtDec_PrepareRead ( CMtDec * p )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\MtDec_PrepareRead(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_288615ba6cf109fe"></a>
## `MtDec_Read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtDec *` | Parameter of the source C declaration. |
| `inLim` | `size_t *` | Parameter of the source C declaration. |

```c
const Byte * MtDec_Read ( CMtDec * p , size_t * inLim )
```

**Native result:** `const Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\MtDec_Read(p := input_p; inLim := input_inLim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9f871b498a7b2046"></a>
## `MtProgressThunk_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtProgressThunk *` | Parameter of the source C declaration. |

```c
void MtProgressThunk_CreateVTable ( CMtProgressThunk * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MtProgressThunk_CreateVTable(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtCoder.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0572204ee180fa13"></a>
## `MtProgress_GetError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtProgress *` | Parameter of the source C declaration. |

```c
SRes MtProgress_GetError ( CMtProgress * p )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\MtProgress_GetError(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_378cd2be3c74be7f"></a>
## `MtProgress_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtProgress *` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |

```c
void MtProgress_Init ( CMtProgress * p , ICompressProgressPtr progress )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MtProgress_Init(p := input_p; progress := input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_700ad6e3c0bcadef"></a>
## `MtProgress_ProgressAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtProgress *` | Parameter of the source C declaration. |
| `inSize` | `UInt64` | Parameter of the source C declaration. |
| `outSize` | `UInt64` | Parameter of the source C declaration. |

```c
SRes MtProgress_ProgressAdd ( CMtProgress * p , UInt64 inSize , UInt64 outSize )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\MtProgress_ProgressAdd(p := input_p; inSize := input_inSize; outSize := input_outSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d634784551208bb4"></a>
## `MtProgress_Progress_ST`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtProgress *` | Parameter of the source C declaration. |

```c
SRes MtProgress_Progress_ST ( CMtProgress * p )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\MtProgress_Progress_ST(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c7a3683e020d9ab"></a>
## `MtProgress_SetError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CMtProgress *` | Parameter of the source C declaration. |
| `res` | `SRes` | Parameter of the source C declaration. |

```c
void MtProgress_SetError ( CMtProgress * p , SRes res )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MtProgress_SetError(p := input_p; res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fdaaec6546c064eb"></a>
## `MyAlloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `size` | `size_t` | Parameter of the source C declaration. |

```c
EXTERN_C_BEGIN void * MyAlloc ( size_t size )
```

is allowed, as free(NULL) MyAlloc(0) : returns NULL : but malloc(0) is allowed to return NULL or non_NULL MyRealloc(NULL, 0) : returns NULL : but realloc(NULL, 0) is allowed to return NULL or non_NULL MyRealloc() is similar to realloc() for the following cases: MyRealloc(non_NULL, 0) : returns NULL and always calls MyFree(ptr) MyRealloc(NULL, non_ZERO) : returns NULL, if allocation failed MyRealloc(non_NULL, non_ZERO) : returns NULL, if reallocation failed

**Native result:** `EXTERN_C_BEGIN void *`.

**Call shape:**

```lm2
archive\lzma_sdk\MyAlloc(size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L11) · [Alloc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L21)


<a id="method-capi_50edf92c04c9fa3d"></a>
## `MyFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `void *` | Parameter of the source C declaration. |

```c
void MyFree ( void * address )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\MyFree(address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_995b18af81b1d421"></a>
## `MyRealloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * MyRealloc ( void * address , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\lzma_sdk\MyRealloc(address := input_address; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e9065355e35f6e3e"></a>
## `My_SetDefaultDllDirectories`

### Arguments

No arguments.

```c
EXTERN_C_BEGIN void My_SetDefaultDllDirectories ( void )
```

DllSecur.h -- DLL loading for security 2023-03-03 : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape:**

```lm2
archive\lzma_sdk\My_SetDefaultDllDirectories()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [DllSecur.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L1) · [DllSecur.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L13)


<a id="method-capi_bb3fcdeabc8cc937"></a>
## `OutFile_Open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
WRes OutFile_Open ( CSzFile * p , const char * name )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\OutFile_Open(p := input_p; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28118bd0c223b982"></a>
## `OutFile_OpenW`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzFile *` | Parameter of the source C declaration. |
| `name` | `const WCHAR *` | Parameter of the source C declaration. |

```c
WRes OutFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\OutFile_OpenW(p := input_p; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zFile.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4393a2a7c06427f"></a>
## `Ppmd7_Alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |
| `size` | `UInt32` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
BoolInt Ppmd7_Alloc ( CPpmd7 * p , UInt32 size , ISzAllocPtr alloc )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7_Alloc(p := input_p; size := input_size; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ad7b33260f1f11d"></a>
## `Ppmd7_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |

```c
void Ppmd7_Construct ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_66ee8b34b2b5e9a7"></a>
## `Ppmd7_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void Ppmd7_Free ( CPpmd7 * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7_Free(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_463e36d7276ad98c"></a>
## `Ppmd7_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |
| `maxOrder` | `unsigned` | Parameter of the source C declaration. |

```c
void Ppmd7_Init ( CPpmd7 * p , unsigned maxOrder )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7_Init(p := input_p; maxOrder := input_maxOrder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_268116de36e5df14"></a>
## `Ppmd7_MakeEscFreq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |
| `numMasked` | `unsigned` | Parameter of the source C declaration. |
| `scale` | `UInt32 *` | Parameter of the source C declaration. |

```c
CPpmd_See * Ppmd7_MakeEscFreq ( CPpmd7 * p , unsigned numMasked , UInt32 * scale )
```

**Native result:** `CPpmd_See *`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7_MakeEscFreq(p := input_p; numMasked := input_numMasked; scale := input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a420dc2b9529c3e"></a>
## `Ppmd7_Update1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |

```c
void Ppmd7_Update1 ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7_Update1(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67008ba256df9164"></a>
## `Ppmd7_Update1_0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |

```c
void Ppmd7_Update1_0 ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7_Update1_0(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4cfc7d0816c0c7f"></a>
## `Ppmd7_Update2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |

```c
void Ppmd7_Update2 ( CPpmd7 * p )
```

void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7_Update2(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.c#L1005) · [Ppmd7.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L121)


<a id="method-capi_245f2256db21757c"></a>
## `Ppmd7a_DecodeSymbol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |

```c
int Ppmd7a_DecodeSymbol ( CPpmd7 * p )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7a_DecodeSymbol(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L163)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8db2325d20765e99"></a>
## `Ppmd7a_RangeDec_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7_RangeDec *` | Parameter of the source C declaration. |

```c
BoolInt Ppmd7a_RangeDec_Init ( CPpmd7_RangeDec * p )
```

Ppmd7a_* : original PPMdH

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7a_RangeDec_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L160) · [Ppmd7.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L161)


<a id="method-capi_85c270961063ece7"></a>
## `Ppmd7z_DecodeSymbol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |

```c
int Ppmd7z_DecodeSymbol ( CPpmd7 * p )
```

Z7_FORCE_INLINE static

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7z_DecodeSymbol(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7Dec.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L62) · [Ppmd7.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L168)


<a id="method-capi_cffad1c5bc3d1803"></a>
## `Ppmd7z_EncodeSymbols`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |
| `buf` | `const Byte *` | Parameter of the source C declaration. |
| `lim` | `const Byte *` | Parameter of the source C declaration. |

```c
void Ppmd7z_EncodeSymbols ( CPpmd7 * p , const Byte * buf , const Byte * lim )
```

void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7z_EncodeSymbols(p := input_p; buf := input_buf; lim := input_lim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L176) · [Ppmd7.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L177)


<a id="method-capi_7a7443e8c6e09c65"></a>
## `Ppmd7z_Flush_RangeEnc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |

```c
void Ppmd7z_Flush_RangeEnc ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L175)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc4661165c5a4a2b"></a>
## `Ppmd7z_Init_RangeEnc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7 *` | Parameter of the source C declaration. |

```c
void Ppmd7z_Init_RangeEnc ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7z_Init_RangeEnc(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L174)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_95482de3e29f1f83"></a>
## `Ppmd7z_RangeDec_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CPpmd7_RangeDec *` | Parameter of the source C declaration. |

```c
BoolInt Ppmd7z_RangeDec_Init ( CPpmd7_RangeDec * p )
```

Ppmd7z_* : modified PPMdH with 7z Range Coder

Ppmd7Dec.c -- Ppmd7z (PPMdH with 7z Range Coder) Decoder
2023-09-07 : Igor Pavlov : Public domain
This code is based on:
PPMd var.H (2001): Dmitry Shkarin : Public domain

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\Ppmd7z_RangeDec_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7Dec.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L1) · [Ppmd7.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L165) · [Ppmd7.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L166)


<a id="method-capi_c83bc8c5436dd03e"></a>
## `SecToLook_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSecToLook *` | Parameter of the source C declaration. |

```c
void SecToLook_CreateVTable ( CSecToLook * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\SecToLook_CreateVTable(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zTypes.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L434)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c3761bb2a237aab"></a>
## `SecToRead_CreateVTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSecToRead *` | Parameter of the source C declaration. |

```c
void SecToRead_CreateVTable ( CSecToRead * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\SecToRead_CreateVTable(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zTypes.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L444)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cbbac3ae80ea81f9"></a>
## `Semaphore_Close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSemaphore *` | Parameter of the source C declaration. |

```c
WRes Semaphore_Close ( CSemaphore * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Semaphore_Close(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L238)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50f6fe8945c11884"></a>
## `Semaphore_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSemaphore *` | Parameter of the source C declaration. |
| `initCount` | `UInt32` | Parameter of the source C declaration. |
| `maxCount` | `UInt32` | Parameter of the source C declaration. |

```c
WRes Semaphore_Create ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Semaphore_Create(p := input_p; initCount := input_initCount; maxCount := input_maxCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L181)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_643fd9fea1b0664d"></a>
## `Semaphore_OptCreateInit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSemaphore *` | Parameter of the source C declaration. |
| `initCount` | `UInt32` | Parameter of the source C declaration. |
| `maxCount` | `UInt32` | Parameter of the source C declaration. |

```c
WRes Semaphore_OptCreateInit ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Semaphore_OptCreateInit(p := input_p; initCount := input_initCount; maxCount := input_maxCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L182)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5066e7d365b195a9"></a>
## `Semaphore_Release1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSemaphore *` | Parameter of the source C declaration. |

```c
WRes Semaphore_Release1 ( CSemaphore * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Semaphore_Release1(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L184)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2db4164d6bc8d494"></a>
## `Semaphore_ReleaseN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSemaphore *` | Parameter of the source C declaration. |
| `num` | `UInt32` | Parameter of the source C declaration. |

```c
WRes Semaphore_ReleaseN ( CSemaphore * p , UInt32 num )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Semaphore_ReleaseN(p := input_p; num := input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c2112f2f32071215"></a>
## `Semaphore_Wait`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSemaphore *` | Parameter of the source C declaration. |

```c
WRes Semaphore_Wait ( CSemaphore * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Semaphore_Wait(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3af223889aafd1b0"></a>
## `SeqInStream_ReadByte`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `buf` | `Byte *` | Parameter of the source C declaration. |

```c
SRes SeqInStream_ReadByte ( ISeqInStreamPtr stream , Byte * buf )
```

SRes SeqInStream_Read(ISeqInStreamPtr stream, void *buf, size_t size); SRes SeqInStream_Read2(ISeqInStreamPtr stream, void *buf, size_t size, SRes errorType);

SRes SeqInStream_Read2(ISeqInStreamPtr stream, void *buf, size_t size, SRes errorType)
{
while (size != 0)
{
size_t processed = size;
RINOK(ISeqInStream_Read(stream, buf, &processed))
if (processed == 0)
return errorType;
buf = (void *)((Byte *)buf + processed);
size -= processed;
}
return SZ_OK;
}

SRes SeqInStream_Read(ISeqInStreamPtr stream, void *buf, size_t size)
{
return SeqInStream_Read2(stream, buf, size, SZ_ERROR_INPUT_EOF);
}

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\SeqInStream_ReadByte(stream := input_stream; buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zStream.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L30) · [7zTypes.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L353) · [7zTypes.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L355)


<a id="method-capi_e604efaf8baf89a2"></a>
## `SeqInStream_ReadMax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `processedSize` | `size_t *` | Parameter of the source C declaration. |

```c
SRes SeqInStream_ReadMax ( ISeqInStreamPtr stream , void * buf , size_t * processedSize )
```

try to read as much as avail in stream and limited by (*processedSize)

7zStream.c -- 7z Stream functions
2023-04-02 : Igor Pavlov : Public domain

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\SeqInStream_ReadMax(stream := input_stream; buf := input_buf; processedSize := input_processedSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zStream.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L1) · [7zTypes.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L350) · [7zTypes.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L351)


<a id="method-capi_6058ff26ea4d79ba"></a>
## `Sha256Prepare`

### Arguments

No arguments.

```c
void Sha256Prepare ( void )
```

call Sha256Prepare() once at program start. It prepares all supported implementations, and detects the fastest implementation.

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Sha256Prepare()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)


<a id="method-capi_1bf0462f6e2bb8cd"></a>
## `Sha256_Final`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSha256 *` | Parameter of the source C declaration. |
| `digest` | `Byte *` | Parameter of the source C declaration. |

```c
void Sha256_Final ( CSha256 * p , Byte * digest )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Sha256_Final(p := input_p; digest := input_digest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cac6b8088009928a"></a>
## `Sha256_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSha256 *` | Parameter of the source C declaration. |

```c
void Sha256_Init ( CSha256 * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Sha256_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_417b3d3b006effd9"></a>
## `Sha256_InitState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSha256 *` | Parameter of the source C declaration. |

```c
void Sha256_InitState ( CSha256 * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Sha256_InitState(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff5051eb8ecbf20d"></a>
## `Sha256_SetFunction`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSha256 *` | Parameter of the source C declaration. |
| `algo` | `unsigned` | Parameter of the source C declaration. |

```c
BoolInt Sha256_SetFunction ( CSha256 * p , unsigned algo )
```

Sha256_SetFunction()

**Result:** 0 - (algo) value is not supported, and func_UpdateBlocks was not changed
1 - func_UpdateBlocks was set according (algo) value.

**Call shape:**

```lm2
archive\lzma_sdk\Sha256_SetFunction(p := input_p; algo := input_algo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)


<a id="method-capi_1847108accd55c54"></a>
## `Sha256_Update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSha256 *` | Parameter of the source C declaration. |
| `data` | `const Byte *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void Sha256_Update ( CSha256 * p , const Byte * data , size_t size )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Sha256_Update(p := input_p; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46dd6a691edb7b39"></a>
## `SzAlloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
EXTERN_C_BEGIN void * SzAlloc ( ISzAllocPtr p , size_t size )
```

7zAlloc.h -- Allocation functions 2023-03-04 : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void *`.

**Call shape:**

```lm2
archive\lzma_sdk\SzAlloc(p := input_p; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zAlloc.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L1) · [7zAlloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L11)


<a id="method-capi_a8513a999a59f4c9"></a>
## `SzAllocTemp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * SzAllocTemp ( ISzAllocPtr p , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\lzma_sdk\SzAllocTemp(p := input_p; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zAlloc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_129fb708ed963e15"></a>
## `SzArEx_Extract`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `const CSzArEx *` | Parameter of the source C declaration. |
| `inStream` | `ILookInStreamPtr` | Parameter of the source C declaration. |
| `fileIndex` | `UInt32` | Parameter of the source C declaration. |
| `blockIndex` | `UInt32 *` | Parameter of the source C declaration. |
| `outBuffer` | `Byte * *` | Parameter of the source C declaration. |
| `outBufferSize` | `size_t *` | Parameter of the source C declaration. |
| `offset` | `size_t *` | Parameter of the source C declaration. |
| `outSizeProcessed` | `size_t *` | Parameter of the source C declaration. |
| `allocMain` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocTemp` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes SzArEx_Extract ( const CSzArEx * db , ILookInStreamPtr inStream , UInt32 fileIndex , UInt32 * blockIndex , Byte * * outBuffer , size_t * outBufferSize , size_t * offset , size_t * outSizeProcessed , ISzAllocPtr allocMain , ISzAllocPtr allocTemp )
```

SzArEx_Extract extracts file from archive

outBuffer must be 0 before first call for each new archive.

Extracting cache:
If you need to decompress more than one file, you can send
these values from previous call:
blockIndex,
outBuffer,
outBufferSize
You can consider "*outBuffer" as cache of solid block. If your archive is solid,
it will increase decompression speed.

If you use external function, you can declare these 3 cache variables
(blockIndex, outBuffer, outBufferSize) as static in that external function.

Free *outBuffer and set *outBuffer to 0, if you want to flush cache.

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\SzArEx_Extract(db := input_db; inStream := input_inStream; fileIndex := input_fileIndex; blockIndex := input_blockIndex; outBuffer := input_outBuffer; outBufferSize := input_outBufferSize; offset := input_offset; outSizeProcessed := input_outSizeProcessed; allocMain := input_allocMain; allocTemp := input_allocTemp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L155) · [7z.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L175)


<a id="method-capi_045ea1790a6ee0bc"></a>
## `SzArEx_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzArEx *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void SzArEx_Free ( CSzArEx * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\SzArEx_Free(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7915902e2274ebd4"></a>
## `SzArEx_GetFileNameUtf16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CSzArEx *` | Parameter of the source C declaration. |
| `fileIndex` | `size_t` | Parameter of the source C declaration. |
| `dest` | `UInt16 *` | Parameter of the source C declaration. |

```c
size_t SzArEx_GetFileNameUtf16 ( const CSzArEx * p , size_t fileIndex , UInt16 * dest )
```

if dest == NULL, the return value specifies the required size of the buffer, in 16-bit characters, including the null-terminating character. if dest != NULL, the return value specifies the number of 16-bit characters that are written to the dest, including the null-terminating character.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\lzma_sdk\SzArEx_GetFileNameUtf16(p := input_p; fileIndex := input_fileIndex; dest := input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L140) · [7z.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L146)


<a id="method-capi_891e9f66a39807ee"></a>
## `SzArEx_GetFolderFullPackSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CSzArEx *` | Parameter of the source C declaration. |
| `folderIndex` | `UInt32` | Parameter of the source C declaration. |
| `resSize` | `UInt64 *` | Parameter of the source C declaration. |

```c
int SzArEx_GetFolderFullPackSize ( const CSzArEx * p , UInt32 folderIndex , UInt64 * resSize )
```

**Native result:** `int`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [7z.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_402528a16b0f02bc"></a>
## `SzArEx_GetFolderStreamPos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CSzArEx *` | Parameter of the source C declaration. |
| `folderIndex` | `UInt32` | Parameter of the source C declaration. |
| `indexInFolder` | `UInt32` | Parameter of the source C declaration. |

```c
UInt64 SzArEx_GetFolderStreamPos ( const CSzArEx * p , UInt32 folderIndex , UInt32 indexInFolder )
```

**Native result:** `UInt64`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [7z.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e593529153a14804"></a>
## `SzArEx_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzArEx *` | Parameter of the source C declaration. |

```c
void SzArEx_Init ( CSzArEx * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\SzArEx_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_095cda4e784a1bfd"></a>
## `SzArEx_Open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CSzArEx *` | Parameter of the source C declaration. |
| `inStream` | `ILookInStreamPtr` | Parameter of the source C declaration. |
| `allocMain` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocTemp` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes SzArEx_Open ( CSzArEx * p , ILookInStreamPtr inStream , ISzAllocPtr allocMain , ISzAllocPtr allocTemp )
```

SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\SzArEx_Open(p := input_p; inStream := input_inStream; allocMain := input_allocMain; allocTemp := input_allocTemp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L188) · [7z.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L199)


<a id="method-capi_370a7833effae010"></a>
## `SzAr_DecodeFolder`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CSzAr *` | Parameter of the source C declaration. |
| `folderIndex` | `UInt32` | Parameter of the source C declaration. |
| `stream` | `ILookInStreamPtr` | Parameter of the source C declaration. |
| `startPos` | `UInt64` | Parameter of the source C declaration. |
| `outBuffer` | `Byte *` | Parameter of the source C declaration. |
| `outSize` | `size_t` | Parameter of the source C declaration. |
| `allocMain` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes SzAr_DecodeFolder ( const CSzAr * p , UInt32 folderIndex , ILookInStreamPtr stream , UInt64 startPos , Byte * outBuffer , size_t outSize , ISzAllocPtr allocMain )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\SzAr_DecodeFolder(p := input_p; folderIndex := input_folderIndex; stream := input_stream; startPos := input_startPos; outBuffer := input_outBuffer; outSize := input_outSize; allocMain := input_allocMain)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67e42cf1bc4e0005"></a>
## `SzAr_GetFolderUnpackSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CSzAr *` | Parameter of the source C declaration. |
| `folderIndex` | `UInt32` | Parameter of the source C declaration. |

```c
UInt64 SzAr_GetFolderUnpackSize ( const CSzAr * p , UInt32 folderIndex )
```

**Native result:** `UInt64`.

**Call shape:**

```lm2
archive\lzma_sdk\SzAr_GetFolderUnpackSize(p := input_p; folderIndex := input_folderIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0fde5807fe2e6492"></a>
## `SzFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `address` | `void *` | Parameter of the source C declaration. |

```c
void SzFree ( ISzAllocPtr p , void * address )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\SzFree(p := input_p; address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zAlloc.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6380116b057a9c7a"></a>
## `SzFreeTemp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `address` | `void *` | Parameter of the source C declaration. |

```c
void SzFreeTemp ( ISzAllocPtr p , void * address )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\SzFreeTemp(p := input_p; address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zAlloc.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7c78653b4b87f51"></a>
## `SzGetNextFolderItem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `CSzFolder *` | Parameter of the source C declaration. |
| `sd` | `CSzData *` | Parameter of the source C declaration. |

```c
SRes SzGetNextFolderItem ( CSzFolder * f , CSzData * sd )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\SzGetNextFolderItem(f := input_f; sd := input_sd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e78321a45061d3f5"></a>
## `ThreadNextGroup_GetNext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CThreadNextGroup *` | Parameter of the source C declaration. |

```c
unsigned ThreadNextGroup_GetNext ( CThreadNextGroup * p )
```

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\lzma_sdk\ThreadNextGroup_GetNext(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L157)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a024fae4902e247a"></a>
## `ThreadNextGroup_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CThreadNextGroup *` | Parameter of the source C declaration. |
| `numGroups` | `unsigned` | Parameter of the source C declaration. |
| `startGroup` | `unsigned` | Parameter of the source C declaration. |

```c
void ThreadNextGroup_Init ( CThreadNextGroup * p , unsigned numGroups , unsigned startGroup )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\ThreadNextGroup_Init(p := input_p; numGroups := input_numGroups; startGroup := input_startGroup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_256df3f9057a57c2"></a>
## `Thread_Close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CThread *` | Parameter of the source C declaration. |

```c
WRes Thread_Close ( CThread * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Thread_Close(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_001f7fa8d8478dc0"></a>
## `Thread_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CThread *` | Parameter of the source C declaration. |
| `func` | `THREAD_FUNC_TYPE` | Parameter of the source C declaration. |
| `param` | `LPVOID` | Parameter of the source C declaration. |

```c
WRes Thread_Create ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Thread_Create(p := input_p; func := input_func; param := input_param)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2724a75ee394086"></a>
## `Thread_Create_With_Affinity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CThread *` | Parameter of the source C declaration. |
| `func` | `THREAD_FUNC_TYPE` | Parameter of the source C declaration. |
| `param` | `LPVOID` | Parameter of the source C declaration. |
| `affinity` | `CAffinityMask` | Parameter of the source C declaration. |

```c
WRes Thread_Create_With_Affinity ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , CAffinityMask affinity )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Thread_Create_With_Affinity(p := input_p; func := input_func; param := input_param; affinity := input_affinity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5f33c35acd21637f"></a>
## `Thread_Create_With_CpuSet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CThread *` | Parameter of the source C declaration. |
| `func` | `THREAD_FUNC_TYPE` | Parameter of the source C declaration. |
| `param` | `LPVOID` | Parameter of the source C declaration. |
| `cpuSet` | `const CCpuSet *` | Parameter of the source C declaration. |

```c
WRes Thread_Create_With_CpuSet ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , const CCpuSet * cpuSet )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Thread_Create_With_CpuSet(p := input_p; func := input_func; param := input_param; cpuSet := input_cpuSet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9ee5d4d4e242871"></a>
## `Thread_Create_With_Group`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CThread *` | Parameter of the source C declaration. |
| `func` | `THREAD_FUNC_TYPE` | Parameter of the source C declaration. |
| `param` | `LPVOID` | Parameter of the source C declaration. |
| `group` | `unsigned` | Parameter of the source C declaration. |
| `affinityMask` | `CAffinityMask` | Parameter of the source C declaration. |

```c
WRes Thread_Create_With_Group ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , unsigned group , CAffinityMask affinityMask )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Thread_Create_With_Group(p := input_p; func := input_func; param := input_param; group := input_group; affinityMask := input_affinityMask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2264742d1be4ffc3"></a>
## `Thread_Wait_Close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CThread *` | Parameter of the source C declaration. |

```c
WRes Thread_Wait_Close ( CThread * p )
```

**Native result:** `WRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Thread_Wait_Close(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_384306a894335c5d"></a>
## `XzBlock_Parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzBlock *` | Parameter of the source C declaration. |
| `header` | `const Byte *` | Parameter of the source C declaration. |

```c
SRes XzBlock_Parse ( CXzBlock * p , const Byte * header )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\XzBlock_Parse(p := input_p; header := input_header)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5a103ed4d363a4a"></a>
## `XzBlock_ReadHeader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzBlock *` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `isIndex` | `BoolInt *` | Parameter of the source C declaration. |
| `headerSizeRes` | `UInt32 *` | Parameter of the source C declaration. |

```c
SRes XzBlock_ReadHeader ( CXzBlock * p , ISeqInStreamPtr inStream , BoolInt * isIndex , UInt32 * headerSizeRes )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\XzBlock_ReadHeader(p := input_p; inStream := input_inStream; isIndex := input_isIndex; headerSizeRes := input_headerSizeRes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_87cb8e97d322f752"></a>
## `XzCheck_Final`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzCheck *` | Parameter of the source C declaration. |
| `digest` | `Byte *` | Parameter of the source C declaration. |

```c
int XzCheck_Final ( CXzCheck * p , Byte * digest )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\XzCheck_Final(p := input_p; digest := input_digest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_722b45497f850207"></a>
## `XzCheck_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzCheck *` | Parameter of the source C declaration. |
| `mode` | `unsigned` | Parameter of the source C declaration. |

```c
void XzCheck_Init ( CXzCheck * p , unsigned mode )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzCheck_Init(p := input_p; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49f8f083c267fd22"></a>
## `XzCheck_Update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzCheck *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void XzCheck_Update ( CXzCheck * p , const void * data , size_t size )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzCheck_Update(p := input_p; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_71aa1a68b1dac5df"></a>
## `XzDecMtProps_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzDecMtProps *` | Parameter of the source C declaration. |

```c
void XzDecMtProps_Init ( CXzDecMtProps * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzDecMtProps_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L457)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7670cfae59085ab3"></a>
## `XzDecMt_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | XzDecMt uses CAlignOffsetAlloc internally for addresses allocated by (alloc). |
| `allocMid` | `ISzAllocPtr` | for big allocations, aligned allocation is better |

```c
CXzDecMtHandle XzDecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

**Native result:** `CXzDecMtHandle`.

**Call shape:**

```lm2
archive\lzma_sdk\XzDecMt_Create(alloc := input_alloc; allocMid := input_allocMid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L463) · [Xz.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L468)


<a id="method-capi_299ee1d125f40022"></a>
## `XzDecMt_Decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzDecMtHandle` | Parameter of the source C declaration. |
| `props` | `const CXzDecMtProps *` | Parameter of the source C declaration. |
| `outDataSize` | `const UInt64 *` | Parameter of the source C declaration. |
| `finishMode` | `int` | Parameter of the source C declaration. |
| `outStream` | `ISeqOutStreamPtr` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `stat` | `CXzStatInfo *` | Parameter of the source C declaration. |
| `isMT` | `int *` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |

```c
SRes XzDecMt_Decode ( CXzDecMtHandle p , const CXzDecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , CXzStatInfo * stat , int * isMT , ICompressProgressPtr progress )
```

XzDecMt_Decode() SRes: it's combined decoding result. It also is equal to stat->CombinedRes.

SZ_OK               - no error
check also output value in (stat->DataAfterEnd)
that can show additional possible error

SZ_ERROR_MEM        - Memory allocation error
SZ_ERROR_NO_ARCHIVE - is not xz archive
SZ_ERROR_ARCHIVE    - Headers error
SZ_ERROR_DATA       - Data Error
SZ_ERROR_UNSUPPORTED - Unsupported method or method properties
SZ_ERROR_CRC        - CRC Error
SZ_ERROR_INPUT_EOF  - it needs more input data
SZ_ERROR_WRITE      - ISeqOutStream error
(SZ_ERROR_READ)     - ISeqInStream errors
(SZ_ERROR_PROGRESS) - ICompressProgress errors
SZ_ERROR_THREAD     - error in multi-threading functions
MY_SRes_HRESULT_FROM_WRes(WRes_error) - error in multi-threading function

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\XzDecMt_Decode(p := input_p; props := input_props; outDataSize := input_outDataSize; finishMode := input_finishMode; outStream := input_outStream; inStream := input_inStream; stat := input_stat; isMT := input_isMT; progress := input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L504) · [Xz.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L527)


<a id="method-capi_a231f06416bea8dc"></a>
## `XzDecMt_Destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzDecMtHandle` | Parameter of the source C declaration. |

```c
void XzDecMt_Destroy ( CXzDecMtHandle p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzDecMt_Destroy(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L469)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4e67b2a14f85836"></a>
## `XzEnc_Create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |
| `allocBig` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
CXzEncHandle XzEnc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

Z7_DECLARE_HANDLE(CXzEncHandle)

**Native result:** `CXzEncHandle`.

**Call shape:**

```lm2
archive\lzma_sdk\XzEnc_Create(alloc := input_alloc; allocBig := input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L47) · [XzEnc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L49)


<a id="method-capi_838816b18ad119c8"></a>
## `XzEnc_Destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | Parameter of the source C declaration. |

```c
void XzEnc_Destroy ( CXzEncHandle p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzEnc_Destroy(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_180a177dbb38e2f1"></a>
## `XzEnc_Encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | Parameter of the source C declaration. |
| `outStream` | `ISeqOutStreamPtr` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |

```c
SRes XzEnc_Encode ( CXzEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\XzEnc_Encode(p := input_p; outStream := input_outStream; inStream := input_inStream; progress := input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5eae06bea828ca52"></a>
## `XzEnc_SetDataSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | Parameter of the source C declaration. |
| `expectedDataSiize` | `UInt64` | Parameter of the source C declaration. |

```c
void XzEnc_SetDataSize ( CXzEncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzEnc_SetDataSize(p := input_p; expectedDataSiize := input_expectedDataSiize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0a72de0f62d9f8f"></a>
## `XzEnc_SetProps`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | Parameter of the source C declaration. |
| `props` | `const CXzProps *` | Parameter of the source C declaration. |

```c
SRes XzEnc_SetProps ( CXzEncHandle p , const CXzProps * props )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\XzEnc_SetProps(p := input_p; props := input_props)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96735bd0cda0115f"></a>
## `XzFilterProps_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzFilterProps *` | Parameter of the source C declaration. |

```c
void XzFilterProps_Init ( CXzFilterProps * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzFilterProps_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35830e5254859224"></a>
## `XzFlags_GetCheckSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `CXzStreamFlags` | Parameter of the source C declaration. |

```c
unsigned XzFlags_GetCheckSize ( CXzStreamFlags f )
```

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\lzma_sdk\XzFlags_GetCheckSize(f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a35956fddf606937"></a>
## `XzProps_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzProps *` | Parameter of the source C declaration. |

```c
void XzProps_Init ( CXzProps * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzProps_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50f69c9e8bc1bf20"></a>
## `XzStatInfo_Clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzStatInfo *` | Parameter of the source C declaration. |

```c
void XzStatInfo_Clear ( CXzStatInfo * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzStatInfo_Clear(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L502)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac9a919122bc76ea"></a>
## `XzUnpacker_Code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzUnpacker *` | Parameter of the source C declaration. |
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `srcFinished` | `int` | Parameter of the source C declaration. |
| `finishMode` | `ECoderFinishMode` | Parameter of the source C declaration. |
| `status` | `ECoderStatus *` | Parameter of the source C declaration. |

```c
SRes XzUnpacker_Code ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , int srcFinished , ECoderFinishMode finishMode , ECoderStatus * status )
```

finishMode: It has meaning only if the decoding reaches output limit (*destLen). CODER_FINISH_ANY - use smallest number of input bytes CODER_FINISH_END - read EndOfStream marker after decoding

**Result:** SZ_OK
status:
CODER_STATUS_NOT_FINISHED,
CODER_STATUS_NEEDS_MORE_INPUT - the decoder can return it in two cases:
1) it needs more input data to finish current xz stream
2) xz stream was finished successfully. But the decoder supports multiple
concatented xz streams. So it expects more input data for new xz streams.
Call XzUnpacker_IsStreamWasFinished() to check that latest xz stream was finished successfully.

SZ_ERROR_MEM  - Memory allocation error
SZ_ERROR_DATA - Data error
SZ_ERROR_UNSUPPORTED - Unsupported method or method properties
SZ_ERROR_CRC  - CRC error
SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).

SZ_ERROR_NO_ARCHIVE - the error with xz Stream Header with one of the following reasons:
- xz Stream Signature failure
- CRC32 of xz Stream Header is failed
- The size of Stream padding is not multiple of four bytes.
It's possible to get that error, if xz stream was finished and the stream
contains some another data. In that case you can call XzUnpacker_GetExtraSize()
function to get real size of xz stream.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_Code(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; srcFinished := input_srcFinished; finishMode := input_finishMode; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L333) · [Xz.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L365)


<a id="method-capi_9ed6eba5267164cc"></a>
## `XzUnpacker_CodeFull`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzUnpacker *` | Parameter of the source C declaration. |
| `dest` | `Byte *` | Parameter of the source C declaration. |
| `destLen` | `SizeT *` | Parameter of the source C declaration. |
| `src` | `const Byte *` | Parameter of the source C declaration. |
| `srcLen` | `SizeT *` | Parameter of the source C declaration. |
| `finishMode` | `ECoderFinishMode` | Parameter of the source C declaration. |
| `status` | `ECoderStatus *` | Parameter of the source C declaration. |

```c
SRes XzUnpacker_CodeFull ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ECoderFinishMode finishMode , ECoderStatus * status )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_CodeFull(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_adaa4ce9b72ea487"></a>
## `XzUnpacker_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzUnpacker *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | aligned for cache line allocation is better |

```c
void XzUnpacker_Construct ( CXzUnpacker * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_Construct(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L281) · [Xz.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L282)


<a id="method-capi_98d916c80bdb3d6b"></a>
## `XzUnpacker_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzUnpacker *` | Parameter of the source C declaration. |

```c
void XzUnpacker_Free ( CXzUnpacker * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_Free(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb841abc19aaeba2"></a>
## `XzUnpacker_GetExtraSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CXzUnpacker *` | Parameter of the source C declaration. |

```c
UInt64 XzUnpacker_GetExtraSize ( const CXzUnpacker * p )
```

XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state. These bytes can be some data after xz archive, or it can be start of new xz stream.

Call XzUnpacker_GetExtraSize() after XzUnpacker_Code() function to detect real size of
xz stream in two cases, if XzUnpacker_Code() returns:
res == SZ_OK && status == CODER_STATUS_NEEDS_MORE_INPUT
res == SZ_ERROR_NO_ARCHIVE

**Native result:** `UInt64`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_GetExtraSize(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L380) · [Xz.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L392)


<a id="method-capi_6571961d03f23f20"></a>
## `XzUnpacker_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzUnpacker *` | Parameter of the source C declaration. |

```c
void XzUnpacker_Init ( CXzUnpacker * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_Init(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d2bb4d4b69f56ca"></a>
## `XzUnpacker_IsBlockFinished`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CXzUnpacker *` | Parameter of the source C declaration. |

```c
BoolInt XzUnpacker_IsBlockFinished ( const CXzUnpacker * p )
```

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_IsBlockFinished(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L408)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_623bf777b5095345"></a>
## `XzUnpacker_IsStreamWasFinished`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CXzUnpacker *` | Parameter of the source C declaration. |

```c
BoolInt XzUnpacker_IsStreamWasFinished ( const CXzUnpacker * p )
```

If you decode full xz stream(s), then you can call XzUnpacker_IsStreamWasFinished() after successful XzUnpacker_CodeFull() or after last call of XzUnpacker_Code().

**Native result:** `BoolInt`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L373) · [Xz.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L378)


<a id="method-capi_d97732b5346d8643"></a>
## `XzUnpacker_PrepareToRandomBlockDecoding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzUnpacker *` | Parameter of the source C declaration. |

```c
void XzUnpacker_PrepareToRandomBlockDecoding ( CXzUnpacker * p )
```

for random block decoding: XzUnpacker_Init(); set CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L395) · [Xz.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L407)


<a id="method-capi_36030e45b47d0a6a"></a>
## `XzUnpacker_SetOutBuf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzUnpacker *` | Parameter of the source C declaration. |
| `outBuf` | `Byte *` | Parameter of the source C declaration. |
| `outBufSize` | `size_t` | Parameter of the source C declaration. |

```c
void XzUnpacker_SetOutBuf ( CXzUnpacker * p , Byte * outBuf , size_t outBufSize )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\XzUnpacker_SetOutBuf(p := input_p; outBuf := input_outBuf; outBufSize := input_outBufSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L284)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fcdd9923d1554325"></a>
## `Xz_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzStream *` | Parameter of the source C declaration. |

```c
void Xz_Construct ( CXzStream * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31b9667a45821fde"></a>
## `Xz_Encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |
| `props` | `const CXzProps *` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |

```c
SRes Xz_Encode ( ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , const CXzProps * props , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_Encode(outStream := input_outStream; inStream := input_inStream; props := input_props; progress := input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c69014159b831da0"></a>
## `Xz_EncodeEmpty`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Parameter of the source C declaration. |

```c
SRes Xz_EncodeEmpty ( ISeqOutStreamPtr outStream )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_EncodeEmpty(outStream := input_outStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63e63a3775cbcf5b"></a>
## `Xz_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzStream *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void Xz_Free ( CXzStream * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_Free(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b39f2d9f97fe21f0"></a>
## `Xz_GetPackSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CXzStream *` | Parameter of the source C declaration. |

```c
UInt64 Xz_GetPackSize ( const CXzStream * p )
```

**Native result:** `UInt64`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_GetPackSize(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c9a3171f7884100"></a>
## `Xz_GetUnpackSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CXzStream *` | Parameter of the source C declaration. |

```c
UInt64 Xz_GetUnpackSize ( const CXzStream * p )
```

**Native result:** `UInt64`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_GetUnpackSize(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_204286e8e6b2c457"></a>
## `Xz_ParseHeader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzStreamFlags *` | Parameter of the source C declaration. |
| `buf` | `const Byte *` | Parameter of the source C declaration. |

```c
SRes Xz_ParseHeader ( CXzStreamFlags * p , const Byte * buf )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_ParseHeader(p := input_p; buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_208413b13a59d0cf"></a>
## `Xz_ReadHeader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzStreamFlags *` | Parameter of the source C declaration. |
| `inStream` | `ISeqInStreamPtr` | Parameter of the source C declaration. |

```c
SRes Xz_ReadHeader ( CXzStreamFlags * p , ISeqInStreamPtr inStream )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_ReadHeader(p := input_p; inStream := input_inStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee478932fdf30738"></a>
## `Xz_ReadVarInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const Byte *` | Parameter of the source C declaration. |
| `maxSize` | `size_t` | Parameter of the source C declaration. |
| `value` | `UInt64 *` | Parameter of the source C declaration. |

```c
EXTERN_C_BEGIN unsigned Xz_ReadVarInt ( const Byte * p , size_t maxSize , UInt64 * value )
```

Xz.h - Xz interface Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN unsigned`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_ReadVarInt(p := input_p; maxSize := input_maxSize; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L1) · [Xz.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L24)


<a id="method-capi_fc3533fc3bb7331a"></a>
## `Xz_StateCoder_Bc_SetFromMethod_Func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `IStateCoder *` | Parameter of the source C declaration. |
| `id` | `UInt64` | Parameter of the source C declaration. |
| `func` | `Xz_Func_BcFilterStateBase_Filter` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes Xz_StateCoder_Bc_SetFromMethod_Func ( IStateCoder * p , UInt64 id , Xz_Func_BcFilterStateBase_Filter func , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(p := input_p; id := input_id; func := input_func; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L198)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e35c24a860241f74"></a>
## `Xz_WriteVarInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `Byte *` | Parameter of the source C declaration. |
| `v` | `UInt64` | Parameter of the source C declaration. |

```c
unsigned Xz_WriteVarInt ( Byte * buf , UInt64 v )
```

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\lzma_sdk\Xz_WriteVarInt(buf := input_buf; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5abc4ae0f7388288"></a>
## `Xzs_Construct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzs *` | Parameter of the source C declaration. |

```c
void Xzs_Construct ( CXzs * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Xzs_Construct(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f42c4c91a787cc2"></a>
## `Xzs_Free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzs *` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
void Xzs_Free ( CXzs * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\Xzs_Free(p := input_p; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4022215fd42b336"></a>
## `Xzs_GetNumBlocks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CXzs *` | Parameter of the source C declaration. |

```c
UInt64 Xzs_GetNumBlocks ( const CXzs * p )
```

**Native result:** `UInt64`.

**Call shape:**

```lm2
archive\lzma_sdk\Xzs_GetNumBlocks(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4f6d97e7e1ed5b9"></a>
## `Xzs_GetUnpackSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const CXzs *` | Parameter of the source C declaration. |

```c
UInt64 Xzs_GetUnpackSize ( const CXzs * p )
```

**Native result:** `UInt64`.

**Call shape:**

```lm2
archive\lzma_sdk\Xzs_GetUnpackSize(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L150)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d5563a82d6a5a9c"></a>
## `Xzs_ReadBackward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `CXzs *` | Parameter of the source C declaration. |
| `inStream` | `ILookInStreamPtr` | Parameter of the source C declaration. |
| `startOffset` | `Int64 *` | Parameter of the source C declaration. |
| `progress` | `ICompressProgressPtr` | Parameter of the source C declaration. |
| `alloc` | `ISzAllocPtr` | Parameter of the source C declaration. |

```c
SRes Xzs_ReadBackward ( CXzs * p , ILookInStreamPtr inStream , Int64 * startOffset , ICompressProgressPtr progress , ISzAllocPtr alloc )
```

Xzs_ReadBackward() must be called for empty CXzs object. Xzs_ReadBackward() can return non empty object with (p->num != 0) even in case of error.

**Native result:** `SRes`.

**Call shape:**

```lm2
archive\lzma_sdk\Xzs_ReadBackward(p := input_p; inStream := input_inStream; startOffset := input_startOffset; progress := input_progress; alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L143) · [Xz.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L147)


<a id="method-capi_f1defc5b6872b893"></a>
## `z7_AlignedAlloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * z7_AlignedAlloc ( size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_AlignedAlloc(size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbdda0adf6b5f3a9"></a>
## `z7_AlignedFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |

```c
void z7_AlignedFree ( void * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_AlignedFree(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff151bc923abdc1f"></a>
## `z7_BranchConvSt_X86_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |
| `state` | `UInt32 *` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConvSt_X86_Dec ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Dec(data := input_data; size := input_size; pc := input_pc; state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3f194cd65c394fe"></a>
## `z7_BranchConvSt_X86_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |
| `state` | `UInt32 *` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConvSt_X86_Enc ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Enc(data := input_data; size := input_size; pc := input_pc; state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c9ce546919d813e"></a>
## `z7_BranchConv_ARM64_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_ARM64_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Dec(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a2cf273a70493174"></a>
## `z7_BranchConv_ARM64_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_ARM64_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Enc(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35bfc5d3cd7c5b31"></a>
## `z7_BranchConv_ARMT_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_ARMT_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Dec(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e5db40db9c4326a"></a>
## `z7_BranchConv_ARMT_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_ARMT_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Enc(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eef83e40d737c30b"></a>
## `z7_BranchConv_ARM_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_ARM_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Dec(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6af1ada2d827e494"></a>
## `z7_BranchConv_ARM_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_ARM_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Enc(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83b03597fad83491"></a>
## `z7_BranchConv_IA64_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_IA64_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Dec(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5f45196498a6485"></a>
## `z7_BranchConv_IA64_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_IA64_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Enc(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18ed28288f3866e2"></a>
## `z7_BranchConv_PPC_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_PPC_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Dec(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28c433a141d7c620"></a>
## `z7_BranchConv_PPC_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_PPC_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Enc(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc33850622dff097"></a>
## `z7_BranchConv_RISCV_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_RISCV_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Dec(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_10658db91cc58661"></a>
## `z7_BranchConv_RISCV_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_RISCV_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Enc(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_faec3c867d44ea03"></a>
## `z7_BranchConv_SPARC_Dec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_SPARC_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Dec(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eaa9173fe6d60cde"></a>
## `z7_BranchConv_SPARC_Enc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `Byte *` | Parameter of the source C declaration. |
| `size` | `SizeT` | Parameter of the source C declaration. |
| `pc` | `UInt32` | Parameter of the source C declaration. |

```c
Byte * z7_BranchConv_SPARC_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Enc(data := input_data; size := input_size; pc := input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7286ebdd682fea0"></a>
## `z7_GetFunc_CrcUpdate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `algo` | `unsigned` | Parameter of the source C declaration. |

```c
Z7_CRC_UPDATE_FUNC z7_GetFunc_CrcUpdate ( unsigned algo )
```

**Native result:** `Z7_CRC_UPDATE_FUNC`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_GetFunc_CrcUpdate(algo := input_algo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c062609fa27ee2a7"></a>
## `z7_LargePage_Set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flags` | `UInt32` | Parameter of the source C declaration. |
| `pageSize` | `size_t` | Parameter of the source C declaration. |
| `threshold` | `size_t` | Parameter of the source C declaration. |

```c
void z7_LargePage_Set ( UInt32 flags , size_t pageSize , size_t threshold )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_LargePage_Set(flags := input_flags; pageSize := input_pageSize; threshold := input_threshold)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af4a9199a63fb5ff"></a>
## `z7_SwapBytes2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `UInt16 *` | Parameter of the source C declaration. |
| `numItems` | `size_t` | Parameter of the source C declaration. |

```c
EXTERN_C_BEGIN void z7_SwapBytes2 ( UInt16 * data , size_t numItems )
```

SwapBytes.h -- Byte Swap conversion filter 2023-04-02 : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_SwapBytes2(data := input_data; numItems := input_numItems)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SwapBytes.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L1) · [SwapBytes.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L11)


<a id="method-capi_5458b0869ad0b376"></a>
## `z7_SwapBytes4`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `UInt32 *` | Parameter of the source C declaration. |
| `numItems` | `size_t` | Parameter of the source C declaration. |

```c
void z7_SwapBytes4 ( UInt32 * data , size_t numItems )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_SwapBytes4(data := input_data; numItems := input_numItems)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SwapBytes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a9b04cfcbe9285d"></a>
## `z7_SwapBytesPrepare`

### Arguments

No arguments.

```c
void z7_SwapBytesPrepare ( void )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_SwapBytesPrepare()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [SwapBytes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19e9ddf857a22d2f"></a>
## `z7_sysctlbyname_Get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `name` | `const char *` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `bufSize` | `size_t *` | Parameter of the source C declaration. |

```c
int z7_sysctlbyname_Get ( const char * name , void * buf , size_t * bufSize )
```

MY_HWCAP_CHECK_FUNC (SHA3)

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get(name := input_name; buf := input_buf; bufSize := input_bufSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [CpuArch.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L942) · [CpuArch.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L713)


<a id="method-capi_3108367a2ce8d9cc"></a>
## `z7_sysctlbyname_Get_UInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `name` | `const char *` | Parameter of the source C declaration. |
| `val` | `UInt32 *` | Parameter of the source C declaration. |

```c
int z7_sysctlbyname_Get_UInt32 ( const char * name , UInt32 * val )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(name := input_name; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [CpuArch.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L714)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63c63ab0931369dd"></a>
## `z7_x86_cpuid`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `UInt32 [ 4 ]` | Parameter of the source C declaration. |
| `function` | `UInt32` | Parameter of the source C declaration. |

```c
EXTERN_C_BEGIN void Z7_FASTCALL z7_x86_cpuid ( UInt32 a [ 4 ] , UInt32 function )
```

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_x86_cpuid(a := input_a; function := input_function)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [CpuArch.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L671)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca4d8666c20ba872"></a>
## `z7_x86_cpuid_GetMaxFunc`

### Arguments

No arguments.

```c
UInt32 Z7_FASTCALL z7_x86_cpuid_GetMaxFunc ( void )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Call shape:**

```lm2
archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [CpuArch.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L672)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
