# archives:lzma_sdk — method reference

Pinned source version: `26.06`. License: Public domain with explicit unrestricted SDK permission grant.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_2ad73c6d2b3f9ad9"></a>
## `AesCbc_Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte-aligned AES working storage containing the IV/counter, key mode and expanded round keys. † |
| `data` | `@Byte` | 16-byte-aligned data blocks transformed in place by the selected AES mode. † |
| `numBlocks` | `size_t` | Number of 16-byte AES blocks in the data buffer. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Decode ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`AesCbc_Decode`](../archive.lm2#L6337):**

```lm2
archive\lzma_sdk\AesCbc_Decode(input_ivAes input_data input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L48)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_942b95dff400e6b2"></a>
## `AesCbc_Decode_HW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte-aligned AES working storage containing the IV/counter, key mode and expanded round keys. † |
| `data` | `@Byte` | 16-byte-aligned data blocks transformed in place by the selected AES mode. † |
| `numBlocks` | `size_t` | Number of 16-byte AES blocks in the data buffer. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Decode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`AesCbc_Decode_HW`](../archive.lm2#L6344):**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW(input_ivAes input_data input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7a269f099b0dce42"></a>
## `AesCbc_Decode_HW_256`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte-aligned AES working storage containing the IV/counter, key mode and expanded round keys. † |
| `data` | `@Byte` | 16-byte-aligned data blocks transformed in place by the selected AES mode. † |
| `numBlocks` | `size_t` | Number of 16-byte AES blocks in the data buffer. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Decode_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`AesCbc_Decode_HW_256`](../archive.lm2#L6351):**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW_256(input_ivAes input_data input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L55)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6c112a4d19b29c3e"></a>
## `AesCbc_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte-aligned AES working storage containing the IV/counter, key mode and expanded round keys. † |
| `data` | `@Byte` | 16-byte-aligned data blocks transformed in place by the selected AES mode. † |
| `numBlocks` | `size_t` | Number of 16-byte AES blocks in the data buffer. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Encode ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`AesCbc_Encode`](../archive.lm2#L6358):**

```lm2
archive\lzma_sdk\AesCbc_Encode(input_ivAes input_data input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L47)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_27a1ccc3c5d43a84"></a>
## `AesCbc_Encode_HW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte-aligned AES working storage containing the IV/counter, key mode and expanded round keys. † |
| `data` | `@Byte` | 16-byte-aligned data blocks transformed in place by the selected AES mode. † |
| `numBlocks` | `size_t` | Number of 16-byte AES blocks in the data buffer. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Encode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`AesCbc_Encode_HW`](../archive.lm2#L6365):**

```lm2
archive\lzma_sdk\AesCbc_Encode_HW(input_ivAes input_data input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2676b74105034e19"></a>
## `AesCbc_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte aligned pointer to iv+keyMode+roundKeys sequence: UInt32[AES_NUM_IVMRK_WORDS] |
| `iv` | `@const_Byte` | Input 16-byte initialization vector copied into the AES working state. † |

```c
void AesCbc_Init ( UInt32 * ivAes , const Byte * iv )
```

ivAes - 16-byte aligned pointer to iv+keyMode+roundKeys sequence: UInt32[AES_NUM_IVMRK_WORDS]

**Native result:** `void`.

**Call shape [`AesCbc_Init`](../archive.lm2#L6398):**

```lm2
archive\lzma_sdk\AesCbc_Init(input_ivAes input_iv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L27) · [Aes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L28)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_20946b57b8db9665"></a>
## `AesCtr_Code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte-aligned AES working storage containing the IV/counter, key mode and expanded round keys. † |
| `data` | `@Byte` | 16-byte-aligned data blocks transformed in place by the selected AES mode. † |
| `numBlocks` | `size_t` | Number of 16-byte AES blocks in the data buffer. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCtr_Code ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`AesCtr_Code`](../archive.lm2#L6372):**

```lm2
archive\lzma_sdk\AesCtr_Code(input_ivAes input_data input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L49)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_05da4b3a9aca36f0"></a>
## `AesCtr_Code_HW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte-aligned AES working storage containing the IV/counter, key mode and expanded round keys. † |
| `data` | `@Byte` | 16-byte-aligned data blocks transformed in place by the selected AES mode. † |
| `numBlocks` | `size_t` | Number of 16-byte AES blocks in the data buffer. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCtr_Code_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`AesCtr_Code_HW`](../archive.lm2#L6379):**

```lm2
archive\lzma_sdk\AesCtr_Code_HW(input_ivAes input_data input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L53)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a0c674a8a37988a6"></a>
## `AesCtr_Code_HW_256`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte-aligned AES working storage containing the IV/counter, key mode and expanded round keys. † |
| `data` | `@Byte` | 16-byte-aligned data blocks transformed in place by the selected AES mode. † |
| `numBlocks` | `size_t` | Number of 16-byte AES blocks in the data buffer. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCtr_Code_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`AesCtr_Code_HW_256`](../archive.lm2#L6386):**

```lm2
archive\lzma_sdk\AesCtr_Code_HW_256(input_ivAes input_data input_numBlocks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L56)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fc7b57454c26dcce"></a>
## `AesGenTables`

### Arguments

No arguments.

**LMX result type:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void AesGenTables ( void )
```

Call AesGenTables one time before other AES functions

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape [`AesGenTables`](../archive.lm2#L6744):**

```lm2
archive\lzma_sdk\AesGenTables()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [Aes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L13) · [Aes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L14)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7892b6e326a9b602"></a>
## `Aes_SetKey_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aes` | `@UInt32` | 16-byte-aligned output storage for the key mode and expanded AES round keys. † |
| `key` | `@const_Byte` | Input AES key bytes, with keySize selecting a 16-, 24- or 32-byte key. † |
| `keySize` | `uint` | Length or extent of the data referenced by `key`. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL Aes_SetKey_Dec ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`Aes_SetKey_Dec`](../archive.lm2#L6412):**

```lm2
archive\lzma_sdk\Aes_SetKey_Dec(input_aes input_key input_keySize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L25)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d846925604349a1c"></a>
## `Aes_SetKey_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aes` | `@UInt32` | 16-byte-aligned output storage for the key mode and expanded AES round keys. † |
| `key` | `@const_Byte` | Input AES key bytes, with keySize selecting a 16-, 24- or 32-byte key. † |
| `keySize` | `uint` | Length or extent of the data referenced by `key`. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL Aes_SetKey_Enc ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`Aes_SetKey_Enc`](../archive.lm2#L6419):**

```lm2
archive\lzma_sdk\Aes_SetKey_Enc(input_aes input_key input_keySize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Aes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L24)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a840e354f802908e"></a>
## `AlignOffsetAlloc_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CAlignOffsetAlloc` | Allocator wrapper containing base allocator, alignment exponent and offset, whose allocation interface is installed. † |

```c
void AlignOffsetAlloc_CreateVTable ( CAlignOffsetAlloc * p )
```

**Native result:** `void`.

**Call shape [`AlignOffsetAlloc_CreateVTable`](../archive.lm2#L6853):**

```lm2
archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L71) · [Alloc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L69)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_90914f9d3a13ff56"></a>
## `AutoResetEvent_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CAutoResetEvent` | Thread-synchronization event object. † |
| `signaled` | `int` | Whether the event is initially in the signaled state. † |

**LMX result type:** `WRes`.

```c
WRes AutoResetEvent_Create ( CAutoResetEvent * p , int signaled )
```

**Native result:** `WRes`.

**Call shape [`AutoResetEvent_Create`](../archive.lm2#L5290):**

```lm2
archive\lzma_sdk\AutoResetEvent_Create(input_p input_signaled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_45ec1972e46fec82"></a>
## `AutoResetEvent_CreateNotSignaled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CAutoResetEvent` | Thread-synchronization event object. † |

**LMX result type:** `WRes`.

```c
WRes AutoResetEvent_CreateNotSignaled ( CAutoResetEvent * p )
```

**Native result:** `WRes`.

**Call shape [`AutoResetEvent_CreateNotSignaled`](../archive.lm2#L6863):**

```lm2
archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L174)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_28d847c3263ec752"></a>
## `AutoResetEvent_OptCreate_And_Reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CAutoResetEvent` | Thread-synchronization event object. † |

**LMX result type:** `WRes`.

```c
WRes AutoResetEvent_OptCreate_And_Reset ( CAutoResetEvent * p )
```

**Native result:** `WRes`.

**Call shape [`AutoResetEvent_OptCreate_And_Reset`](../archive.lm2#L6868):**

```lm2
archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a7fbb0305abbd0f6"></a>
## `Bcj2Dec_Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBcj2Dec` | BCJ2 x86 decoder state containing four input streams, output bounds, instruction address and range-decoding probabilities. † |

**LMX result type:** `SRes`.

```c
SRes Bcj2Dec_Decode ( CBcj2Dec * p )
```

**Result:** SZ_OK
SZ_ERROR_DATA : if data in 5 starting bytes of BCJ2_STREAM_RC stream are not correct

**Call shape [`Bcj2Dec_Decode`](../archive.lm2#L6879):**

```lm2
archive\lzma_sdk\Bcj2Dec_Decode(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Bcj2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-28)

Source: [Bcj2.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L117) · [Bcj2.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L122) · [Bcj2.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3e211903061412d0"></a>
## `Bcj2Dec_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBcj2Dec` | BCJ2 x86 decoder state containing four input streams, output bounds, instruction address and range-decoding probabilities. † |

```c
void Bcj2Dec_Init ( CBcj2Dec * p )
```

Note: Bcj2Dec_Init() sets (CBcj2Dec::ip = 0) if (ip != 0) property is required, the caller must set CBcj2Dec::ip after Bcj2Dec_Init()

UInt32 bcj2_stats[256 + 2][2];

**Native result:** `void`.

**Call shape [`Bcj2Dec_Init`](../archive.lm2#L6889):**

```lm2
archive\lzma_sdk\Bcj2Dec_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Bcj2.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-16)

Source: [Bcj2.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.c#L14) · [Bcj2.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L110) · [Bcj2.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L114) · [Bcj2.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8059e7128a56d11b"></a>
## `Bcj2Enc_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBcj2Enc` | BCJ2 x86 encoder state containing source/output stream positions, branch-conversion state and range-coder probabilities. † |

```c
void Bcj2Enc_Encode ( CBcj2Enc * p )
```

at exit: p->State < BCJ2_NUM_STREAMS : we need more buffer space for output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : after fully encoded stream

**Native result:** `void`.

**Call shape [`Bcj2Enc_Encode`](../archive.lm2#L6901):**

```lm2
archive\lzma_sdk\Bcj2Enc_Encode(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bcj2.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L294) · [Bcj2.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L302) · [Bcj2.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L289)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_df1b693f0808e2ca"></a>
## `Bcj2Enc_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBcj2Enc` | BCJ2 x86 encoder state containing source/output stream positions, branch-conversion state and range-coder probabilities. † |

```c
void Bcj2Enc_Init ( CBcj2Enc * p )
```

**Native result:** `void`.

**Call shape [`Bcj2Enc_Init`](../archive.lm2#L6906):**

```lm2
archive\lzma_sdk\Bcj2Enc_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bcj2.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L291) · [Bcj2.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L289)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_eae20e335b424a73"></a>
## `BigAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
void * BigAlloc ( size_t size )
```

**Native result:** `void *`.

**Call shape [`BigAlloc`](../archive.lm2#L7603):**

```lm2
archive\lzma_sdk\BigAlloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L53)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_81c2d4af3b85613f"></a>
## `BigFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@` | Memory block released through the matching SDK allocator. † |

```c
void BigFree ( void * address )
```

**Native result:** `void`.

**Call shape [`BigFree`](../archive.lm2#L6809):**

```lm2
archive\lzma_sdk\BigFree(input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L54)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f66efaa964e1378f"></a>
## `Bt3Zip_MatchFinder_GetMatches`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |
| `distances` | `@UInt32` | Output sequence of match-length and backward-distance pairs found at the current position. † |

**LMX result type:** `@UInt32`.

```c
UInt32 * Bt3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )
```

**Native result:** `UInt32 *`.

**Call shape [`Bt3Zip_MatchFinder_GetMatches`](../archive.lm2#L5677):**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(input_p input_distances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L150)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f5de13fc57269c4c"></a>
## `Bt3Zip_MatchFinder_Skip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |
| `num` | `UInt32` | Number of input positions to advance while maintaining the match-finder history. † |

```c
void Bt3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )
```

**Native result:** `void`.

**Call shape [`Bt3Zip_MatchFinder_Skip`](../archive.lm2#L5628):**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(input_p input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L153)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0c38f24d9a2682f0"></a>
## `Buf_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBuf` | Buffer descriptor containing its byte-data pointer and allocated size. † |
| `size` | `size_t` | Number of bytes allocated for the buffer data. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `int`.

```c
int Buf_Create ( CBuf * p , size_t size , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Call shape [`Buf_Create`](../archive.lm2#L5315):**

```lm2
archive\lzma_sdk\Buf_Create(input_p input_size input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zBuf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-14)

Source: [7zBuf.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L18) · [7zBuf.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L15)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1b70b6dc7a2d51c0"></a>
## `Buf_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBuf` | Buffer descriptor containing its byte-data pointer and allocated size. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void Buf_Free ( CBuf * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`Buf_Free`](../archive.lm2#L5301):**

```lm2
archive\lzma_sdk\Buf_Free(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zBuf.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-31)

Source: [7zBuf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L19) · [7zBuf.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L15)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_63c5cf29c35b6006"></a>
## `Buf_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBuf` | Buffer descriptor containing its byte-data pointer and allocated size. † |

```c
void Buf_Init ( CBuf * p )
```

7zBuf.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

**Native result:** `void`.

**Call shape [`Buf_Init`](../archive.lm2#L6916):**

```lm2
archive\lzma_sdk\Buf_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zBuf.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-8)

Source: [7zBuf.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.c#L1) · [7zBuf.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L17) · [7zBuf.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L15)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c582f59ae58c28ad"></a>
## `CPU_IsSupported_AES`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AES ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_AES`](../archive.lm2#L6646):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AES()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [CpuArch.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-459) · [CpuArch.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-855)

Source: [CpuArch.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L679)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_52cfaa9f009e8a94"></a>
## `CPU_IsSupported_AVX`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AVX ( void )
```

#define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_AVX`](../archive.lm2#L6654):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-646)

Source: [CpuArch.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L638) · [CpuArch.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L680)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a47506ef3bc93ebb"></a>
## `CPU_IsSupported_AVX2`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AVX2 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_AVX2`](../archive.lm2#L6659):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-706)

Source: [CpuArch.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L681)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d7824457f35ea9ff"></a>
## `CPU_IsSupported_AVX512F_AVX512VL`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AVX512F_AVX512VL ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_AVX512F_AVX512VL`](../archive.lm2#L6664):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-722)

Source: [CpuArch.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L682)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f04d01dd518d977e"></a>
## `CPU_IsSupported_CMOV`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_CMOV ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_CMOV`](../archive.lm2#L6669):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CMOV()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-421)

Source: [CpuArch.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L684)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_95ae6796c331c2a8"></a>
## `CPU_IsSupported_CRC32`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_CRC32 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_CRC32`](../archive.lm2#L6674):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRC32()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [CpuArch.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-787) · [CpuArch.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-825)

Source: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_565a367ae57cb878"></a>
## `CPU_IsSupported_CRYPTO`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_CRYPTO ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_CRYPTO`](../archive.lm2#L6679):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRYPTO()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-788)

Source: [CpuArch.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L699)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c8150c777608f132"></a>
## `CPU_IsSupported_NEON`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_NEON ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_NEON`](../archive.lm2#L6684):**

```lm2
archive\lzma_sdk\CPU_IsSupported_NEON()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [CpuArch.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-789) · [CpuArch.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-830) · [CpuArch.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-904) · [CpuArch.c:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-920)

Source: [CpuArch.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L696)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7c7518aadd760ace"></a>
## `CPU_IsSupported_PageGB`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_PageGB ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_PageGB`](../archive.lm2#L6689):**

```lm2
archive\lzma_sdk\CPU_IsSupported_PageGB()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-767)

Source: [CpuArch.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L691)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c05ee90bf75eca6f"></a>
## `CPU_IsSupported_SHA`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SHA`](../archive.lm2#L6694):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-474)

Source: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4a61c69e3932e676"></a>
## `CPU_IsSupported_SHA1`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA1 ( void )
```

BoolInt CPU_IsSupported_SHA3(void) { return z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SHA1`](../archive.lm2#L6700):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA1()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-853)

Source: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_604b8db1da78dfef"></a>
## `CPU_IsSupported_SHA2`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA2 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SHA2`](../archive.lm2#L6705):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-854)

Source: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d09769f6217928f5"></a>
## `CPU_IsSupported_SHA512`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA512 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SHA512`](../archive.lm2#L6710):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA512()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [CpuArch.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-488) · [CpuArch.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-835)

Source: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9da3ab7cee06be3a"></a>
## `CPU_IsSupported_SSE`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SSE ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SSE`](../archive.lm2#L6715):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-429)

Source: [CpuArch.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L685)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4af4cf51e493b35e"></a>
## `CPU_IsSupported_SSE2`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SSE2 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SSE2`](../archive.lm2#L6720):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-438)

Source: [CpuArch.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L686)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ffccfa8f4b710e81"></a>
## `CPU_IsSupported_SSE41`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SSE41 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SSE41`](../archive.lm2#L6725):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE41()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-469)

Source: [CpuArch.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L688)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bb2ed2a38975b3de"></a>
## `CPU_IsSupported_SSSE3`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SSSE3 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SSSE3`](../archive.lm2#L6730):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSSE3()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-464)

Source: [CpuArch.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L687)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8010c6263cdb9338"></a>
## `CPU_IsSupported_VAES_AVX2`

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_VAES_AVX2 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_VAES_AVX2`](../archive.lm2#L6735):**

```lm2
archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [CpuArch.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-750)

Source: [CpuArch.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L683)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bdf8aa0eb25c6746"></a>
## `Crc64GenerateTable`

### Arguments

No arguments.

**LMX result type:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL Crc64GenerateTable ( void )
```

extern UInt64 g_Crc64Table[];

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape [`Crc64GenerateTable`](../archive.lm2#L6759):**

```lm2
archive\lzma_sdk\Crc64GenerateTable()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d653177390a6a770"></a>
## `Crc64Update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `UInt64` | Running CRC accumulator to update with the supplied bytes. † |
| `data` | `const_void_ptr` | Input bytes included in the CRC calculation. † |
| `size` | `size_t` | Number of input bytes included in the CRC. † |

**LMX result type:** `UInt64_Z7_FASTCALL`.

```c
UInt64 Z7_FASTCALL Crc64Update ( UInt64 crc , const void * data , size_t size )
```

#define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

**Native result:** `UInt64 Z7_FASTCALL`.

**Call shape [`Crc64Update`](../archive.lm2#L4941):**

```lm2
archive\lzma_sdk\Crc64Update(input_crc input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bbee104113a18a45"></a>
## `CrcCalc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input bytes included in the CRC calculation. † |
| `size` | `size_t` | Number of input bytes included in the CRC. † |

**LMX result type:** `UInt32_Z7_FASTCALL`.

```c
UInt32 Z7_FASTCALL CrcCalc ( const void * data , size_t size )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Call shape [`CrcCalc`](../archive.lm2#L4980):**

```lm2
archive\lzma_sdk\CrcCalc(input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zCrc.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-298)

Source: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_191acfa161c0b61d"></a>
## `CrcGenerateTable`

### Arguments

No arguments.

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL CrcGenerateTable ( void )
```

Call CrcGenerateTable one time before other CRC functions

**Native result:** `void Z7_FASTCALL`.

**Call shape [`CrcGenerateTable`](../archive.lm2#L6800):**

```lm2
archive\lzma_sdk\CrcGenerateTable()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [7zCrc.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-308)

Source: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ab260654a8551074"></a>
## `CrcUpdate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `UInt32` | Running CRC accumulator to update with the supplied bytes. † |
| `data` | `const_void_ptr` | Input bytes included in the CRC calculation. † |
| `size` | `size_t` | Number of input bytes included in the CRC. † |

**LMX result type:** `UInt32_Z7_FASTCALL`.

```c
UInt32 Z7_FASTCALL CrcUpdate ( UInt32 crc , const void * data , size_t size )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Call shape [`CrcUpdate`](../archive.lm2#L4900):**

```lm2
archive\lzma_sdk\CrcUpdate(input_crc input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f75c164ad7ec90b1"></a>
## `CriticalSection_Delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cs` | `@CCriticalSection` | Critical-section synchronization object. † |

```c
void CriticalSection_Delete ( CCriticalSection * cs )
```

**Native result:** `void`.

**Call shape [`CriticalSection_Delete`](../archive.lm2#L6925):**

```lm2
archive\lzma_sdk\CriticalSection_Delete(input_cs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L247)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2c069425a15a5aea"></a>
## `CriticalSection_Enter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cs` | `@CCriticalSection` | Critical-section synchronization object. † |

```c
void CriticalSection_Enter ( CCriticalSection * cs )
```

**Native result:** `void`.

**Call shape [`CriticalSection_Enter`](../archive.lm2#L6930):**

```lm2
archive\lzma_sdk\CriticalSection_Enter(input_cs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L248)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0e29c4cc0e1cc50d"></a>
## `CriticalSection_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CCriticalSection` | Critical-section synchronization object. † |

**LMX result type:** `WRes`.

```c
WRes CriticalSection_Init ( CCriticalSection * p )
```

**Native result:** `WRes`.

**Call shape [`CriticalSection_Init`](../archive.lm2#L6944):**

```lm2
archive\lzma_sdk\CriticalSection_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L187)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_154423e34bfa02f4"></a>
## `CriticalSection_Leave`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cs` | `@CCriticalSection` | Critical-section synchronization object. † |

```c
void CriticalSection_Leave ( CCriticalSection * cs )
```

**Native result:** `void`.

**Call shape [`CriticalSection_Leave`](../archive.lm2#L6935):**

```lm2
archive\lzma_sdk\CriticalSection_Leave(input_cs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_144eadfc0744a1b0"></a>
## `Delta_Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@Byte` | Persistent 256-byte delta-filter history, initialized before processing and updated across blocks. † |
| `delta` | `uint` | Byte distance to the prior value used by the delta predictor, from 1 through 256. † |
| `data` | `@Byte` | Data bytes transformed in place between original values and delta differences. † |
| `size` | `SizeT` | Number of bytes transformed by this delta-filter call. † |

```c
void Delta_Decode ( Byte * state , unsigned delta , Byte * data , SizeT size )
```

**Native result:** `void`.

**Call shape [`Delta_Decode`](../archive.lm2#L5270):**

```lm2
archive\lzma_sdk\Delta_Decode(input_state input_delta input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Delta.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-89)

Source: [Delta.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L15)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bc446e375607c66a"></a>
## `Delta_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@Byte` | Persistent 256-byte delta-filter history, initialized before processing and updated across blocks. † |
| `delta` | `uint` | Byte distance to the prior value used by the delta predictor, from 1 through 256. † |
| `data` | `@Byte` | Data bytes transformed in place between original values and delta differences. † |
| `size` | `SizeT` | Number of bytes transformed by this delta-filter call. † |

```c
void Delta_Encode ( Byte * state , unsigned delta , Byte * data , SizeT size )
```

**Native result:** `void`.

**Call shape [`Delta_Encode`](../archive.lm2#L5278):**

```lm2
archive\lzma_sdk\Delta_Encode(input_state input_delta input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Delta.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-16)

Source: [Delta.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L14)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a5ff9fe9acfe68f4"></a>
## `Delta_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@Byte` | Persistent 256-byte delta-filter history, initialized before processing and updated across blocks. † |

**LMX result type:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void Delta_Init ( Byte * state )
```

Delta.h -- Delta converter 2023-03-03 : Igor Pavlov : Public domain

Delta.c -- Delta converter
2021-02-09 : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape [`Delta_Init`](../archive.lm2#L6844):**

```lm2
archive\lzma_sdk\Delta_Init(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Delta.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-8)

Source: [Delta.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.c#L1) · [Delta.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L1) · [Delta.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L13)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c48af674e304c716"></a>
## `DynBuf_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CDynBuf` | Growable byte buffer containing data storage, capacity and current write position. † |

```c
void DynBuf_Construct ( CDynBuf * p )
```

7zBuf2.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

**Native result:** `void`.

**Call shape [`DynBuf_Construct`](../archive.lm2#L6954):**

```lm2
archive\lzma_sdk\DynBuf_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zBuf2.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-10)

Source: [7zBuf2.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf2.c#L1) · [7zBuf.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L28) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_80f32b08facb9c83"></a>
## `DynBuf_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CDynBuf` | Growable byte buffer containing data storage, capacity and current write position. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void DynBuf_Free ( CDynBuf * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`DynBuf_Free`](../archive.lm2#L5326):**

```lm2
archive\lzma_sdk\DynBuf_Free(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zBuf2.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-46)

Source: [7zBuf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L31) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_14104f65dd6358ab"></a>
## `DynBuf_SeekToBeg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CDynBuf` | Growable byte buffer containing data storage, capacity and current write position. † |

```c
void DynBuf_SeekToBeg ( CDynBuf * p )
```

**Native result:** `void`.

**Call shape [`DynBuf_SeekToBeg`](../archive.lm2#L6959):**

```lm2
archive\lzma_sdk\DynBuf_SeekToBeg(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zBuf2.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-17)

Source: [7zBuf.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L29) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_98a720ba8fdfaefb"></a>
## `DynBuf_Write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CDynBuf` | Growable byte buffer containing data storage, capacity and current write position. † |
| `buf` | `@const_Byte` | Source bytes appended at the dynamic buffer current position. † |
| `size` | `size_t` | Number of source bytes copied into the dynamic buffer. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `int`.

```c
int DynBuf_Write ( CDynBuf * p , const Byte * buf , size_t size , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Call shape [`DynBuf_Write`](../archive.lm2#L5342):**

```lm2
archive\lzma_sdk\DynBuf_Write(input_p input_buf input_size input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zBuf2.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-22)

Source: [7zBuf.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L30) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_019441e4d53cf820"></a>
## `Event_Close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CEvent` | Thread-synchronization event object. † |

**LMX result type:** `WRes`.

```c
WRes Event_Close ( CEvent * p )
```

**Native result:** `WRes`.

**Call shape [`Event_Close`](../archive.lm2#L6969):**

```lm2
archive\lzma_sdk\Event_Close(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L218)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a6c750fdea97b767"></a>
## `Event_Reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CEvent` | Thread-synchronization event object. † |

**LMX result type:** `WRes`.

```c
WRes Event_Reset ( CEvent * p )
```

**Native result:** `WRes`.

**Call shape [`Event_Reset`](../archive.lm2#L6974):**

```lm2
archive\lzma_sdk\Event_Reset(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L170)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_42860ba0a64c2595"></a>
## `Event_Set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CEvent` | Thread-synchronization event object. † |

**LMX result type:** `WRes`.

```c
WRes Event_Set ( CEvent * p )
```

**Native result:** `WRes`.

**Call shape [`Event_Set`](../archive.lm2#L6979):**

```lm2
archive\lzma_sdk\Event_Set(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1ccd7fff138dfe5b"></a>
## `Event_Wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CEvent` | Thread-synchronization event object. † |

**LMX result type:** `WRes`.

```c
WRes Event_Wait ( CEvent * p )
```

**Native result:** `WRes`.

**Call shape [`Event_Wait`](../archive.lm2#L6984):**

```lm2
archive\lzma_sdk\Event_Wait(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1ae921a255d716a5"></a>
## `FileInStream_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CFileInStream` | Seekable input adapter containing file handle, ISeekInStream callbacks and last operating-system I/O result. † |

```c
void FileInStream_CreateVTable ( CFileInStream * p )
```

**Native result:** `void`.

**Call shape [`FileInStream_CreateVTable`](../archive.lm2#L6993):**

```lm2
archive\lzma_sdk\FileInStream_CreateVTable(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-423)

Source: [7zFile.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L77) · [7zFile.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L75)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e5c38d8c75813511"></a>
## `FileOutStream_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CFileOutStream` | Output adapter containing file handle, ISeqOutStream callbacks and last operating-system I/O result. † |

```c
void FileOutStream_CreateVTable ( CFileOutStream * p )
```

**Native result:** `void`.

**Call shape [`FileOutStream_CreateVTable`](../archive.lm2#L7002):**

```lm2
archive\lzma_sdk\FileOutStream_CreateVTable(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-440)

Source: [7zFile.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L87) · [7zFile.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L85)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ba03e4c3ec966d20"></a>
## `FileSeqInStream_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CFileSeqInStream` | Sequential input adapter containing file handle, ISeqInStream callbacks and last operating-system I/O result. † |

```c
void FileSeqInStream_CreateVTable ( CFileSeqInStream * p )
```

**Native result:** `void`.

**Call shape [`FileSeqInStream_CreateVTable`](../archive.lm2#L7011):**

```lm2
archive\lzma_sdk\FileSeqInStream_CreateVTable(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-399)

Source: [7zFile.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L67) · [7zFile.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L65)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bfcf00c1bb1e0d60"></a>
## `File_Close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |

**LMX result type:** `WRes`.

```c
WRes File_Close ( CSzFile * p )
```

**Native result:** `WRes`.

**Call shape [`File_Close`](../archive.lm2#L7386):**

```lm2
archive\lzma_sdk\File_Close(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-115)

Source: [7zFile.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L46)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cef4c69fcb86a3ed"></a>
## `File_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |

```c
void File_Construct ( CSzFile * p )
```

ReadFile and WriteFile functions in Windows have BUG: If you Read or Write 64MB or more (probably min_failure_size = 64MB - 32KB + 1) from/to Network file, it returns ERROR_NO_SYSTEM_RESOURCES (Insufficient system resources exist to complete the requested service). Probably in some version of Windows there are problems with other sizes: for 32 MB (maybe also for 16 MB). And message can be "Network connection was lost"

**Native result:** `void`.

**Call shape [`File_Construct`](../archive.lm2#L7398):**

```lm2
archive\lzma_sdk\File_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-40)

Source: [7zFile.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.c#L26) · [7zFile.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1c281f14de85fefe"></a>
## `File_GetLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `length` | `@UInt64` | Receives the file length in bytes. † |

**LMX result type:** `WRes`.

```c
WRes File_GetLength ( CSzFile * p , UInt64 * length )
```

**Native result:** `WRes`.

**Call shape [`File_GetLength`](../archive.lm2#L5955):**

```lm2
archive\lzma_sdk\File_GetLength(input_p input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-344)

Source: [7zFile.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L55)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_88b7ec68c55a7bc7"></a>
## `File_Read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `data` | `@` | Destination buffer receiving file bytes. † |
| `size` | `@size_t` | Requested byte count on entry; receives the number of bytes actually read. † |

**LMX result type:** `WRes`.

```c
WRes File_Read ( CSzFile * p , void * data , size_t * size )
```

reads max(*size, remain file's size) bytes

**Native result:** `WRes`.

**Call shape [`File_Read`](../archive.lm2#L5970):**

```lm2
archive\lzma_sdk\File_Read(input_p input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-155)

Source: [7zFile.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L48) · [7zFile.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L49)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8adcec46ac4d9fed"></a>
## `File_Seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `pos` | `@Int64` | Requested byte displacement relative to origin; receives the resulting absolute file position. † |
| `origin` | `ESzSeek` | Seek reference point: beginning, current position or file end. † |

**LMX result type:** `WRes`.

```c
WRes File_Seek ( CSzFile * p , Int64 * pos , ESzSeek origin )
```

**Native result:** `WRes`.

**Call shape [`File_Seek`](../archive.lm2#L5943):**

```lm2
archive\lzma_sdk\File_Seek(input_p input_pos input_origin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-283)

Source: [7zFile.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L54)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2ac31661116890ca"></a>
## `File_Write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `data` | `const_void_ptr` | Source bytes to write to the file. † |
| `size` | `@size_t` | Requested byte count on entry; receives the number of bytes actually written. † |

**LMX result type:** `WRes`.

```c
WRes File_Write ( CSzFile * p , const void * data , size_t * size )
```

writes *size bytes

**Native result:** `WRes`.

**Call shape [`File_Write`](../archive.lm2#L5929):**

```lm2
archive\lzma_sdk\File_Write(input_p input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-221)

Source: [7zFile.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L51) · [7zFile.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_76e59a883c275a6a"></a>
## `GetMatchesSpec1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lenLimit` | `UInt32` | Maximum number of bytes to compare for a candidate match. † |
| `curMatch` | `UInt32` | History position of the candidate from which the match-tree search starts. † |
| `pos` | `UInt32` | Logical current input position used to compute backward distances. † |
| `buffer` | `@const_Byte` | Pointer to the current input bytes compared with prior history positions. † |
| `son` | `@CLzRef` | Mutable array of binary-tree child references for history positions. † |
| `_cyclicBufferPos` | `size_t` | Current slot in the circular history-reference buffer. † |
| `_cyclicBufferSize` | `UInt32` | Number of circular history slots, equal to historySize + 1. † |
| `_cutValue` | `UInt32` | Limit on candidate tree links inspected for this match search. † |
| `distances` | `@UInt32` | Output sequence of match-length and backward-distance pairs found at the current position. † |
| `maxLen` | `UInt32` | Best match length already found; new reported matches must improve it. † |

**LMX result type:** `@UInt32`.

```c
UInt32 * GetMatchesSpec1 ( UInt32 lenLimit , UInt32 curMatch , UInt32 pos , const Byte * buffer , CLzRef * son , size_t _cyclicBufferPos , UInt32 _cyclicBufferSize , UInt32 _cutValue , UInt32 * distances , UInt32 maxLen )
```

**Native result:** `UInt32 *`.

**Call shape [`GetMatchesSpec1`](../archive.lm2#L4874):**

```lm2
archive\lzma_sdk\GetMatchesSpec1(input_lenLimit input_curMatch input_pos input_buffer input_son input__cyclicBufferPos input__cyclicBufferSize input__cutValue input_distances input_maxLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L117)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_231a075e47eb45ea"></a>
## `HandlePtr_Close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `@HANDLE` | Address of the operating-system handle to close and update. † |

**LMX result type:** `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER_Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER_EXTERN_C_BEGIN_WRes`.

```c
Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes HandlePtr_Close ( HANDLE * h )
```

#pragma message(" ==== _GNU_SOURCE set") we need _GNU_SOURCE for cpu_set_t, if we compile for MUSL

**Native result:** `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes`.

**Call shape [`HandlePtr_Close`](../archive.lm2#L7509):**

```lm2
archive\lzma_sdk\HandlePtr_Close(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L21) · [Threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L41)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0e9f6d0a4fac6cf0"></a>
## `Handle_WaitObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `HANDLE` | Synchronization object or thread handle whose signaled/completed state is awaited. † |

**LMX result type:** `WRes`.

```c
WRes Handle_WaitObject ( HANDLE h )
```

**Native result:** `WRes`.

**Call shape [`Handle_WaitObject`](../archive.lm2#L3971):**

```lm2
archive\lzma_sdk\Handle_WaitObject(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L42)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5d5cb52426b75b50"></a>
## `Hc3Zip_MatchFinder_GetMatches`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |
| `distances` | `@UInt32` | Output sequence of match-length and backward-distance pairs found at the current position. † |

**LMX result type:** `@UInt32`.

```c
UInt32 * Hc3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )
```

**Native result:** `UInt32 *`.

**Call shape [`Hc3Zip_MatchFinder_GetMatches`](../archive.lm2#L5683):**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(input_p input_distances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3dc5590b434607c3"></a>
## `Hc3Zip_MatchFinder_Skip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |
| `num` | `UInt32` | Number of input positions to advance while maintaining the match-finder history. † |

```c
void Hc3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )
```

**Native result:** `void`.

**Call shape [`Hc3Zip_MatchFinder_Skip`](../archive.lm2#L5634):**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(input_p input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L154)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c92c38cdfc7401b4"></a>
## `HeapSort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@UInt32` | Array of unsigned 32-bit values sorted in place. † |
| `size` | `size_t` | Number of 32-bit array elements to sort. † |

**LMX result type:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL HeapSort ( UInt32 * p , size_t size )
```

Sort.h -- Sort functions : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape [`HeapSort`](../archive.lm2#L6442):**

```lm2
archive\lzma_sdk\HeapSort(input_p input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sort.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L1) · [Sort.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L11)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9230b9fb3288f6ac"></a>
## `InFile_Open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `name` | `const_char_ptr` | Filesystem path opened for input or output; the W variant takes a wide-character path. † |

**LMX result type:** `WRes`.

```c
WRes InFile_Open ( CSzFile * p , const char * name )
```

**Native result:** `WRes`.

**Call shape [`InFile_Open`](../archive.lm2#L5908):**

```lm2
archive\lzma_sdk\InFile_Open(input_p input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-86)

Source: [7zFile.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b9e19c1fd3036a0a"></a>
## `InFile_OpenW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `name` | `@const_WCHAR` | Filesystem path opened for input or output; the W variant takes a wide-character path. † |

**LMX result type:** `WRes`.

```c
WRes InFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Native result:** `WRes`.

**Call shape [`InFile_OpenW`](../archive.lm2#L5982):**

```lm2
archive\lzma_sdk\InFile_OpenW(input_p input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-111)

Source: [7zFile.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L43)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b50c3dff15bacb2e"></a>
## `InterlockedDecrement`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addend` | `@LONG_volatile` | Shared integer changed atomically by adding or subtracting one. † |

**LMX result type:** `LONG`.

```c
LONG InterlockedDecrement ( LONG volatile * addend )
```

**Native result:** `LONG`.

**Call shape [`InterlockedDecrement`](../archive.lm2#L7519):**

```lm2
archive\lzma_sdk\InterlockedDecrement(input_addend)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L252)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8619afe34679b9b0"></a>
## `InterlockedIncrement`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addend` | `@LONG_volatile` | Shared integer changed atomically by adding or subtracting one. † |

**LMX result type:** `LONG`.

```c
LONG InterlockedIncrement ( LONG volatile * addend )
```

**Native result:** `LONG`.

**Call shape [`InterlockedIncrement`](../archive.lm2#L7524):**

```lm2
archive\lzma_sdk\InterlockedIncrement(input_addend)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0c8db74485af222b"></a>
## `LoadSecurityDlls`

### Arguments

No arguments.

```c
void LoadSecurityDlls ( void )
```

**Native result:** `void`.

**Call shape [`LoadSecurityDlls`](../archive.lm2#L6774):**

```lm2
archive\lzma_sdk\LoadSecurityDlls()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [DllSecur.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_601d0a1570807f6a"></a>
## `LookInStream_LookRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `buf` | `@` | Destination buffer for bytes obtained from the look-ahead input stream. † |
| `size` | `@size_t` | Requested maximum byte count on entry, replaced by the number of looked-at bytes copied and consumed. † |

**LMX result type:** `SRes`.

```c
SRes LookInStream_LookRead ( ILookInStreamPtr stream , void * buf , size_t * size )
```

**Native result:** `SRes`.

**Call shape [`LookInStream_LookRead`](../archive.lm2#L4729):**

```lm2
archive\lzma_sdk\LookInStream_LookRead(input_stream input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-67)

Source: [7zTypes.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L402)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5d8f69b62c82dc20"></a>
## `LookInStream_Read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `buf` | `@` | Destination buffer for bytes obtained from the look-ahead input stream. † |
| `size` | `size_t` | Exact number of bytes to read, with premature end treated as an error. † |

**LMX result type:** `SRes`.

```c
SRes LookInStream_Read ( ILookInStreamPtr stream , void * buf , size_t size )
```

**Native result:** `SRes`.

**Call shape [`LookInStream_Read`](../archive.lm2#L4743):**

```lm2
archive\lzma_sdk\LookInStream_Read(input_stream input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-91)

Source: [7zTypes.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L407)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_56f634c61f74c9bb"></a>
## `LookInStream_Read2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `buf` | `@` | Destination buffer for bytes obtained from the look-ahead input stream. † |
| `size` | `size_t` | Exact number of bytes to read, with premature end treated as an error. † |
| `errorType` | `SRes` | Error code returned if the stream ends before the requested number of bytes is read. † |

**LMX result type:** `SRes`.

```c
SRes LookInStream_Read2 ( ILookInStreamPtr stream , void * buf , size_t size , SRes errorType )
```

reads via ILookInStream::Read

**Native result:** `SRes`.

**Call shape [`LookInStream_Read2`](../archive.lm2#L4760):**

```lm2
archive\lzma_sdk\LookInStream_Read2(input_stream input_buf input_size input_errorType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-77)

Source: [7zTypes.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L405) · [7zTypes.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L406)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_abcac241f253cb48"></a>
## `LookInStream_SeekTo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `offset` | `UInt64` | Absolute byte offset to seek to in the input stream. † |

**LMX result type:** `SRes`.

```c
SRes LookInStream_SeekTo ( ILookInStreamPtr stream , UInt64 offset )
```

**Native result:** `SRes`.

**Call shape [`LookInStream_SeekTo`](../archive.lm2#L4715):**

```lm2
archive\lzma_sdk\LookInStream_SeekTo(input_stream input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-61)

Source: [7zTypes.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e185c0c5cb4c4dcc"></a>
## `LookToRead2_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLookToRead2` | Look-ahead adapter with the underlying seekable input stream, caller buffer, buffered-byte count and read position. † |
| `lookahead` | `int` | Selects whether Look prefetches extra bytes or limits reading to the requested amount. † |

```c
void LookToRead2_CreateVTable ( CLookToRead2 * p , int lookahead )
```

**Native result:** `void`.

**Call shape [`LookToRead2_CreateVTable`](../archive.lm2#L5353):**

```lm2
archive\lzma_sdk\LookToRead2_CreateVTable(input_p input_lookahead)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-167)

Source: [7zTypes.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L423) · [7zTypes.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L421)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_83e70464d4cc3ad9"></a>
## `LzFindPrepare`

### Arguments

No arguments.

```c
void LzFindPrepare ( void )
```

**Native result:** `void`.

**Call shape [`LzFindPrepare`](../archive.lm2#L6779):**

```lm2
archive\lzma_sdk\LzFindPrepare()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [LzFind.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2564707aa1fc50d4"></a>
## `Lzma2DecMtProps_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2DecMtProps` | LZMA2 decoder settings for single-thread buffer sizes and optional parallel thread/block limits. † |

```c
void Lzma2DecMtProps_Init ( CLzma2DecMtProps * p )
```

init to single-thread mode

**Native result:** `void`.

**Call shape [`Lzma2DecMtProps_Init`](../archive.lm2#L7030):**

```lm2
archive\lzma_sdk\Lzma2DecMtProps_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L24) · [Lzma2DecMt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L25) · [Lzma2DecMt.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L22)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_74f1966981851baf"></a>
## `Lzma2DecMt_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocMid` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `CLzma2DecMtHandle`.

```c
CLzma2DecMtHandle Lzma2DecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

**Native result:** `CLzma2DecMtHandle`.

**Call shape [`Lzma2DecMt_Create`](../archive.lm2#L4088):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Create(input_alloc input_allocMid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L43) · [Lzma2DecMt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L45)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_69d76e2ac2570be0"></a>
## `Lzma2DecMt_Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Handle of the LZMA2 decoder that coordinates streaming input, block decoding and optional worker threads. † |
| `prop` | `Byte` | Encoded LZMA2 dictionary-size property byte. † |
| `props` | `@const_CLzma2DecMtProps` | LZMA2 decoder settings for single-thread buffer sizes and optional parallel thread/block limits. † |
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |
| `outDataSize` | `@const_UInt64` | NULL means undefined |
| `finishMode` | `int` | 0 - partial unpacking is allowed, 1 - if lzma2 stream must be finished |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `inProcessed` | `@UInt64` | Output count of compressed bytes processed from the input stream. † |
| `isMT` | `@int` | out: (*isMT == 0), if single thread decoding was used |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2DecMt_Decode ( CLzma2DecMtHandle p , Byte prop , const CLzma2DecMtProps * props , ISeqOutStreamPtr outStream , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream , UInt64 * inProcessed , int * isMT , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape [`Lzma2DecMt_Decode`](../archive.lm2#L4457):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Decode(input_p input_prop input_props input_outStream input_outDataSize input_finishMode input_inStream input_inProcessed input_isMT input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L48) · [Lzma2DecMt.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L53) · [Lzma2DecMt.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L60) · [Lzma2DecMt.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L52) · [Lzma2DecMt.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L22)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c6cceee999a5a539"></a>
## `Lzma2DecMt_Destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Handle of the LZMA2 decoder that coordinates streaming input, block decoding and optional worker threads. † |

```c
void Lzma2DecMt_Destroy ( CLzma2DecMtHandle p )
```

**Native result:** `void`.

**Call shape [`Lzma2DecMt_Destroy`](../archive.lm2#L3395):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Destroy(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L46)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c7421b40f79c0dbc"></a>
## `Lzma2DecMt_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Handle of the LZMA2 decoder that coordinates streaming input, block decoding and optional worker threads. † |
| `prop` | `Byte` | Encoded LZMA2 dictionary-size property byte. † |
| `props` | `@const_CLzma2DecMtProps` | LZMA2 decoder settings for single-thread buffer sizes and optional parallel thread/block limits. † |
| `outDataSize` | `@const_UInt64` | Optional expected uncompressed size; NULL leaves the output size unspecified. † |
| `finishMode` | `int` | Zero allows partial output; one requires the LZMA2 stream to finish. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2DecMt_Init ( CLzma2DecMtHandle pp , Byte prop , const CLzma2DecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream )
```

**Native result:** `SRes`.

**Call shape [`Lzma2DecMt_Init`](../archive.lm2#L4477):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Init(input_pp input_prop input_props input_outDataSize input_finishMode input_inStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L68) · [Lzma2DecMt.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L22)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f776b3e127290b3f"></a>
## `Lzma2DecMt_Read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Handle of the LZMA2 decoder that coordinates streaming input, block decoding and optional worker threads. † |
| `data` | `@Byte` | Output buffer receiving the next portion of decompressed bytes. † |
| `outSize` | `@size_t` | Output-buffer capacity in bytes on entry; receives the number of decompressed bytes returned. † |
| `inStreamProcessed` | `@UInt64` | Output count of compressed bytes processed from the input stream. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2DecMt_Read ( CLzma2DecMtHandle pp , Byte * data , size_t * outSize , UInt64 * inStreamProcessed )
```

**Native result:** `SRes`.

**Call shape [`Lzma2DecMt_Read`](../archive.lm2#L4493):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Read(input_pp input_data input_outSize input_inStreamProcessed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2DecMt.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L74)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4215bfaa6c8fa089"></a>
## `Lzma2Dec_Allocate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |
| `prop` | `Byte` | Encoded LZMA2 dictionary-size property byte. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Dec_Allocate ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape [`Lzma2Dec_Allocate`](../archive.lm2#L5367):**

```lm2
archive\lzma_sdk\Lzma2Dec_Allocate(input_p input_prop input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Lzma2Dec.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-78)

Source: [Lzma2Dec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L31)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8e732bab9cfc1b56"></a>
## `Lzma2Dec_AllocateProbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |
| `prop` | `Byte` | Encoded LZMA2 dictionary-size property byte. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Dec_AllocateProbs ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape [`Lzma2Dec_AllocateProbs`](../archive.lm2#L5374):**

```lm2
archive\lzma_sdk\Lzma2Dec_AllocateProbs(input_p input_prop input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Lzma2Dec.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-71)

Source: [Lzma2Dec.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L30)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ad8be639ead7ed24"></a>
## `Lzma2Dec_DecodeToBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ELzmaFinishMode` | Whether decoding may stop at the output limit or must also reach the stream end marker. † |
| `status` | `@ELzmaStatus` | Output decoding status distinguishing end-marker completion, incomplete stream and need for more input. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Dec_DecodeToBuf ( CLzma2Dec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

**Native result:** `SRes`.

**Call shape [`Lzma2Dec_DecodeToBuf`](../archive.lm2#L5440):**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Lzma2Dec.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-430)

Source: [Lzma2Dec.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_33284b84197f5bcf"></a>
## `Lzma2Dec_DecodeToDic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |
| `dicLimit` | `SizeT` | Exclusive output limit within the decoder dictionary buffer. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (*destLen or dicLimit). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding |
| `status` | `@ELzmaStatus` | LZMA_STATUS_FINISHED_WITH_MARK LZMA_STATUS_NOT_FINISHED LZMA_STATUS_NEEDS_MORE_INPUT |

**LMX result type:** `SRes`.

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

**Call shape [`Lzma2Dec_DecodeToDic`](../archive.lm2#L5399):**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Lzma2Dec.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-178)

Source: [Lzma2Dec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L34) · [Lzma2Dec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L49) · [Lzma2Dec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L35) · [Lzma2Dec.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L42)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4454b1bca4fa2361"></a>
## `Lzma2Dec_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |

```c
void Lzma2Dec_Init ( CLzma2Dec * p )
```

**Native result:** `void`.

**Call shape [`Lzma2Dec_Init`](../archive.lm2#L7020):**

```lm2
archive\lzma_sdk\Lzma2Dec_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Lzma2Dec.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-85)

Source: [Lzma2Dec.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L32)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_af80a79fc8a3bcc2"></a>
## `Lzma2Dec_Parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |
| `outSize` | `SizeT` | output size |
| `src` | `@const_Byte` | Input LZMA2 packet bytes inspected by the structural parser. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `checkFinishBlock` | `int` | set (checkFinishBlock = 1), if it must read full input data, if decoder.dicPos reaches blockMax position. |

**LMX result type:** `ELzma2ParseStatus`.

```c
ELzma2ParseStatus Lzma2Dec_Parse ( CLzma2Dec * p , SizeT outSize , const Byte * src , SizeT * srcLen , int checkFinishBlock )
```

**Native result:** `ELzma2ParseStatus`.

**Call shape [`Lzma2Dec_Parse`](../archive.lm2#L5418):**

```lm2
archive\lzma_sdk\Lzma2Dec_Parse(input_p input_outSize input_src input_srcLen input_checkFinishBlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Lzma2Dec.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-309)

Source: [Lzma2Dec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L79) · [Lzma2Dec.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L82) · [Lzma2Dec.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L80)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b8abfc8ac2ef4898"></a>
## `Lzma2Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `prop` | `Byte` | Encoded LZMA2 dictionary-size property byte. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding |
| `status` | `@ELzmaStatus` | LZMA_STATUS_FINISHED_WITH_MARK LZMA_STATUS_NOT_FINISHED |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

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

**Call shape [`Lzma2Decode`](../archive.lm2#L5200):**

```lm2
archive\lzma_sdk\Lzma2Decode(input_dest input_destLen input_src input_srcLen input_prop input_finishMode input_status input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Lzma2Dec.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-471)

Source: [Lzma2Dec.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L99) · [Lzma2Dec.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L116) · [Lzma2Dec.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L100) · [Lzma2Dec.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e2b0589698563d9d"></a>
## `Lzma2EncProps_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2EncProps` | LZMA2 settings combining the LZMA model properties, block size and block/total thread counts. † |

```c
void Lzma2EncProps_Init ( CLzma2EncProps * p )
```

**Native result:** `void`.

**Call shape [`Lzma2EncProps_Init`](../archive.lm2#L7039):**

```lm2
archive\lzma_sdk\Lzma2EncProps_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L24) · [Lzma2Enc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L22)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_51f8e6813c822bd5"></a>
## `Lzma2EncProps_Normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2EncProps` | LZMA2 settings combining the LZMA model properties, block size and block/total thread counts. † |

```c
void Lzma2EncProps_Normalize ( CLzma2EncProps * p )
```

**Native result:** `void`.

**Call shape [`Lzma2EncProps_Normalize`](../archive.lm2#L7044):**

```lm2
archive\lzma_sdk\Lzma2EncProps_Normalize(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L25) · [Lzma2Enc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L22)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_756b24afadc650b9"></a>
## `Lzma2Enc_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocBig` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `CLzma2EncHandle`.

```c
CLzma2EncHandle Lzma2Enc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

Z7_DECLARE_HANDLE(CLzma2EncHandle)

**Native result:** `CLzma2EncHandle`.

**Call shape [`Lzma2Enc_Create`](../archive.lm2#L4064):**

```lm2
archive\lzma_sdk\Lzma2Enc_Create(input_alloc input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L42) · [Lzma2Enc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L44)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c0d11dec3f9aa958"></a>
## `Lzma2Enc_Destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | LZMA compression encoder state. † |

```c
void Lzma2Enc_Destroy ( CLzma2EncHandle p )
```

**Native result:** `void`.

**Call shape [`Lzma2Enc_Destroy`](../archive.lm2#L3433):**

```lm2
archive\lzma_sdk\Lzma2Enc_Destroy(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L45)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bbff482c048867b0"></a>
## `Lzma2Enc_Encode2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | LZMA compression encoder state. † |
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |
| `outBuf` | `@Byte` | Destination memory for encoded LZMA2 bytes in the memory-output interface. † |
| `outBufSize` | `@size_t` | Length or extent of the data referenced by `outBuf`. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `inData` | `@const_Byte` | Uncompressed source memory used by the memory-input interface. † |
| `inDataSize` | `size_t` | Length or extent of the data referenced by `inData`. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Enc_Encode2 ( CLzma2EncHandle p , ISeqOutStreamPtr outStream , Byte * outBuf , size_t * outBufSize , ISeqInStreamPtr inStream , const Byte * inData , size_t inDataSize , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape [`Lzma2Enc_Encode2`](../archive.lm2#L4517):**

```lm2
archive\lzma_sdk\Lzma2Enc_Encode2(input_p input_outStream input_outBuf input_outBufSize input_inStream input_inData input_inDataSize input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L49)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_151d319bdff3ecf1"></a>
## `Lzma2Enc_SetDataSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | LZMA compression encoder state. † |
| `expectedDataSiize` | `UInt64` | Expected uncompressed input size in bytes supplied as an encoder sizing hint. † |

```c
void Lzma2Enc_SetDataSize ( CLzma2EncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Call shape [`Lzma2Enc_SetDataSize`](../archive.lm2#L4528):**

```lm2
archive\lzma_sdk\Lzma2Enc_SetDataSize(input_p input_expectedDataSiize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L47)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ca29934f029a232d"></a>
## `Lzma2Enc_SetProps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | LZMA compression encoder state. † |
| `props` | `@const_CLzma2EncProps` | LZMA2 settings combining the LZMA model properties, block size and block/total thread counts. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Enc_SetProps ( CLzma2EncHandle p , const CLzma2EncProps * props )
```

**Native result:** `SRes`.

**Call shape [`Lzma2Enc_SetProps`](../archive.lm2#L4540):**

```lm2
archive\lzma_sdk\Lzma2Enc_SetProps(input_p input_props)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L46) · [Lzma2Enc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L22)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ebd4f68894271d78"></a>
## `Lzma2Enc_WriteProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | LZMA compression encoder state. † |

**LMX result type:** `Byte`.

```c
Byte Lzma2Enc_WriteProperties ( CLzma2EncHandle p )
```

**Native result:** `Byte`.

**Call shape [`Lzma2Enc_WriteProperties`](../archive.lm2#L3425):**

```lm2
archive\lzma_sdk\Lzma2Enc_WriteProperties(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma2Enc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L48)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b1342c6a681d7eaa"></a>
## `Lzma86_Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | output data |
| `destLen` | `@SizeT` | output data size |
| `src` | `@const_Byte` | input data |
| `srcLen` | `@SizeT` | input data size |

**LMX result type:** `SRes`.

```c
SRes Lzma86_Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen )
```

Lzma86_Decode: In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer

**Native result:** `SRes`.

**Call shape [`Lzma86_Decode`](../archive.lm2#L5170):**

```lm2
archive\lzma_sdk\Lzma86_Decode(input_dest input_destLen input_src input_srcLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma86.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L89) · [Lzma86.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L107) · [Lzma86.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L92) · [Lzma86.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L93) · [Lzma86.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L94) · [Lzma86.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L95)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_85de16af4b40dca2"></a>
## `Lzma86_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@size_t` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `size_t` | Length or extent of the data referenced by `src`. † |
| `level` | `int` | LZMA compression level from 0 through 9. † |
| `dictSize` | `UInt32` | LZMA history dictionary size in bytes. † |
| `filterMode` | `int` | Selects no x86 branch filter, forced filtering or automatic comparison of both alternatives. † |

**LMX result type:** `SRes`.

```c
SRes Lzma86_Encode ( Byte * dest , size_t * destLen , const Byte * src , size_t srcLen , int level , UInt32 dictSize , int filterMode )
```

**Native result:** `SRes`.

**Call shape [`Lzma86_Encode`](../archive.lm2#L5255):**

```lm2
archive\lzma_sdk\Lzma86_Encode(input_dest input_destLen input_src input_srcLen input_level input_dictSize input_filterMode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma86.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L71)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_41feba63899392cc"></a>
## `Lzma86_GetUnpackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_Byte` | input data |
| `srcLen` | `SizeT` | input data size |
| `unpackSize` | `@UInt64` | size of uncompressed stream |

**LMX result type:** `SRes`.

```c
SRes Lzma86_GetUnpackSize ( const Byte * src , SizeT srcLen , UInt64 * unpackSize )
```

Lzma86_GetUnpackSize: In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers

**Native result:** `SRes`.

**Call shape [`Lzma86_GetUnpackSize`](../archive.lm2#L6470):**

```lm2
archive\lzma_sdk\Lzma86_GetUnpackSize(input_src input_srcLen input_unpackSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Lzma86.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L75) · [Lzma86.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L87) · [Lzma86.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L78) · [Lzma86.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L79) · [Lzma86.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L81)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_dbb5fe3d0f1a2708"></a>
## `LzmaCompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | output data buffer |
| `destLen` | `@size_t` | output data buffer size |
| `src` | `const_uchar_ptr` | input data |
| `srcLen` | `size_t` | input data size |
| `outProps` | `@uchar` | Output buffer receiving the five-byte LZMA property representation. † |
| `outPropsSize` | `@size_t` | outPropsSize must be = 5 |
| `level` | `int` | compression level: 0 <= level <= 9; |
| `dictSize` | `uint` | The dictionary size in bytes. The maximum value is 128 MB = (1 << 27) bytes for 32-bit version 1 GB = (1 << 30) bytes for 64-bit version The default value is 16 MB = (1 << 24) bytes. It's recommended to use the dictionary that is larger than 4 KB and that can be calculated as (1 << N) or (3 << N) sizes. |
| `lc` | `int` | The number of literal context bits (high bits of previous literal). It can be in the range from 0 to 8. The default value is 3. Sometimes lc=4 gives the gain for big files. |
| `lp` | `int` | The number of literal pos bits (low bits of current position for literals). It can be in the range from 0 to 4. The default value is 0. The lp switch is intended for periodical data when the period is equal to 2^lp. For example, for 32-bit (4 bytes) periodical data you can use lp=2. Often it's better to set lc=0, if you change lp switch. |
| `pb` | `int` | The number of pos bits (low bits of current position). It can be in the range from 0 to 4. The default value is 2. The pb switch is intended for periodical data when the period is equal 2^pb. |
| `fb` | `int` | Word size (the number of fast bytes). It can be in the range from 5 to 273. The default value is 32. Usually, a big number gives a little bit better compression ratio and slower compression process. |
| `numThreads` | `int` | The number of thereads. 1 or 2. The default value is 2. Fast mode (algo = 0) can use only 1 thread. |

**LMX result type:** `EXTERN_C_BEGIN_Z7_STDAPI`.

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

**Call shape [`LzmaCompress`](../archive.lm2#L6637):**

```lm2
archive\lzma_sdk\LzmaCompress(input_dest input_destLen input_src input_srcLen input_outProps input_outPropsSize input_level input_dictSize input_lc input_lp input_pb input_fb input_numThreads)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaLib.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L28) · [LzmaLib.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L103) · [LzmaLib.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L89) · [LzmaLib.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L90) · [LzmaLib.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L59) · [LzmaLib.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L80) · [LzmaLib.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L66) · [LzmaLib.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L40) · [LzmaLib.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L70) · [LzmaLib.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L85) · [LzmaLib.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L104) · [LzmaLib.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L76) · [LzmaLib.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L91) · [LzmaLib.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L92)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_38050a1c80788e0f"></a>
## `LzmaDec_Allocate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `props` | `@const_Byte` | Five encoded LZMA property bytes specifying lc/lp/pb and dictionary size. † |
| `propsSize` | `uint` | Length or extent of the data referenced by `props`. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes LzmaDec_Allocate ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape [`LzmaDec_Allocate`](../archive.lm2#L5525):**

```lm2
archive\lzma_sdk\LzmaDec_Allocate(input_p input_props input_propsSize input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1312)

Source: [LzmaDec.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L143)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bfa5133ef6dbb568"></a>
## `LzmaDec_AllocateProbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `props` | `@const_Byte` | Five encoded LZMA property bytes specifying lc/lp/pb and dictionary size. † |
| `propsSize` | `uint` | Length or extent of the data referenced by `props`. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes LzmaDec_AllocateProbs ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

There are two variants to allocate state for Dictionary Interface: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs You can use variant 2, if you set dictionary buffer manually. For Buffer Interface you must always use variant 1.

LzmaDec_Allocate* can return:
SZ_OK
SZ_ERROR_MEM         - Memory allocation error
SZ_ERROR_UNSUPPORTED - Unsupported properties

**Native result:** `SRes`.

**Call shape [`LzmaDec_AllocateProbs`](../archive.lm2#L5536):**

```lm2
archive\lzma_sdk\LzmaDec_AllocateProbs(input_p input_props input_propsSize input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1303)

Source: [LzmaDec.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L128) · [LzmaDec.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L140)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ee6c3eba5faf4fa7"></a>
## `LzmaDec_DecodeToBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - Decode just destLen bytes. LZMA_FINISH_END - Stream must be finished after (*destLen). |
| `status` | `@ELzmaStatus` | Output decoding status distinguishing end-marker completion, incomplete stream and need for more input. † |

**LMX result type:** `SRes`.

```c
SRes LzmaDec_DecodeToBuf ( CLzmaDec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

It's zlib-like interface. See LzmaDec_DecodeToDic description for information about STEPS and return results, but you must use LzmaDec_DecodeToBuf instead of LzmaDec_DecodeToDic and you don't need to work with CLzmaDec variables manually.

finishMode:
It has meaning only if the decoding reaches output limit (*destLen).
LZMA_FINISH_ANY - Decode just destLen bytes.
LZMA_FINISH_END - Stream must be finished after (*destLen).

**Native result:** `SRes`.

**Call shape [`LzmaDec_DecodeToBuf`](../archive.lm2#L5509):**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1204)

Source: [LzmaDec.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L194) · [LzmaDec.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L205) · [LzmaDec.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L199)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ab84a067825a1aa5"></a>
## `LzmaDec_DecodeToDic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `dicLimit` | `SizeT` | Exclusive output limit within the decoder dictionary buffer. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (dicLimit). LZMA_FINISH_ANY - Decode just dicLimit bytes. LZMA_FINISH_END - Stream must be finished after dicLimit. |
| `status` | `@ELzmaStatus` | LZMA_STATUS_FINISHED_WITH_MARK LZMA_STATUS_NOT_FINISHED LZMA_STATUS_NEEDS_MORE_INPUT LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK |

**LMX result type:** `SRes`.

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

**Call shape [`LzmaDec_DecodeToDic`](../archive.lm2#L5483):**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-956)

Source: [LzmaDec.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L167) · [LzmaDec.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L188) · [LzmaDec.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L172) · [LzmaDec.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L179)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5a1efea6cb596ca7"></a>
## `LzmaDec_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void LzmaDec_Free ( CLzmaDec * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`LzmaDec_Free`](../archive.lm2#L5451):**

```lm2
archive\lzma_sdk\LzmaDec_Free(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1256)

Source: [LzmaDec.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L144)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0d7cab883232dacf"></a>
## `LzmaDec_FreeProbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void LzmaDec_FreeProbs ( CLzmaDec * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`LzmaDec_FreeProbs`](../archive.lm2#L5457):**

```lm2
archive\lzma_sdk\LzmaDec_FreeProbs(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1244)

Source: [LzmaDec.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L141)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f0a58eb6bf2125ca"></a>
## `LzmaDec_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |

```c
void LzmaDec_Init ( CLzmaDec * p )
```

**Native result:** `void`.

**Call shape [`LzmaDec_Init`](../archive.lm2#L7053):**

```lm2
archive\lzma_sdk\LzmaDec_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-926)

Source: [LzmaDec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L79)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_10053ab7084b6456"></a>
## `LzmaDecode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `propData` | `@const_Byte` | Encoded LZMA properties required to decode the source stream. † |
| `propSize` | `uint` | Byte length of the encoded LZMA properties, normally five. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - Decode just destLen bytes. LZMA_FINISH_END - Stream must be finished after (*destLen). |
| `status` | `@ELzmaStatus` | LZMA_STATUS_FINISHED_WITH_MARK LZMA_STATUS_NOT_FINISHED LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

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

**Call shape [`LzmaDecode`](../archive.lm2#L5233):**

```lm2
archive\lzma_sdk\LzmaDecode(input_dest input_destLen input_src input_srcLen input_propData input_propSize input_finishMode input_status input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1344)

Source: [LzmaDec.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L211) · [LzmaDec.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L231) · [LzmaDec.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L213) · [LzmaDec.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L220)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_aa6ea01878db3f15"></a>
## `LzmaEncProps_GetDictSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `props2` | `@const_CLzmaEncProps` | LZMA encoder settings including dictionary size, literal/position context bits, match-finder effort, compression level and threading. † |

**LMX result type:** `UInt32`.

```c
UInt32 LzmaEncProps_GetDictSize ( const CLzmaEncProps * props2 )
```

**Native result:** `UInt32`.

**Call shape [`LzmaEncProps_GetDictSize`](../archive.lm2#L7534):**

```lm2
archive\lzma_sdk\LzmaEncProps_GetDictSize(input_props2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L43) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_34172ad2da898484"></a>
## `LzmaEncProps_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaEncProps` | LZMA encoder settings including dictionary size, literal/position context bits, match-finder effort, compression level and threading. † |

```c
void LzmaEncProps_Init ( CLzmaEncProps * p )
```

**Native result:** `void`.

**Call shape [`LzmaEncProps_Init`](../archive.lm2#L7062):**

```lm2
archive\lzma_sdk\LzmaEncProps_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L41) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d33cd1e66e3ff8dd"></a>
## `LzmaEncProps_Normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaEncProps` | LZMA encoder settings including dictionary size, literal/position context bits, match-finder effort, compression level and threading. † |

```c
void LzmaEncProps_Normalize ( CLzmaEncProps * p )
```

**Native result:** `void`.

**Call shape [`LzmaEncProps_Normalize`](../archive.lm2#L7067):**

```lm2
archive\lzma_sdk\LzmaEncProps_Normalize(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L42) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_94339ddec32d49c6"></a>
## `LzmaEnc_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `CLzmaEncHandle`.

```c
CLzmaEncHandle LzmaEnc_Create ( ISzAllocPtr alloc )
```

Z7_DECLARE_HANDLE(CLzmaEncHandle)

**Native result:** `CLzmaEncHandle`.

**Call shape [`LzmaEnc_Create`](../archive.lm2#L4109):**

```lm2
archive\lzma_sdk\LzmaEnc_Create(input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L61) · [LzmaEnc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L63)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_932e9d642a4e8b86"></a>
## `LzmaEnc_Destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocBig` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void LzmaEnc_Destroy ( CLzmaEncHandle p , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `void`.

**Call shape [`LzmaEnc_Destroy`](../archive.lm2#L4573):**

```lm2
archive\lzma_sdk\LzmaEnc_Destroy(input_p input_alloc input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L64)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3c868520d8d317e5"></a>
## `LzmaEnc_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocBig` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes LzmaEnc_Encode ( CLzmaEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Call shape [`LzmaEnc_Encode`](../archive.lm2#L4560):**

```lm2
archive\lzma_sdk\LzmaEnc_Encode(input_p input_outStream input_inStream input_progress input_alloc input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L71)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b51c9756c01df2e8"></a>
## `LzmaEnc_IsWriteEndMark`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |

**LMX result type:** `uint`.

```c
unsigned LzmaEnc_IsWriteEndMark ( CLzmaEncHandle p )
```

**Native result:** `unsigned`.

**Call shape [`LzmaEnc_IsWriteEndMark`](../archive.lm2#L3473):**

```lm2
archive\lzma_sdk\LzmaEnc_IsWriteEndMark(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L69)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_20ac83f2ab6dd867"></a>
## `LzmaEnc_MemEncode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `SizeT` | Length or extent of the data referenced by `src`. † |
| `writeEndMark` | `int` | Requests an LZMA end-of-payload marker in the encoded stream. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocBig` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes LzmaEnc_MemEncode ( CLzmaEncHandle p , Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Call shape [`LzmaEnc_MemEncode`](../archive.lm2#L4624):**

```lm2
archive\lzma_sdk\LzmaEnc_MemEncode(input_p input_dest input_destLen input_src input_srcLen input_writeEndMark input_progress input_alloc input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L73)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_00806b834bf773df"></a>
## `LzmaEnc_SetDataSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |
| `expectedDataSiize` | `UInt64` | Expected uncompressed input size in bytes supplied as an encoder sizing hint. † |

```c
void LzmaEnc_SetDataSize ( CLzmaEncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Call shape [`LzmaEnc_SetDataSize`](../archive.lm2#L4584):**

```lm2
archive\lzma_sdk\LzmaEnc_SetDataSize(input_p input_expectedDataSiize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L67)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_edbef6ce52337374"></a>
## `LzmaEnc_SetProps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |
| `props` | `@const_CLzmaEncProps` | LZMA encoder settings including dictionary size, literal/position context bits, match-finder effort, compression level and threading. † |

**LMX result type:** `SRes`.

```c
SRes LzmaEnc_SetProps ( CLzmaEncHandle p , const CLzmaEncProps * props )
```

**Native result:** `SRes`.

**Call shape [`LzmaEnc_SetProps`](../archive.lm2#L4636):**

```lm2
archive\lzma_sdk\LzmaEnc_SetProps(input_p input_props)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L66) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e44bc8909a8ba438"></a>
## `LzmaEnc_WriteProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |
| `properties` | `@Byte` | Output buffer receiving the five-byte LZMA property representation. † |
| `size` | `@SizeT` | Property-buffer capacity on entry; receives the number of property bytes written. † |

**LMX result type:** `SRes`.

```c
SRes LzmaEnc_WriteProperties ( CLzmaEncHandle p , Byte * properties , SizeT * size )
```

**Native result:** `SRes`.

**Call shape [`LzmaEnc_WriteProperties`](../archive.lm2#L4598):**

```lm2
archive\lzma_sdk\LzmaEnc_WriteProperties(input_p input_properties input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L68)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_93b2bea978caf310"></a>
## `LzmaEncode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `SizeT` | Length or extent of the data referenced by `src`. † |
| `props` | `@const_CLzmaEncProps` | LZMA encoder settings including dictionary size, literal/position context bits, match-finder effort, compression level and threading. † |
| `propsEncoded` | `@Byte` | Output buffer receiving the five-byte LZMA property representation. † |
| `propsSize` | `@SizeT` | Length or extent of the data referenced by `props`. † |
| `writeEndMark` | `int` | Requests an LZMA end-of-payload marker in the encoded stream. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocBig` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes LzmaEncode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , const CLzmaEncProps * props , Byte * propsEncoded , SizeT * propsSize , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Call shape [`LzmaEncode`](../archive.lm2#L5151):**

```lm2
archive\lzma_sdk\LzmaEncode(input_dest input_destLen input_src input_srcLen input_props input_propsEncoded input_propsSize input_writeEndMark input_progress input_alloc input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaEnc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L79) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cba760168e78c782"></a>
## `LzmaProps_Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaProps` | Output LZMA properties record receiving lc/lp/pb context settings and dictionary size. † |
| `data` | `@const_Byte` | Input encoded LZMA property bytes to parse. † |
| `size` | `uint` | Number of input bytes available for the five-byte LZMA properties. † |

**LMX result type:** `SRes`.

```c
SRes LzmaProps_Decode ( CLzmaProps * p , const Byte * data , unsigned size )
```

LzmaProps_Decode - decodes properties

**Result:** SZ_OK
SZ_ERROR_UNSUPPORTED - Unsupported properties

**Call shape [`LzmaProps_Decode`](../archive.lm2#L5552):**

```lm2
archive\lzma_sdk\LzmaProps_Decode(input_p input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [LzmaDec.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1262)

Source: [LzmaDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L37) · [LzmaDec.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L43) · [LzmaDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L35)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2c17b07ecf284df4"></a>
## `LzmaUncompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | output data buffer |
| `destLen` | `@size_t` | output data buffer size |
| `src` | `const_uchar_ptr` | input data |
| `srcLen` | `@SizeT` | input data size |
| `props` | `const_uchar_ptr` | Five encoded LZMA property bytes specifying lc/lp/pb and dictionary size. † |
| `propsSize` | `size_t` | Length or extent of the data referenced by `props`. † |

**LMX result type:** `Z7_STDAPI`.

```c
Z7_STDAPI LzmaUncompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , SizeT * srcLen , const unsigned char * props , size_t propsSize )
```

LzmaUncompress -------------- In: dest - output data buffer destLen - output data buffer size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size

**Result:** SZ_OK                - OK
SZ_ERROR_DATA        - Data error
SZ_ERROR_MEM         - Memory allocation arror
SZ_ERROR_UNSUPPORTED - Unsupported properties
SZ_ERROR_INPUT_EOF   - it needs more bytes in input buffer (src)

**Call shape [`LzmaUncompress`](../archive.lm2#L6589):**

```lm2
archive\lzma_sdk\LzmaUncompress(input_dest input_destLen input_src input_srcLen input_props input_propsSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzmaLib.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L114) · [LzmaLib.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L133) · [LzmaLib.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L118) · [LzmaLib.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L119) · [LzmaLib.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L120) · [LzmaLib.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fc64aeac41e0f916"></a>
## `ManualResetEvent_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CManualResetEvent` | Thread-synchronization event object. † |
| `signaled` | `int` | Whether the event is initially in the signaled state. † |

**LMX result type:** `WRes`.

```c
WRes ManualResetEvent_Create ( CManualResetEvent * p , int signaled )
```

**Native result:** `WRes`.

**Call shape [`ManualResetEvent_Create`](../archive.lm2#L5564):**

```lm2
archive\lzma_sdk\ManualResetEvent_Create(input_p input_signaled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L171)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4d3679c85b996b1f"></a>
## `ManualResetEvent_CreateNotSignaled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CManualResetEvent` | Thread-synchronization event object. † |

**LMX result type:** `WRes`.

```c
WRes ManualResetEvent_CreateNotSignaled ( CManualResetEvent * p )
```

**Native result:** `WRes`.

**Call shape [`ManualResetEvent_CreateNotSignaled`](../archive.lm2#L7077):**

```lm2
archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L172)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2decd468b05e047f"></a>
## `MatchFinderMt_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinderMt` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinderMt_Construct ( CMatchFinderMt * p )
```

only for Mt part

**Native result:** `void`.

**Call shape [`MatchFinderMt_Construct`](../archive.lm2#L7143):**

```lm2
archive\lzma_sdk\MatchFinderMt_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L100) · [LzFindMt.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L101)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_15551a859b7b8309"></a>
## `MatchFinderMt_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinderMt` | Match-finder state used to locate repeated input sequences. † |
| `historySize` | `UInt32` | History-window size in bytes used for searching backward matches. † |
| `keepAddBufferBefore` | `UInt32` | Additional input bytes retained before the current position beyond the match history. † |
| `matchMaxLen` | `UInt32` | Maximum match length in bytes that the finder must support. † |
| `keepAddBufferAfter` | `UInt32` | Additional bytes kept after the current position beyond the maximum match length. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes MatchFinderMt_Create ( CMatchFinderMt * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape [`MatchFinderMt_Create`](../archive.lm2#L5595):**

```lm2
archive\lzma_sdk\MatchFinderMt_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L104)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_02ae59eb95277dff"></a>
## `MatchFinderMt_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinderMt` | Match-finder state used to locate repeated input sequences. † |
| `vTable` | `@IMatchFinder2` | Output match-finder interface containing initialization, available-byte, current-pointer, match and skip callbacks. † |

```c
void MatchFinderMt_CreateVTable ( CMatchFinderMt * p , IMatchFinder2 * vTable )
```

**Native result:** `void`.

**Call shape [`MatchFinderMt_CreateVTable`](../archive.lm2#L5606):**

```lm2
archive\lzma_sdk\MatchFinderMt_CreateVTable(input_p input_vTable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f85d5c0243dc442b"></a>
## `MatchFinderMt_Destruct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinderMt` | Match-finder state used to locate repeated input sequences. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void MatchFinderMt_Destruct ( CMatchFinderMt * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`MatchFinderMt_Destruct`](../archive.lm2#L5575):**

```lm2
archive\lzma_sdk\MatchFinderMt_Destruct(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L102)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_653465804516f13d"></a>
## `MatchFinderMt_InitMt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinderMt` | Match-finder state used to locate repeated input sequences. † |

**LMX result type:** `SRes`.

```c
SRes MatchFinderMt_InitMt ( CMatchFinderMt * p )
```

call MatchFinderMt_InitMt() before IMatchFinder::Init()

**Native result:** `SRes`.

**Call shape [`MatchFinderMt_InitMt`](../archive.lm2#L7134):**

```lm2
archive\lzma_sdk\MatchFinderMt_InitMt(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L108) · [LzFindMt.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3f477c10165e161d"></a>
## `MatchFinderMt_ReleaseStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinderMt` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinderMt_ReleaseStream ( CMatchFinderMt * p )
```

**Native result:** `void`.

**Call shape [`MatchFinderMt_ReleaseStream`](../archive.lm2#L7148):**

```lm2
archive\lzma_sdk\MatchFinderMt_ReleaseStream(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFindMt.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9386629ab08056eb"></a>
## `MatchFinder_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinder_Construct ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape [`MatchFinder_Construct`](../archive.lm2#L7097):**

```lm2
archive\lzma_sdk\MatchFinder_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L72)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ec1d568e1489a8eb"></a>
## `MatchFinder_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |
| `historySize` | `UInt32` | History-window size in bytes used for searching backward matches. † |
| `keepAddBufferBefore` | `UInt32` | Additional input bytes retained before the current position beyond the match history. † |
| `matchMaxLen` | `UInt32` | Maximum match length in bytes that the finder must support. † |
| `keepAddBufferAfter` | `UInt32` | Additional bytes kept after the current position beyond the maximum match length. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `int`.

```c
int MatchFinder_Create ( CMatchFinder * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Call shape [`MatchFinder_Create`](../archive.lm2#L5654):**

```lm2
archive\lzma_sdk\MatchFinder_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L99)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9aee373ca7867b61"></a>
## `MatchFinder_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |
| `vTable` | `@IMatchFinder2` | Output match-finder interface containing initialization, available-byte, current-pointer, match and skip callbacks. † |

```c
void MatchFinder_CreateVTable ( CMatchFinder * p , IMatchFinder2 * vTable )
```

**Native result:** `void`.

**Call shape [`MatchFinder_CreateVTable`](../archive.lm2#L5665):**

```lm2
archive\lzma_sdk\MatchFinder_CreateVTable(input_p input_vTable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c2cdd034a93dcdfa"></a>
## `MatchFinder_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void MatchFinder_Free ( CMatchFinder * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`MatchFinder_Free`](../archive.lm2#L5617):**

```lm2
archive\lzma_sdk\MatchFinder_Free(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L102)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c4a4fe4a12ab3a91"></a>
## `MatchFinder_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | CMatchFinder object whose history positions, hash links and input state are initialized. † |

```c
void MatchFinder_Init ( void * p )
```

void MatchFinder_Init(CMatchFinder *p);

**Native result:** `void`.

**Call shape [`MatchFinder_Init`](../archive.lm2#L6828):**

```lm2
archive\lzma_sdk\MatchFinder_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L147) · [LzFind.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7c5847136ffb4713"></a>
## `MatchFinder_Init_4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinder_Init_4 ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape [`MatchFinder_Init_4`](../archive.lm2#L7102):**

```lm2
archive\lzma_sdk\MatchFinder_Init_4(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a85fa87d89593bbb"></a>
## `MatchFinder_Init_HighHash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinder_Init_HighHash ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape [`MatchFinder_Init_HighHash`](../archive.lm2#L7107):**

```lm2
archive\lzma_sdk\MatchFinder_Init_HighHash(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c4d3981d8c654952"></a>
## `MatchFinder_Init_LowHash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinder_Init_LowHash ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape [`MatchFinder_Init_LowHash`](../archive.lm2#L7112):**

```lm2
archive\lzma_sdk\MatchFinder_Init_LowHash(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L144)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2f61eaf6328d196d"></a>
## `MatchFinder_MoveBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinder_MoveBlock ( CMatchFinder * p )
```

Byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

**Native result:** `void`.

**Call shape [`MatchFinder_MoveBlock`](../archive.lm2#L7118):**

```lm2
archive\lzma_sdk\MatchFinder_MoveBlock(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L68) · [LzFind.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L69)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5101770240f841b1"></a>
## `MatchFinder_NeedMove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

**LMX result type:** `int`.

```c
int MatchFinder_NeedMove ( CMatchFinder * p )
```

#define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

**Native result:** `int`.

**Call shape [`MatchFinder_NeedMove`](../archive.lm2#L7089):**

```lm2
archive\lzma_sdk\MatchFinder_NeedMove(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L60) · [LzFind.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L67)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_04364e121ba41e3d"></a>
## `MatchFinder_Normalize3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `subValue` | `UInt32` | Position offset subtracted from stored match references during normalization. † |
| `items` | `@CLzRef` | Mutable array of match-position references being renormalized. † |
| `numItems` | `size_t` | Number of entries in `items`. † |

```c
void MatchFinder_Normalize3 ( UInt32 subValue , CLzRef * items , size_t numItems )
```

**Native result:** `void`.

**Call shape [`MatchFinder_Normalize3`](../archive.lm2#L4913):**

```lm2
archive\lzma_sdk\MatchFinder_Normalize3(input_subValue input_items input_numItems)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L103)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_89f4e0a903af3406"></a>
## `MatchFinder_ReadIfRequired`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinder_ReadIfRequired ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape [`MatchFinder_ReadIfRequired`](../archive.lm2#L7123):**

```lm2
archive\lzma_sdk\MatchFinder_ReadIfRequired(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [LzFind.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L70)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_35ec9d373ef14646"></a>
## `MidAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
void * MidAlloc ( size_t size )
```

**Native result:** `void *`.

**Call shape [`MidAlloc`](../archive.lm2#L7608):**

```lm2
archive\lzma_sdk\MidAlloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L32)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6dca5f3800472f9b"></a>
## `MidFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@` | Memory block released through the matching SDK allocator. † |

```c
void MidFree ( void * address )
```

**Native result:** `void`.

**Call shape [`MidFree`](../archive.lm2#L6814):**

```lm2
archive\lzma_sdk\MidFree(input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L33)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c1e196b2e7279b82"></a>
## `MtCoder_Code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtCoder` | Multithreaded compression/decompression worker state. † |

**LMX result type:** `SRes`.

```c
SRes MtCoder_Code ( CMtCoder * p )
```

**Native result:** `SRes`.

**Call shape [`MtCoder_Code`](../archive.lm2#L7158):**

```lm2
archive\lzma_sdk\MtCoder_Code(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtCoder.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L136)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_996a3b21e3253d90"></a>
## `MtCoder_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtCoder` | Multithreaded compression/decompression worker state. † |

```c
void MtCoder_Construct ( CMtCoder * p )
```

**Native result:** `void`.

**Call shape [`MtCoder_Construct`](../archive.lm2#L7166):**

```lm2
archive\lzma_sdk\MtCoder_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtCoder.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L134)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_24b6c73f3d88ef09"></a>
## `MtCoder_Destruct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtCoder` | Multithreaded compression/decompression worker state. † |

```c
void MtCoder_Destruct ( CMtCoder * p )
```

**Native result:** `void`.

**Call shape [`MtCoder_Destruct`](../archive.lm2#L7171):**

```lm2
archive\lzma_sdk\MtCoder_Destruct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtCoder.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a1105c1c6b05ecb5"></a>
## `MtDecThread_FreeInBufs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@CMtDecThread` | Decoder worker record containing its input buffers, byte counts, thread handle and read/write events. † |

```c
void MtDecThread_FreeInBufs ( CMtDecThread * t )
```

**Native result:** `void`.

**Call shape [`MtDecThread_FreeInBufs`](../archive.lm2#L7223):**

```lm2
archive\lzma_sdk\MtDecThread_FreeInBufs(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L56) · [MtDec.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L54)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_53230e60128dc070"></a>
## `MtDec_Code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtDec` | Multithreaded compression/decompression worker state. † |

**LMX result type:** `SRes`.

```c
SRes MtDec_Code ( CMtDec * p )
```

MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function

**Native result:** `SRes`.

**Call shape [`MtDec_Code`](../archive.lm2#L7183):**

```lm2
archive\lzma_sdk\MtDec_Code(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L186) · [MtDec.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_721336b99185d769"></a>
## `MtDec_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtDec` | Multithreaded compression/decompression worker state. † |

```c
void MtDec_Construct ( CMtDec * p )
```

**Native result:** `void`.

**Call shape [`MtDec_Construct`](../archive.lm2#L7209):**

```lm2
archive\lzma_sdk\MtDec_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L183)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_75ecb90ac962c66b"></a>
## `MtDec_Destruct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtDec` | Multithreaded compression/decompression worker state. † |

```c
void MtDec_Destruct ( CMtDec * p )
```

**Native result:** `void`.

**Call shape [`MtDec_Destruct`](../archive.lm2#L7214):**

```lm2
archive\lzma_sdk\MtDec_Destruct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L184)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_756fca6f956a5b3c"></a>
## `MtDec_GetCrossBuff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtDec` | Multithreaded compression/decompression worker state. † |

**LMX result type:** `@Byte`.

```c
Byte * MtDec_GetCrossBuff ( CMtDec * p )
```

**Native result:** `Byte *`.

**Call shape [`MtDec_GetCrossBuff`](../archive.lm2#L7201):**

```lm2
archive\lzma_sdk\MtDec_GetCrossBuff(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L193)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bf4c6e3472bfa8b7"></a>
## `MtDec_PrepareRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtDec` | Multithreaded compression/decompression worker state. † |

**LMX result type:** `int`.

```c
int MtDec_PrepareRead ( CMtDec * p )
```

**Native result:** `int`.

**Call shape [`MtDec_PrepareRead`](../archive.lm2#L7192):**

```lm2
archive\lzma_sdk\MtDec_PrepareRead(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L195)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_288615ba6cf109fe"></a>
## `MtDec_Read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtDec` | Multithreaded compression/decompression worker state. † |
| `inLim` | `@size_t` | Byte length associated with the input span returned by the multithread decoder reader. † |

**LMX result type:** `@const_Byte`.

```c
const Byte * MtDec_Read ( CMtDec * p , size_t * inLim )
```

**Native result:** `const Byte *`.

**Call shape [`MtDec_Read`](../archive.lm2#L5695):**

```lm2
archive\lzma_sdk\MtDec_Read(input_p input_inLim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L196)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9f871b498a7b2046"></a>
## `MtProgressThunk_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtProgressThunk` | Progress callback adapter with shared CMtProgress and per-adapter input/output counters. † |

```c
void MtProgressThunk_CreateVTable ( CMtProgressThunk * p )
```

**Native result:** `void`.

**Call shape [`MtProgressThunk_CreateVTable`](../archive.lm2#L7247):**

```lm2
archive\lzma_sdk\MtProgressThunk_CreateVTable(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtCoder.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L38) · [MtCoder.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L36)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0572204ee180fa13"></a>
## `MtProgress_GetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtProgress` | Synchronized progress state containing the callback, cumulative input/output sizes, error result and critical section. † |

**LMX result type:** `SRes`.

```c
SRes MtProgress_GetError ( CMtProgress * p )
```

**Native result:** `SRes`.

**Call shape [`MtProgress_GetError`](../archive.lm2#L7233):**

```lm2
archive\lzma_sdk\MtProgress_GetError(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L36) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_378cd2be3c74be7f"></a>
## `MtProgress_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtProgress` | Synchronized progress state containing the callback, cumulative input/output sizes, error result and critical section. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |

```c
void MtProgress_Init ( CMtProgress * p , ICompressProgressPtr progress )
```

**Native result:** `void`.

**Call shape [`MtProgress_Init`](../archive.lm2#L5706):**

```lm2
archive\lzma_sdk\MtProgress_Init(input_p input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L33) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_700ad6e3c0bcadef"></a>
## `MtProgress_ProgressAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtProgress` | Synchronized progress state containing the callback, cumulative input/output sizes, error result and critical section. † |
| `inSize` | `UInt64` | Additional input byte count added to shared progress totals. † |
| `outSize` | `UInt64` | Additional output byte count added to shared progress totals. † |

**LMX result type:** `SRes`.

```c
SRes MtProgress_ProgressAdd ( CMtProgress * p , UInt64 inSize , UInt64 outSize )
```

**Native result:** `SRes`.

**Call shape [`MtProgress_ProgressAdd`](../archive.lm2#L5731):**

```lm2
archive\lzma_sdk\MtProgress_ProgressAdd(input_p input_inSize input_outSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L35) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d634784551208bb4"></a>
## `MtProgress_Progress_ST`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtProgress` | Synchronized progress state containing the callback, cumulative input/output sizes, error result and critical section. † |

**LMX result type:** `SRes`.

```c
SRes MtProgress_Progress_ST ( CMtProgress * p )
```

**Native result:** `SRes`.

**Call shape [`MtProgress_Progress_ST`](../archive.lm2#L7238):**

```lm2
archive\lzma_sdk\MtProgress_Progress_ST(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L34) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1c7a3683e020d9ab"></a>
## `MtProgress_SetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtProgress` | Synchronized progress state containing the callback, cumulative input/output sizes, error result and critical section. † |
| `res` | `SRes` | Status code stored as the shared progress/error result. † |

```c
void MtProgress_SetError ( CMtProgress * p , SRes res )
```

**Native result:** `void`.

**Call shape [`MtProgress_SetError`](../archive.lm2#L5717):**

```lm2
archive\lzma_sdk\MtProgress_SetError(input_p input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [MtDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L37) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fdaaec6546c064eb"></a>
## `MyAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void * MyAlloc ( size_t size )
```

is allowed, as free(NULL) MyAlloc(0) : returns NULL : but malloc(0) is allowed to return NULL or non_NULL MyRealloc(NULL, 0) : returns NULL : but realloc(NULL, 0) is allowed to return NULL or non_NULL MyRealloc() is similar to realloc() for the following cases: MyRealloc(non_NULL, 0) : returns NULL and always calls MyFree(ptr) MyRealloc(NULL, non_ZERO) : returns NULL, if allocation failed MyRealloc(non_NULL, non_ZERO) : returns NULL, if reallocation failed

**Native result:** `EXTERN_C_BEGIN void *`.

**Call shape [`MyAlloc`](../archive.lm2#L7626):**

```lm2
archive\lzma_sdk\MyAlloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L11) · [Alloc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L21)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_50edf92c04c9fa3d"></a>
## `MyFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@` | Memory block released through the matching SDK allocator. † |

```c
void MyFree ( void * address )
```

**Native result:** `void`.

**Call shape [`MyFree`](../archive.lm2#L6819):**

```lm2
archive\lzma_sdk\MyFree(input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L22)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_995b18af81b1d421"></a>
## `MyRealloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@` | Existing allocation to resize, or NULL for a new allocation. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
void * MyRealloc ( void * address , size_t size )
```

**Native result:** `void *`.

**Call shape [`MyRealloc`](../archive.lm2#L6454):**

```lm2
archive\lzma_sdk\MyRealloc(input_address input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L23)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e9065355e35f6e3e"></a>
## `My_SetDefaultDllDirectories`

### Arguments

No arguments.

**LMX result type:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void My_SetDefaultDllDirectories ( void )
```

DllSecur.h -- DLL loading for security 2023-03-03 : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape [`My_SetDefaultDllDirectories`](../archive.lm2#L6750):**

```lm2
archive\lzma_sdk\My_SetDefaultDllDirectories()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [DllSecur.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L1) · [DllSecur.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L13)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bb3fcdeabc8cc937"></a>
## `OutFile_Open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `name` | `const_char_ptr` | Filesystem path opened for input or output; the W variant takes a wide-character path. † |

**LMX result type:** `WRes`.

```c
WRes OutFile_Open ( CSzFile * p , const char * name )
```

**Native result:** `WRes`.

**Call shape [`OutFile_Open`](../archive.lm2#L5914):**

```lm2
archive\lzma_sdk\OutFile_Open(input_p input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-88)

Source: [7zFile.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L40)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_28118bd0c223b982"></a>
## `OutFile_OpenW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `name` | `@const_WCHAR` | Filesystem path opened for input or output; the W variant takes a wide-character path. † |

**LMX result type:** `WRes`.

```c
WRes OutFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Native result:** `WRes`.

**Call shape [`OutFile_OpenW`](../archive.lm2#L5988):**

```lm2
archive\lzma_sdk\OutFile_OpenW(input_p input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zFile.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-112)

Source: [7zFile.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L44)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a4393a2a7c06427f"></a>
## `Ppmd7_Alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |
| `size` | `UInt32` | Byte size of the PPMd model memory arena. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `BoolInt`.

```c
BoolInt Ppmd7_Alloc ( CPpmd7 * p , UInt32 size , ISzAllocPtr alloc )
```

**Native result:** `BoolInt`.

**Call shape [`Ppmd7_Alloc`](../archive.lm2#L5756):**

```lm2
archive\lzma_sdk\Ppmd7_Alloc(input_p input_size input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-92)

Source: [Ppmd7.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L107)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4ad7b33260f1f11d"></a>
## `Ppmd7_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

```c
void Ppmd7_Construct ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape [`Ppmd7_Construct`](../archive.lm2#L7271):**

```lm2
archive\lzma_sdk\Ppmd7_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-52)

Source: [Ppmd7.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_66ee8b34b2b5e9a7"></a>
## `Ppmd7_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void Ppmd7_Free ( CPpmd7 * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`Ppmd7_Free`](../archive.lm2#L5742):**

```lm2
archive\lzma_sdk\Ppmd7_Free(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-84)

Source: [Ppmd7.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L108)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_463e36d7276ad98c"></a>
## `Ppmd7_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |
| `maxOrder` | `uint` | Maximum context order of the PPMd prediction model. † |

```c
void Ppmd7_Init ( CPpmd7 * p , unsigned maxOrder )
```

**Native result:** `void`.

**Call shape [`Ppmd7_Init`](../archive.lm2#L5781):**

```lm2
archive\lzma_sdk\Ppmd7_Init(input_p input_maxOrder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-431)

Source: [Ppmd7.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_268116de36e5df14"></a>
## `Ppmd7_MakeEscFreq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |
| `numMasked` | `uint` | Number of symbols excluded by the masking state when estimating the context escape frequency. † |
| `scale` | `@UInt32` | Receives the estimated escape-symbol frequency for the current PPMd context. † |

**LMX result type:** `@CPpmd_See`.

```c
CPpmd_See * Ppmd7_MakeEscFreq ( CPpmd7 * p , unsigned numMasked , UInt32 * scale )
```

**Native result:** `CPpmd_See *`.

**Call shape [`Ppmd7_MakeEscFreq`](../archive.lm2#L5795):**

```lm2
archive\lzma_sdk\Ppmd7_MakeEscFreq(input_p input_numMasked input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-930)

Source: [Ppmd7.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9a420dc2b9529c3e"></a>
## `Ppmd7_Update1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

```c
void Ppmd7_Update1 ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape [`Ppmd7_Update1`](../archive.lm2#L7276):**

```lm2
archive\lzma_sdk\Ppmd7_Update1(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-970)

Source: [Ppmd7.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L119)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_67008ba256df9164"></a>
## `Ppmd7_Update1_0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

```c
void Ppmd7_Update1_0 ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape [`Ppmd7_Update1_0`](../archive.lm2#L7281):**

```lm2
archive\lzma_sdk\Ppmd7_Update1_0(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7.c:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-988)

Source: [Ppmd7.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L120)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f4cfc7d0816c0c7f"></a>
## `Ppmd7_Update2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

```c
void Ppmd7_Update2 ( CPpmd7 * p )
```

void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

**Native result:** `void`.

**Call shape [`Ppmd7_Update2`](../archive.lm2#L7288):**

```lm2
archive\lzma_sdk\Ppmd7_Update2(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-1016)

Source: [Ppmd7.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.c#L1005) · [Ppmd7.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_245f2256db21757c"></a>
## `Ppmd7a_DecodeSymbol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

**LMX result type:** `int`.

```c
int Ppmd7a_DecodeSymbol ( CPpmd7 * p )
```

**Native result:** `int`.

**Call shape [`Ppmd7a_DecodeSymbol`](../archive.lm2#L7257):**

```lm2
archive\lzma_sdk\Ppmd7a_DecodeSymbol(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L163)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8db2325d20765e99"></a>
## `Ppmd7a_RangeDec_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7_RangeDec` | PPMd range-decoder state containing the input byte stream and arithmetic range/code state. † |

**LMX result type:** `BoolInt`.

```c
BoolInt Ppmd7a_RangeDec_Init ( CPpmd7_RangeDec * p )
```

Ppmd7a_* : original PPMdH

**Native result:** `BoolInt`.

**Call shape [`Ppmd7a_RangeDec_Init`](../archive.lm2#L7309):**

```lm2
archive\lzma_sdk\Ppmd7a_RangeDec_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L160) · [Ppmd7.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L161) · [Ppmd7.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L59)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_85c270961063ece7"></a>
## `Ppmd7z_DecodeSymbol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

**LMX result type:** `int`.

```c
int Ppmd7z_DecodeSymbol ( CPpmd7 * p )
```

Z7_FORCE_INLINE static

**Native result:** `int`.

**Call shape [`Ppmd7z_DecodeSymbol`](../archive.lm2#L7263):**

```lm2
archive\lzma_sdk\Ppmd7z_DecodeSymbol(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7Dec.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-64)

Source: [Ppmd7Dec.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L62) · [Ppmd7.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cffad1c5bc3d1803"></a>
## `Ppmd7z_EncodeSymbols`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |
| `buf` | `@const_Byte` | First input byte in the sequence of symbols to encode. † |
| `lim` | `@const_Byte` | One-past-end pointer of the input symbol sequence. † |

```c
void Ppmd7z_EncodeSymbols ( CPpmd7 * p , const Byte * buf , const Byte * lim )
```

void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

**Native result:** `void`.

**Call shape [`Ppmd7z_EncodeSymbols`](../archive.lm2#L5770):**

```lm2
archive\lzma_sdk\Ppmd7z_EncodeSymbols(input_p input_buf input_lim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L176) · [Ppmd7.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L177)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7a7443e8c6e09c65"></a>
## `Ppmd7z_Flush_RangeEnc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

```c
void Ppmd7z_Flush_RangeEnc ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape [`Ppmd7z_Flush_RangeEnc`](../archive.lm2#L7293):**

```lm2
archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L175)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_dc4661165c5a4a2b"></a>
## `Ppmd7z_Init_RangeEnc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

```c
void Ppmd7z_Init_RangeEnc ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape [`Ppmd7z_Init_RangeEnc`](../archive.lm2#L7298):**

```lm2
archive\lzma_sdk\Ppmd7z_Init_RangeEnc(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Ppmd7.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L174)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_95482de3e29f1f83"></a>
## `Ppmd7z_RangeDec_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7_RangeDec` | PPMd range-decoder state containing the input byte stream and arithmetic range/code state. † |

**LMX result type:** `BoolInt`.

```c
BoolInt Ppmd7z_RangeDec_Init ( CPpmd7_RangeDec * p )
```

Ppmd7z_* : modified PPMdH with 7z Range Coder

Ppmd7Dec.c -- Ppmd7z (PPMdH with 7z Range Coder) Decoder
2023-09-07 : Igor Pavlov : Public domain
This code is based on:
PPMd var.H (2001): Dmitry Shkarin : Public domain

**Native result:** `BoolInt`.

**Call shape [`Ppmd7z_RangeDec_Init`](../archive.lm2#L7315):**

```lm2
archive\lzma_sdk\Ppmd7z_RangeDec_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [Ppmd7Dec.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-16)

Source: [Ppmd7Dec.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L1) · [Ppmd7.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L165) · [Ppmd7.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L166) · [Ppmd7.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L59)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c83bc8c5436dd03e"></a>
## `SecToLook_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSecToLook` | Sequential-input wrapper around an ILookInStream using its look-ahead interface. † |

```c
void SecToLook_CreateVTable ( CSecToLook * p )
```

**Native result:** `void`.

**Call shape [`SecToLook_CreateVTable`](../archive.lm2#L7324):**

```lm2
archive\lzma_sdk\SecToLook_CreateVTable(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-185)

Source: [7zTypes.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L434) · [7zTypes.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6c3761bb2a237aab"></a>
## `SecToRead_CreateVTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSecToRead` | Sequential-input wrapper around the Read operation of an ILookInStream. † |

```c
void SecToRead_CreateVTable ( CSecToRead * p )
```

**Native result:** `void`.

**Call shape [`SecToRead_CreateVTable`](../archive.lm2#L7333):**

```lm2
archive\lzma_sdk\SecToRead_CreateVTable(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-196)

Source: [7zTypes.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L444) · [7zTypes.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cbbac3ae80ea81f9"></a>
## `Semaphore_Close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSemaphore` | Thread-synchronization semaphore. † |

**LMX result type:** `WRes`.

```c
WRes Semaphore_Close ( CSemaphore * p )
```

**Native result:** `WRes`.

**Call shape [`Semaphore_Close`](../archive.lm2#L7343):**

```lm2
archive\lzma_sdk\Semaphore_Close(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L238)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_50f6fe8945c11884"></a>
## `Semaphore_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSemaphore` | Thread-synchronization semaphore. † |
| `initCount` | `UInt32` | Initial number of available semaphore permits. † |
| `maxCount` | `UInt32` | Maximum permitted semaphore count. † |

**LMX result type:** `WRes`.

```c
WRes Semaphore_Create ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )
```

**Native result:** `WRes`.

**Call shape [`Semaphore_Create`](../archive.lm2#L5821):**

```lm2
archive\lzma_sdk\Semaphore_Create(input_p input_initCount input_maxCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L181)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_643fd9fea1b0664d"></a>
## `Semaphore_OptCreateInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSemaphore` | Thread-synchronization semaphore. † |
| `initCount` | `UInt32` | Initial number of available semaphore permits. † |
| `maxCount` | `UInt32` | Maximum permitted semaphore count. † |

**LMX result type:** `WRes`.

```c
WRes Semaphore_OptCreateInit ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )
```

**Native result:** `WRes`.

**Call shape [`Semaphore_OptCreateInit`](../archive.lm2#L5828):**

```lm2
archive\lzma_sdk\Semaphore_OptCreateInit(input_p input_initCount input_maxCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L182)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5066e7d365b195a9"></a>
## `Semaphore_Release1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSemaphore` | Thread-synchronization semaphore. † |

**LMX result type:** `WRes`.

```c
WRes Semaphore_Release1 ( CSemaphore * p )
```

**Native result:** `WRes`.

**Call shape [`Semaphore_Release1`](../archive.lm2#L7348):**

```lm2
archive\lzma_sdk\Semaphore_Release1(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L184)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2db4164d6bc8d494"></a>
## `Semaphore_ReleaseN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSemaphore` | Thread-synchronization semaphore. † |
| `num` | `UInt32` | Number of permits added to the semaphore. † |

**LMX result type:** `WRes`.

```c
WRes Semaphore_ReleaseN ( CSemaphore * p , UInt32 num )
```

**Native result:** `WRes`.

**Call shape [`Semaphore_ReleaseN`](../archive.lm2#L5807):**

```lm2
archive\lzma_sdk\Semaphore_ReleaseN(input_p input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L183)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c2112f2f32071215"></a>
## `Semaphore_Wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSemaphore` | Thread-synchronization semaphore. † |

**LMX result type:** `WRes`.

```c
WRes Semaphore_Wait ( CSemaphore * p )
```

**Native result:** `WRes`.

**Call shape [`Semaphore_Wait`](../archive.lm2#L7353):**

```lm2
archive\lzma_sdk\Semaphore_Wait(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L237)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3af223889aafd1b0"></a>
## `SeqInStream_ReadByte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `buf` | `@Byte` | Output location receiving one input byte. † |

**LMX result type:** `SRes`.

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

**Call shape [`SeqInStream_ReadByte`](../archive.lm2#L4774):**

```lm2
archive\lzma_sdk\SeqInStream_ReadByte(input_stream input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-52)

Source: [7zStream.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L30) · [7zTypes.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L353) · [7zTypes.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L355)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e604efaf8baf89a2"></a>
## `SeqInStream_ReadMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `buf` | `@` | Output buffer receiving bytes until the requested count or end of stream. † |
| `processedSize` | `@size_t` | Maximum requested byte count on entry; receives the actual count, including a short read at end of stream. † |

**LMX result type:** `SRes`.

```c
SRes SeqInStream_ReadMax ( ISeqInStreamPtr stream , void * buf , size_t * processedSize )
```

try to read as much as avail in stream and limited by (*processedSize)

7zStream.c -- 7z Stream functions
2023-04-02 : Igor Pavlov : Public domain

**Native result:** `SRes`.

**Call shape [`SeqInStream_ReadMax`](../archive.lm2#L4789):**

```lm2
archive\lzma_sdk\SeqInStream_ReadMax(input_stream input_buf input_processedSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zStream.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-11)

Source: [7zStream.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L1) · [7zTypes.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L350) · [7zTypes.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L351)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6058ff26ea4d79ba"></a>
## `Sha256Prepare`

### Arguments

No arguments.

```c
void Sha256Prepare ( void )
```

call Sha256Prepare() once at program start. It prepares all supported implementations, and detects the fastest implementation.

**Native result:** `void`.

**Call shape [`Sha256Prepare`](../archive.lm2#L6786):**

```lm2
archive\lzma_sdk\Sha256Prepare()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1bf0462f6e2bb8cd"></a>
## `Sha256_Final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSha256` | Incremental SHA-256 hashing state. † |
| `digest` | `@Byte` | Output storage for the 32-byte SHA-256 digest. † |

```c
void Sha256_Final ( CSha256 * p , Byte * digest )
```

**Native result:** `void`.

**Call shape [`Sha256_Final`](../archive.lm2#L5839):**

```lm2
archive\lzma_sdk\Sha256_Final(input_p input_digest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cac6b8088009928a"></a>
## `Sha256_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSha256` | Incremental SHA-256 hashing state. † |

```c
void Sha256_Init ( CSha256 * p )
```

**Native result:** `void`.

**Call shape [`Sha256_Init`](../archive.lm2#L7362):**

```lm2
archive\lzma_sdk\Sha256_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_417b3d3b006effd9"></a>
## `Sha256_InitState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSha256` | Incremental SHA-256 hashing state. † |

```c
void Sha256_InitState ( CSha256 * p )
```

**Native result:** `void`.

**Call shape [`Sha256_InitState`](../archive.lm2#L7367):**

```lm2
archive\lzma_sdk\Sha256_InitState(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ff5051eb8ecbf20d"></a>
## `Sha256_SetFunction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSha256` | Incremental SHA-256 hashing state. † |
| `algo` | `uint` | Implementation selector: default/fastest, software or hardware SHA-256. † |

**LMX result type:** `BoolInt`.

```c
BoolInt Sha256_SetFunction ( CSha256 * p , unsigned algo )
```

Sha256_SetFunction()

**Result:** 0 - (algo) value is not supported, and func_UpdateBlocks was not changed
1 - func_UpdateBlocks was set according (algo) value.

**Call shape [`Sha256_SetFunction`](../archive.lm2#L5867):**

```lm2
archive\lzma_sdk\Sha256_SetFunction(input_p input_algo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1847108accd55c54"></a>
## `Sha256_Update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSha256` | Incremental SHA-256 hashing state. † |
| `data` | `@const_Byte` | Input bytes added to the SHA-256 message digest. † |
| `size` | `size_t` | Number of message bytes supplied in this update. † |

```c
void Sha256_Update ( CSha256 * p , const Byte * data , size_t size )
```

**Native result:** `void`.

**Call shape [`Sha256_Update`](../archive.lm2#L5852):**

```lm2
archive\lzma_sdk\Sha256_Update(input_p input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_46dd6a691edb7b39"></a>
## `SzAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void * SzAlloc ( ISzAllocPtr p , size_t size )
```

7zAlloc.h -- Allocation functions 2023-03-04 : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void *`.

**Call shape [`SzAlloc`](../archive.lm2#L4846):**

```lm2
archive\lzma_sdk\SzAlloc(input_p input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zAlloc.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-38)

Source: [7zAlloc.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L1) · [7zAlloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L11)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a8513a999a59f4c9"></a>
## `SzAllocTemp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
void * SzAllocTemp ( ISzAllocPtr p , size_t size )
```

**Native result:** `void *`.

**Call shape [`SzAllocTemp`](../archive.lm2#L4834):**

```lm2
archive\lzma_sdk\SzAllocTemp(input_p input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zAlloc.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-59)

Source: [7zAlloc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L14)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_129fb708ed963e15"></a>
## `SzArEx_Extract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@const_CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `inStream` | `ILookInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `fileIndex` | `UInt32` | index of file |
| `blockIndex` | `@UInt32` | index of solid block |
| `outBuffer` | `@@Byte` | pointer to pointer to output buffer (allocated with allocMain) |
| `outBufferSize` | `@size_t` | buffer size for output buffer |
| `offset` | `@size_t` | offset of stream for required file in *outBuffer |
| `outSizeProcessed` | `@size_t` | size of file in *outBuffer |
| `allocMain` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocTemp` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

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

**Call shape [`SzArEx_Extract`](../archive.lm2#L6514):**

```lm2
archive\lzma_sdk\SzArEx_Extract(input_db input_inStream input_fileIndex input_blockIndex input_outBuffer input_outBufferSize input_offset input_outSizeProcessed input_allocMain input_allocTemp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zArcIn.c:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1603)

Source: [7z.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L155) · [7z.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L175) · [7z.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L179) · [7z.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L178) · [7z.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L182) · [7z.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L180) · [7z.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L181) · [7z.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L183)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_045ea1790a6ee0bc"></a>
## `SzArEx_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void SzArEx_Free ( CSzArEx * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`SzArEx_Free`](../archive.lm2#L5896):**

```lm2
archive\lzma_sdk\SzArEx_Free(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L136)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7915902e2274ebd4"></a>
## `SzArEx_GetFileNameUtf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `fileIndex` | `size_t` | Index of the archive member whose UTF-16 name is requested. † |
| `dest` | `@UInt16` | Output UTF-16 code-unit buffer including the terminating zero; NULL queries the required length in 16-bit units. † |

**LMX result type:** `size_t`.

```c
size_t SzArEx_GetFileNameUtf16 ( const CSzArEx * p , size_t fileIndex , UInt16 * dest )
```

if dest == NULL, the return value specifies the required size of the buffer, in 16-bit characters, including the null-terminating character. if dest != NULL, the return value specifies the number of 16-bit characters that are written to the dest, including the null-terminating character.

**Native result:** `size_t`.

**Call shape [`SzArEx_GetFileNameUtf16`](../archive.lm2#L6531):**

```lm2
archive\lzma_sdk\SzArEx_GetFileNameUtf16(input_p input_fileIndex input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zArcIn.c:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1680)

Source: [7z.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L140) · [7z.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_891e9f66a39807ee"></a>
## `SzArEx_GetFolderFullPackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `folderIndex` | `UInt32` | Index of the 7z coding folder, which may contain a solid group of multiple archive files. † |
| `resSize` | `@UInt64` | Receives the total packed byte size of all streams belonging to the selected folder. † |

**LMX result type:** `int`.

```c
int SzArEx_GetFolderFullPackSize ( const CSzArEx * p , UInt32 folderIndex , UInt64 * resSize )
```

**Native result:** `int`.

**Call form `SzArEx_GetFolderFullPackSize`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [7z.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_402528a16b0f02bc"></a>
## `SzArEx_GetFolderStreamPos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `folderIndex` | `UInt32` | Index of the 7z coding folder, which may contain a solid group of multiple archive files. † |
| `indexInFolder` | `UInt32` | Packed-stream index within the selected coding folder. † |

**LMX result type:** `UInt64`.

```c
UInt64 SzArEx_GetFolderStreamPos ( const CSzArEx * p , UInt32 folderIndex , UInt32 indexInFolder )
```

**Native result:** `UInt64`.

**Call form `SzArEx_GetFolderStreamPos`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [7z.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L137)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e593529153a14804"></a>
## `SzArEx_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzArEx` | 7-Zip archive directory and decoding metadata. † |

```c
void SzArEx_Init ( CSzArEx * p )
```

**Native result:** `void`.

**Call shape [`SzArEx_Init`](../archive.lm2#L7376):**

```lm2
archive\lzma_sdk\SzArEx_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [7z.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_095cda4e784a1bfd"></a>
## `SzArEx_Open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `inStream` | `ILookInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `allocMain` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocTemp` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes SzArEx_Open ( CSzArEx * p , ILookInStreamPtr inStream , ISzAllocPtr allocMain , ISzAllocPtr allocTemp )
```

SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

**Native result:** `SRes`.

**Call shape [`SzArEx_Open`](../archive.lm2#L5885):**

```lm2
archive\lzma_sdk\SzArEx_Open(input_p input_inStream input_allocMain input_allocTemp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zArcIn.c:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1593)

Source: [7z.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L188) · [7z.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L199)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_370a7833effae010"></a>
## `SzAr_DecodeFolder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CSzAr` | 7-Zip archive directory and decoding metadata. † |
| `folderIndex` | `UInt32` | Index of the 7z coding folder, which may contain a solid group of multiple archive files. † |
| `stream` | `ILookInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `startPos` | `UInt64` | Base input-stream byte offset added to the folder packed-stream positions. † |
| `outBuffer` | `@Byte` | Destination for the complete decoded folder data. † |
| `outSize` | `size_t` | Output byte length, which must equal the folder declared unpacked size. † |
| `allocMain` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes SzAr_DecodeFolder ( const CSzAr * p , UInt32 folderIndex , ILookInStreamPtr stream , UInt64 startPos , Byte * outBuffer , size_t outSize , ISzAllocPtr allocMain )
```

**Native result:** `SRes`.

**Call shape [`SzAr_DecodeFolder`](../archive.lm2#L6565):**

```lm2
archive\lzma_sdk\SzAr_DecodeFolder(input_p input_folderIndex input_stream input_startPos input_outBuffer input_outSize input_allocMain)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zDec.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zDec.c&lang=en#line-630)

Source: [7z.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L100)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_67e42cf1bc4e0005"></a>
## `SzAr_GetFolderUnpackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CSzAr` | 7-Zip archive directory and decoding metadata. † |
| `folderIndex` | `UInt32` | Index of the 7z coding folder, which may contain a solid group of multiple archive files. † |

**LMX result type:** `UInt64`.

```c
UInt64 SzAr_GetFolderUnpackSize ( const CSzAr * p , UInt32 folderIndex )
```

**Native result:** `UInt64`.

**Call shape [`SzAr_GetFolderUnpackSize`](../archive.lm2#L6543):**

```lm2
archive\lzma_sdk\SzAr_GetFolderUnpackSize(input_p input_folderIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zArcIn.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-816)

Source: [7z.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L98)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0fde5807fe2e6492"></a>
## `SzFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `address` | `@` | Memory block released through the matching SDK allocator. † |

```c
void SzFree ( ISzAllocPtr p , void * address )
```

**Native result:** `void`.

**Call shape [`SzFree`](../archive.lm2#L4816):**

```lm2
archive\lzma_sdk\SzFree(input_p input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zAlloc.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-49)

Source: [7zAlloc.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L12)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6380116b057a9c7a"></a>
## `SzFreeTemp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `address` | `@` | Memory block released through the matching SDK allocator. † |

```c
void SzFreeTemp ( ISzAllocPtr p , void * address )
```

**Native result:** `void`.

**Call shape [`SzFreeTemp`](../archive.lm2#L4822):**

```lm2
archive\lzma_sdk\SzFreeTemp(input_p input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zAlloc.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-75)

Source: [7zAlloc.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L15)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b7c78653b4b87f51"></a>
## `SzGetNextFolderItem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@CSzFolder` | Output 7z folder coding graph with coders, stream bonds and packed-stream indexes. † |
| `sd` | `@CSzData` | Input byte span and remaining length, advanced while parsing the next folder coding graph. † |

**LMX result type:** `SRes`.

```c
SRes SzGetNextFolderItem ( CSzFolder * f , CSzData * sd )
```

**Native result:** `SRes`.

**Call shape [`SzGetNextFolderItem`](../archive.lm2#L6000):**

```lm2
archive\lzma_sdk\SzGetNextFolderItem(input_f input_sd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zArcIn.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-424)

Source: [7z.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L54) · [7z.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L51) · [7z.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L20)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e78321a45061d3f5"></a>
## `ThreadNextGroup_GetNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThreadNextGroup` | Processor-group selection state containing the group count and next group index. † |

**LMX result type:** `uint`.

```c
unsigned ThreadNextGroup_GetNext ( CThreadNextGroup * p )
```

**Native result:** `unsigned`.

**Call shape [`ThreadNextGroup_GetNext`](../archive.lm2#L7423):**

```lm2
archive\lzma_sdk\ThreadNextGroup_GetNext(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L157) · [Threads.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L154)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a024fae4902e247a"></a>
## `ThreadNextGroup_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThreadNextGroup` | Processor-group selection state containing the group count and next group index. † |
| `numGroups` | `uint` | Number of processor groups over which thread placement is distributed. † |
| `startGroup` | `uint` | Initial processor-group index for subsequent group selection. † |

```c
void ThreadNextGroup_Init ( CThreadNextGroup * p , unsigned numGroups , unsigned startGroup )
```

**Native result:** `void`.

**Call shape [`ThreadNextGroup_Init`](../archive.lm2#L6013):**

```lm2
archive\lzma_sdk\ThreadNextGroup_Init(input_p input_numGroups input_startGroup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L156) · [Threads.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L154)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_256df3f9057a57c2"></a>
## `Thread_Close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThread` | Worker-thread object. † |

**LMX result type:** `WRes`.

```c
WRes Thread_Close ( CThread * p )
```

**Native result:** `WRes`.

**Call shape [`Thread_Close`](../archive.lm2#L7408):**

```lm2
archive\lzma_sdk\Thread_Close(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L83)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_001f7fa8d8478dc0"></a>
## `Thread_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThread` | Worker-thread object. † |
| `func` | `THREAD_FUNC_TYPE` | Thread entry callback invoked with param. † |
| `param` | `LPVOID` | Opaque argument passed to the new thread entry callback. † |

**LMX result type:** `WRes`.

```c
WRes Thread_Create ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param )
```

**Native result:** `WRes`.

**Call shape [`Thread_Create`](../archive.lm2#L6027):**

```lm2
archive\lzma_sdk\Thread_Create(input_p input_func input_param)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L138)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d2724a75ee394086"></a>
## `Thread_Create_With_Affinity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThread` | Worker-thread object. † |
| `func` | `THREAD_FUNC_TYPE` | Thread entry callback invoked with param. † |
| `param` | `LPVOID` | Opaque argument passed to the new thread entry callback. † |
| `affinity` | `CAffinityMask` | Bit mask selecting processors on which the new thread may run. † |

**LMX result type:** `WRes`.

```c
WRes Thread_Create_With_Affinity ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , CAffinityMask affinity )
```

**Native result:** `WRes`.

**Call shape [`Thread_Create_With_Affinity`](../archive.lm2#L6043):**

```lm2
archive\lzma_sdk\Thread_Create_With_Affinity(input_p input_func input_param input_affinity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L139)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5f33c35acd21637f"></a>
## `Thread_Create_With_CpuSet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThread` | Worker-thread object. † |
| `func` | `THREAD_FUNC_TYPE` | Thread entry callback invoked with param. † |
| `param` | `LPVOID` | Opaque argument passed to the new thread entry callback. † |
| `cpuSet` | `@const_CCpuSet` | Processor set restricting the new thread CPU affinity. † |

**LMX result type:** `WRes`.

```c
WRes Thread_Create_With_CpuSet ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , const CCpuSet * cpuSet )
```

**Native result:** `WRes`.

**Call shape [`Thread_Create_With_CpuSet`](../archive.lm2#L6059):**

```lm2
archive\lzma_sdk\Thread_Create_With_CpuSet(input_p input_func input_param input_cpuSet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L147)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b9ee5d4d4e242871"></a>
## `Thread_Create_With_Group`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThread` | Worker-thread object. † |
| `func` | `THREAD_FUNC_TYPE` | Thread entry callback invoked with param. † |
| `param` | `LPVOID` | Opaque argument passed to the new thread entry callback. † |
| `group` | `uint` | Operating-system processor group selected for the new thread. † |
| `affinityMask` | `CAffinityMask` | Bit mask selecting processors on which the new thread may run. † |

**LMX result type:** `WRes`.

```c
WRes Thread_Create_With_Group ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , unsigned group , CAffinityMask affinityMask )
```

**Native result:** `WRes`.

**Call shape [`Thread_Create_With_Group`](../archive.lm2#L6077):**

```lm2
archive\lzma_sdk\Thread_Create_With_Group(input_p input_func input_param input_group input_affinityMask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L143)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2264742d1be4ffc3"></a>
## `Thread_Wait_Close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThread` | Worker-thread object. † |

**LMX result type:** `WRes`.

```c
WRes Thread_Wait_Close ( CThread * p )
```

**Native result:** `WRes`.

**Call shape [`Thread_Wait_Close`](../archive.lm2#L7413):**

```lm2
archive\lzma_sdk\Thread_Wait_Close(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Threads.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L140)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_384306a894335c5d"></a>
## `XzBlock_Parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzBlock` | Output XZ block description containing packed/unpacked sizes, block flags and filter identifiers/properties. † |
| `header` | `@const_Byte` | Encoded XZ block-header bytes containing flags, sizes and filter properties. † |

**LMX result type:** `SRes`.

```c
SRes XzBlock_Parse ( CXzBlock * p , const Byte * header )
```

**Native result:** `SRes`.

**Call shape [`XzBlock_Parse`](../archive.lm2#L6105):**

```lm2
archive\lzma_sdk\XzBlock_Parse(input_p input_header)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L58) · [Xz.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b5a103ed4d363a4a"></a>
## `XzBlock_ReadHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzBlock` | Output XZ block description containing packed/unpacked sizes, block flags and filter identifiers/properties. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `isIndex` | `@BoolInt` | Receives whether the next record begins the XZ index rather than a data block. † |
| `headerSizeRes` | `@UInt32` | Receives the block-header byte size. † |

**LMX result type:** `SRes`.

```c
SRes XzBlock_ReadHeader ( CXzBlock * p , ISeqInStreamPtr inStream , BoolInt * isIndex , UInt32 * headerSizeRes )
```

**Native result:** `SRes`.

**Call shape [`XzBlock_ReadHeader`](../archive.lm2#L6093):**

```lm2
archive\lzma_sdk\XzBlock_ReadHeader(input_p input_inStream input_isIndex input_headerSizeRes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L59) · [Xz.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_87cb8e97d322f752"></a>
## `XzCheck_Final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzCheck` | XZ integrity-check state containing the chosen check identifier and CRC32, CRC64 or SHA-256 accumulator. † |
| `digest` | `@Byte` | Output integrity-check bytes, sized according to the selected CRC32, CRC64 or SHA-256 check. † |

**LMX result type:** `int`.

```c
int XzCheck_Final ( CXzCheck * p , Byte * digest )
```

**Native result:** `int`.

**Call shape [`XzCheck_Final`](../archive.lm2#L6130):**

```lm2
archive\lzma_sdk\XzCheck_Final(input_p input_digest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L97) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_722b45497f850207"></a>
## `XzCheck_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzCheck` | XZ integrity-check state containing the chosen check identifier and CRC32, CRC64 or SHA-256 accumulator. † |
| `mode` | `uint` | XZ check identifier: none, CRC32, CRC64 or SHA-256. † |

```c
void XzCheck_Init ( CXzCheck * p , unsigned mode )
```

**Native result:** `void`.

**Call shape [`XzCheck_Init`](../archive.lm2#L6141):**

```lm2
archive\lzma_sdk\XzCheck_Init(input_p input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L95) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_49f8f083c267fd22"></a>
## `XzCheck_Update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzCheck` | XZ integrity-check state containing the chosen check identifier and CRC32, CRC64 or SHA-256 accumulator. † |
| `data` | `const_void_ptr` | Input bytes included in the XZ integrity check. † |
| `size` | `size_t` | Number of input bytes added to the integrity check. † |

```c
void XzCheck_Update ( CXzCheck * p , const void * data , size_t size )
```

**Native result:** `void`.

**Call shape [`XzCheck_Update`](../archive.lm2#L6118):**

```lm2
archive\lzma_sdk\XzCheck_Update(input_p input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L96) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_71aa1a68b1dac5df"></a>
## `XzDecMtProps_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzDecMtProps` | XZ decoder settings including buffer sizes, optional error recovery and multithread memory/thread limits. † |

```c
void XzDecMtProps_Init ( CXzDecMtProps * p )
```

**Native result:** `void`.

**Call shape [`XzDecMtProps_Init`](../archive.lm2#L7432):**

```lm2
archive\lzma_sdk\XzDecMtProps_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L457) · [Xz.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L455)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7670cfae59085ab3"></a>
## `XzDecMt_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | XzDecMt uses CAlignOffsetAlloc internally for addresses allocated by (alloc). |
| `allocMid` | `ISzAllocPtr` | for big allocations, aligned allocation is better |

**LMX result type:** `CXzDecMtHandle`.

```c
CXzDecMtHandle XzDecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

**Native result:** `CXzDecMtHandle`.

**Call shape [`XzDecMt_Create`](../archive.lm2#L4099):**

```lm2
archive\lzma_sdk\XzDecMt_Create(input_alloc input_allocMid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L463) · [Xz.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L468)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_299ee1d125f40022"></a>
## `XzDecMt_Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CXzDecMtHandle` | XZ stream unpacker state. † |
| `props` | `@const_CXzDecMtProps` | XZ decoder settings including buffer sizes, optional error recovery and multithread memory/thread limits. † |
| `outDataSize` | `@const_UInt64` | NULL means undefined |
| `finishMode` | `int` | 0 - partial unpacking is allowed, 1 - xz stream(s) must be finished |
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `stat` | `@CXzStatInfo` | out: decoding results and statistics |
| `isMT` | `@int` | out: 0 means that ST (Single-Thread) version was used 1 means that MT (Multi-Thread) version was used |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |

**LMX result type:** `SRes`.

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

**Call shape [`XzDecMt_Decode`](../archive.lm2#L4664):**

```lm2
archive\lzma_sdk\XzDecMt_Decode(input_p input_props input_outDataSize input_finishMode input_outStream input_inStream input_stat input_isMT input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L504) · [Xz.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L527) · [Xz.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L530) · [Xz.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L536) · [Xz.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L529) · [Xz.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L455) · [Xz.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L535)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a231f06416bea8dc"></a>
## `XzDecMt_Destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CXzDecMtHandle` | XZ stream unpacker state. † |

```c
void XzDecMt_Destroy ( CXzDecMtHandle p )
```

**Native result:** `void`.

**Call shape [`XzDecMt_Destroy`](../archive.lm2#L3742):**

```lm2
archive\lzma_sdk\XzDecMt_Destroy(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L469)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e4e67b2a14f85836"></a>
## `XzEnc_Create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocBig` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `CXzEncHandle`.

```c
CXzEncHandle XzEnc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

Z7_DECLARE_HANDLE(CXzEncHandle)

**Native result:** `CXzEncHandle`.

**Call shape [`XzEnc_Create`](../archive.lm2#L4076):**

```lm2
archive\lzma_sdk\XzEnc_Create(input_alloc input_allocBig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L47) · [XzEnc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L49)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_838816b18ad119c8"></a>
## `XzEnc_Destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | XZ stream encoder state. † |

```c
void XzEnc_Destroy ( CXzEncHandle p )
```

**Native result:** `void`.

**Call shape [`XzEnc_Destroy`](../archive.lm2#L3771):**

```lm2
archive\lzma_sdk\XzEnc_Destroy(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L50)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_180a177dbb38e2f1"></a>
## `XzEnc_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | XZ stream encoder state. † |
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |

**LMX result type:** `SRes`.

```c
SRes XzEnc_Encode ( CXzEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape [`XzEnc_Encode`](../archive.lm2#L4680):**

```lm2
archive\lzma_sdk\XzEnc_Encode(input_p input_outStream input_inStream input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L53)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5eae06bea828ca52"></a>
## `XzEnc_SetDataSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | XZ stream encoder state. † |
| `expectedDataSiize` | `UInt64` | Expected uncompressed input size in bytes supplied as an encoder sizing hint. † |

```c
void XzEnc_SetDataSize ( CXzEncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Call shape [`XzEnc_SetDataSize`](../archive.lm2#L4691):**

```lm2
archive\lzma_sdk\XzEnc_SetDataSize(input_p input_expectedDataSiize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d0a72de0f62d9f8f"></a>
## `XzEnc_SetProps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | XZ stream encoder state. † |
| `props` | `@const_CXzProps` | XZ encoding configuration combining LZMA2/filter properties, checksum type, block sizing and threading. † |

**LMX result type:** `SRes`.

```c
SRes XzEnc_SetProps ( CXzEncHandle p , const CXzProps * props )
```

**Native result:** `SRes`.

**Call shape [`XzEnc_SetProps`](../archive.lm2#L4703):**

```lm2
archive\lzma_sdk\XzEnc_SetProps(input_p input_props)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L51) · [XzEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L41)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_96735bd0cda0115f"></a>
## `XzFilterProps_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzFilterProps` | Filter configuration containing method identifier, delta distance and optional starting instruction address. † |

```c
void XzFilterProps_Init ( CXzFilterProps * p )
```

**Native result:** `void`.

**Call shape [`XzFilterProps_Init`](../archive.lm2#L7441):**

```lm2
archive\lzma_sdk\XzFilterProps_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L26) · [XzEnc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L24)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_35830e5254859224"></a>
## `XzFlags_GetCheckSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `CXzStreamFlags` | XZ stream flags whose low check-identifier bits determine the integrity-check size. † |

**LMX result type:** `uint`.

```c
unsigned XzFlags_GetCheckSize ( CXzStreamFlags f )
```

**Native result:** `unsigned`.

**Call shape [`XzFlags_GetCheckSize`](../archive.lm2#L3831):**

```lm2
archive\lzma_sdk\XzFlags_GetCheckSize(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L104)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a35956fddf606937"></a>
## `XzProps_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzProps` | XZ encoding configuration combining LZMA2/filter properties, checksum type, block sizing and threading. † |

```c
void XzProps_Init ( CXzProps * p )
```

**Native result:** `void`.

**Call shape [`XzProps_Init`](../archive.lm2#L7450):**

```lm2
archive\lzma_sdk\XzProps_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L43) · [XzEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L41)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_50f69c9e8bc1bf20"></a>
## `XzStatInfo_Clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzStatInfo` | Decode report containing byte/stream/block counts, truncated/trailing-data flags and decoding/I/O/progress error results. † |

```c
void XzStatInfo_Clear ( CXzStatInfo * p )
```

**Native result:** `void`.

**Call shape [`XzStatInfo_Clear`](../archive.lm2#L7459):**

```lm2
archive\lzma_sdk\XzStatInfo_Clear(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L502) · [Xz.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L500)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ac9a919122bc76ea"></a>
## `XzUnpacker_Code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `srcFinished` | `int` | Indicates that no more source bytes follow the supplied input. † |
| `finishMode` | `ECoderFinishMode` | It has meaning only if the decoding reaches output limit (*destLen). CODER_FINISH_ANY - use smallest number of input bytes CODER_FINISH_END - read EndOfStream marker after decoding |
| `status` | `@ECoderStatus` | CODER_STATUS_NOT_FINISHED, CODER_STATUS_NEEDS_MORE_INPUT - the decoder can return it in two cases: 1) it needs more input data to finish current xz stream 2) xz stream was finished successfully. But the decoder supports multiple concatented xz streams. So it expects more input data for new xz streams. Call XzUnpacker_IsStreamWasFinished() to check that latest xz stream was finished successfully. |

**LMX result type:** `SRes`.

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

**Call shape [`XzUnpacker_Code`](../archive.lm2#L6250):**

```lm2
archive\lzma_sdk\XzUnpacker_Code(input_p input_dest input_destLen input_src input_srcLen input_srcFinished input_finishMode input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L333) · [Xz.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L365) · [Xz.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L334) · [Xz.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L341)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9ed6eba5267164cc"></a>
## `XzUnpacker_CodeFull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `@const_Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ECoderFinishMode` | Whether decoding may stop at the output limit or must also reach the stream end marker. † |
| `status` | `@ECoderStatus` | Output decoding status distinguishing end-marker completion, incomplete stream and need for more input. † |

**LMX result type:** `SRes`.

```c
SRes XzUnpacker_CodeFull ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ECoderFinishMode finishMode , ECoderStatus * status )
```

**Native result:** `SRes`.

**Call shape [`XzUnpacker_CodeFull`](../archive.lm2#L6209):**

```lm2
archive\lzma_sdk\XzUnpacker_CodeFull(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_adaa4ce9b72ea487"></a>
## `XzUnpacker_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |
| `alloc` | `ISzAllocPtr` | aligned for cache line allocation is better |

```c
void XzUnpacker_Construct ( CXzUnpacker * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`XzUnpacker_Construct`](../archive.lm2#L6187):**

```lm2
archive\lzma_sdk\XzUnpacker_Construct(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L281) · [Xz.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L282)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_98d916c80bdb3d6b"></a>
## `XzUnpacker_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |

```c
void XzUnpacker_Free ( CXzUnpacker * p )
```

**Native result:** `void`.

**Call shape [`XzUnpacker_Free`](../archive.lm2#L7477):**

```lm2
archive\lzma_sdk\XzUnpacker_Free(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L285)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cb841abc19aaeba2"></a>
## `XzUnpacker_GetExtraSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CXzUnpacker` | XZ stream unpacker state. † |

**LMX result type:** `UInt64`.

```c
UInt64 XzUnpacker_GetExtraSize ( const CXzUnpacker * p )
```

XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state. These bytes can be some data after xz archive, or it can be start of new xz stream.

Call XzUnpacker_GetExtraSize() after XzUnpacker_Code() function to detect real size of
xz stream in two cases, if XzUnpacker_Code() returns:
res == SZ_OK && status == CODER_STATUS_NEEDS_MORE_INPUT
res == SZ_ERROR_NO_ARCHIVE

**Native result:** `UInt64`.

**Call shape [`XzUnpacker_GetExtraSize`](../archive.lm2#L7578):**

```lm2
archive\lzma_sdk\XzUnpacker_GetExtraSize(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L380) · [Xz.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6571961d03f23f20"></a>
## `XzUnpacker_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |

```c
void XzUnpacker_Init ( CXzUnpacker * p )
```

**Native result:** `void`.

**Call shape [`XzUnpacker_Init`](../archive.lm2#L7482):**

```lm2
archive\lzma_sdk\XzUnpacker_Init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L283)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8d2bb4d4b69f56ca"></a>
## `XzUnpacker_IsBlockFinished`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CXzUnpacker` | XZ stream unpacker state. † |

**LMX result type:** `BoolInt`.

```c
BoolInt XzUnpacker_IsBlockFinished ( const CXzUnpacker * p )
```

**Native result:** `BoolInt`.

**Call shape [`XzUnpacker_IsBlockFinished`](../archive.lm2#L7559):**

```lm2
archive\lzma_sdk\XzUnpacker_IsBlockFinished(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L408)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_623bf777b5095345"></a>
## `XzUnpacker_IsStreamWasFinished`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CXzUnpacker` | XZ stream unpacker state. † |

**LMX result type:** `BoolInt`.

```c
BoolInt XzUnpacker_IsStreamWasFinished ( const CXzUnpacker * p )
```

If you decode full xz stream(s), then you can call XzUnpacker_IsStreamWasFinished() after successful XzUnpacker_CodeFull() or after last call of XzUnpacker_Code().

**Native result:** `BoolInt`.

**Call shape [`XzUnpacker_IsStreamWasFinished`](../archive.lm2#L7566):**

```lm2
archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L373) · [Xz.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L378)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d97732b5346d8643"></a>
## `XzUnpacker_PrepareToRandomBlockDecoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |

```c
void XzUnpacker_PrepareToRandomBlockDecoding ( CXzUnpacker * p )
```

for random block decoding: XzUnpacker_Init(); set CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

**Native result:** `void`.

**Call shape [`XzUnpacker_PrepareToRandomBlockDecoding`](../archive.lm2#L7489):**

```lm2
archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L395) · [Xz.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L407)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_36030e45b47d0a6a"></a>
## `XzUnpacker_SetOutBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |
| `outBuf` | `@Byte` | Caller buffer for the complete uncompressed data, also used as the LZMA2 dictionary in direct-output mode. † |
| `outBufSize` | `size_t` | Length or extent of the data referenced by `outBuf`. † |

```c
void XzUnpacker_SetOutBuf ( CXzUnpacker * p , Byte * outBuf , size_t outBufSize )
```

**Native result:** `void`.

**Call shape [`XzUnpacker_SetOutBuf`](../archive.lm2#L6263):**

```lm2
archive\lzma_sdk\XzUnpacker_SetOutBuf(input_p input_outBuf input_outBufSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L284)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fcdd9923d1554325"></a>
## `Xz_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzStream` | XZ stream index with stream flags, block packed/unpacked sizes and archive starting offset. † |

```c
void Xz_Construct ( CXzStream * p )
```

**Native result:** `void`.

**Call shape [`Xz_Construct`](../archive.lm2#L7468):**

```lm2
archive\lzma_sdk\Xz_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L125) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_31b9667a45821fde"></a>
## `Xz_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `props` | `@const_CXzProps` | XZ encoding configuration combining LZMA2/filter properties, checksum type, block sizing and threading. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |

**LMX result type:** `SRes`.

```c
SRes Xz_Encode ( ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , const CXzProps * props , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape [`Xz_Encode`](../archive.lm2#L4805):**

```lm2
archive\lzma_sdk\Xz_Encode(input_outStream input_inStream input_props input_progress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L55) · [XzEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L41)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c69014159b831da0"></a>
## `Xz_EncodeEmpty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |

**LMX result type:** `SRes`.

```c
SRes Xz_EncodeEmpty ( ISeqOutStreamPtr outStream )
```

**Native result:** `SRes`.

**Call shape [`Xz_EncodeEmpty`](../archive.lm2#L4031):**

```lm2
archive\lzma_sdk\Xz_EncodeEmpty(input_outStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [XzEnc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L58)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_63e63a3775cbcf5b"></a>
## `Xz_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzStream` | XZ stream index with stream flags, block packed/unpacked sizes and archive starting offset. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void Xz_Free ( CXzStream * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`Xz_Free`](../archive.lm2#L6176):**

```lm2
archive\lzma_sdk\Xz_Free(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L126) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b39f2d9f97fe21f0"></a>
## `Xz_GetPackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CXzStream` | XZ stream index with stream flags, block packed/unpacked sizes and archive starting offset. † |

**LMX result type:** `UInt64`.

```c
UInt64 Xz_GetPackSize ( const CXzStream * p )
```

**Native result:** `UInt64`.

**Call shape [`Xz_GetPackSize`](../archive.lm2#L7544):**

```lm2
archive\lzma_sdk\Xz_GetPackSize(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L131) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9c9a3171f7884100"></a>
## `Xz_GetUnpackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CXzStream` | XZ stream index with stream flags, block packed/unpacked sizes and archive starting offset. † |

**LMX result type:** `UInt64`.

```c
UInt64 Xz_GetUnpackSize ( const CXzStream * p )
```

**Native result:** `UInt64`.

**Call shape [`Xz_GetUnpackSize`](../archive.lm2#L7549):**

```lm2
archive\lzma_sdk\Xz_GetUnpackSize(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L130) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_204286e8e6b2c457"></a>
## `Xz_ParseHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzStreamFlags` | Receives the validated XZ stream flags, including the integrity-check identifier. † |
| `buf` | `@const_Byte` | Input XZ stream-header bytes containing signature, flags and header CRC. † |

**LMX result type:** `SRes`.

```c
SRes Xz_ParseHeader ( CXzStreamFlags * p , const Byte * buf )
```

**Native result:** `SRes`.

**Call shape [`Xz_ParseHeader`](../archive.lm2#L6165):**

```lm2
archive\lzma_sdk\Xz_ParseHeader(input_p input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_208413b13a59d0cf"></a>
## `Xz_ReadHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzStreamFlags` | Receives the validated XZ stream flags, including the integrity-check identifier. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |

**LMX result type:** `SRes`.

```c
SRes Xz_ReadHeader ( CXzStreamFlags * p , ISeqInStreamPtr inStream )
```

**Native result:** `SRes`.

**Call shape [`Xz_ReadHeader`](../archive.lm2#L6153):**

```lm2
archive\lzma_sdk\Xz_ReadHeader(input_p input_inStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ee478932fdf30738"></a>
## `Xz_ReadVarInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_Byte` | Input bytes of an XZ variable-length unsigned integer. † |
| `maxSize` | `size_t` | Maximum input bytes available when decoding the variable-length integer. † |
| `value` | `@UInt64` | Receives the decoded unsigned integer. † |

**LMX result type:** `EXTERN_C_BEGIN_unsigned`.

```c
EXTERN_C_BEGIN unsigned Xz_ReadVarInt ( const Byte * p , size_t maxSize , UInt64 * value )
```

Xz.h - Xz interface Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN unsigned`.

**Call shape [`Xz_ReadVarInt`](../archive.lm2#L6485):**

```lm2
archive\lzma_sdk\Xz_ReadVarInt(input_p input_maxSize input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L1) · [Xz.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L24)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fc3533fc3bb7331a"></a>
## `Xz_StateCoder_Bc_SetFromMethod_Func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@IStateCoder` | Stateful coder interface configured with the selected branch-conversion filter. † |
| `id` | `UInt64` | XZ filter method identifier selecting the machine-code branch conversion. † |
| `func` | `Xz_Func_BcFilterStateBase_Filter` | Branch-filter implementation installed in the stateful coder interface. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes Xz_StateCoder_Bc_SetFromMethod_Func ( IStateCoder * p , UInt64 id , Xz_Func_BcFilterStateBase_Filter func , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape [`Xz_StateCoder_Bc_SetFromMethod_Func`](../archive.lm2#L6310):**

```lm2
archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(input_p input_id input_func input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L198)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e35c24a860241f74"></a>
## `Xz_WriteVarInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@Byte` | Output buffer receiving the XZ variable-length integer encoding. † |
| `v` | `UInt64` | Unsigned integer to encode in XZ variable-length form. † |

**LMX result type:** `uint`.

```c
unsigned Xz_WriteVarInt ( Byte * buf , UInt64 v )
```

**Native result:** `unsigned`.

**Call shape [`Xz_WriteVarInt`](../archive.lm2#L5121):**

```lm2
archive\lzma_sdk\Xz_WriteVarInt(input_buf input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L25)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5abc4ae0f7388288"></a>
## `Xzs_Construct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzs` | Collection of XZ stream indexes, with stream count, allocated capacity and per-stream block metadata. † |

```c
void Xzs_Construct ( CXzs * p )
```

**Native result:** `void`.

**Call shape [`Xzs_Construct`](../archive.lm2#L7498):**

```lm2
archive\lzma_sdk\Xzs_Construct(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L141) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1f42c4c91a787cc2"></a>
## `Xzs_Free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzs` | Collection of XZ stream indexes, with stream count, allocated capacity and per-stream block metadata. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

```c
void Xzs_Free ( CXzs * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Call shape [`Xzs_Free`](../archive.lm2#L6294):**

```lm2
archive\lzma_sdk\Xzs_Free(input_p input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L142) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b4022215fd42b336"></a>
## `Xzs_GetNumBlocks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CXzs` | Collection of XZ stream indexes, with stream count, allocated capacity and per-stream block metadata. † |

**LMX result type:** `UInt64`.

```c
UInt64 Xzs_GetNumBlocks ( const CXzs * p )
```

**Native result:** `UInt64`.

**Call shape [`Xzs_GetNumBlocks`](../archive.lm2#L7588):**

```lm2
archive\lzma_sdk\Xzs_GetNumBlocks(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L149) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a4f6d97e7e1ed5b9"></a>
## `Xzs_GetUnpackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_CXzs` | Collection of XZ stream indexes, with stream count, allocated capacity and per-stream block metadata. † |

**LMX result type:** `UInt64`.

```c
UInt64 Xzs_GetUnpackSize ( const CXzs * p )
```

**Native result:** `UInt64`.

**Call shape [`Xzs_GetUnpackSize`](../archive.lm2#L7593):**

```lm2
archive\lzma_sdk\Xzs_GetUnpackSize(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L150) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3d5563a82d6a5a9c"></a>
## `Xzs_ReadBackward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzs` | Collection of XZ stream indexes, with stream count, allocated capacity and per-stream block metadata. † |
| `inStream` | `ILookInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `startOffset` | `@Int64` | Byte position identifying the beginning/boundary found while scanning concatenated XZ streams backwards. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes Xzs_ReadBackward ( CXzs * p , ILookInStreamPtr inStream , Int64 * startOffset , ICompressProgressPtr progress , ISzAllocPtr alloc )
```

Xzs_ReadBackward() must be called for empty CXzs object. Xzs_ReadBackward() can return non empty object with (p->num != 0) even in case of error.

**Native result:** `SRes`.

**Call shape [`Xzs_ReadBackward`](../archive.lm2#L6283):**

```lm2
archive\lzma_sdk\Xzs_ReadBackward(input_p input_inStream input_startOffset input_progress input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Xz.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L143) · [Xz.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L147) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f1defc5b6872b893"></a>
## `z7_AlignedAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
void * z7_AlignedAlloc ( size_t size )
```

**Native result:** `void *`.

**Call shape [`z7_AlignedAlloc`](../archive.lm2#L7613):**

```lm2
archive\lzma_sdk\z7_AlignedAlloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L25)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bbdda0adf6b5f3a9"></a>
## `z7_AlignedFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Memory block released through the matching SDK allocator. † |

```c
void z7_AlignedFree ( void * p )
```

**Native result:** `void`.

**Call shape [`z7_AlignedFree`](../archive.lm2#L6833):**

```lm2
archive\lzma_sdk\z7_AlignedFree(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L26)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ff151bc923abdc1f"></a>
## `z7_BranchConvSt_X86_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |
| `state` | `@UInt32` | Persistent x86 conversion state carried across successive data blocks. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConvSt_X86_Dec ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConvSt_X86_Dec`](../archive.lm2#L5101):**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Dec(input_data input_size input_pc input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L27)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b3f194cd65c394fe"></a>
## `z7_BranchConvSt_X86_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |
| `state` | `@UInt32` | Persistent x86 conversion state carried across successive data blocks. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConvSt_X86_Enc ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConvSt_X86_Enc`](../archive.lm2#L5109):**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Enc(input_data input_size input_pc input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L28)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0c9ce546919d813e"></a>
## `z7_BranchConv_ARM64_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_ARM64_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_ARM64_Dec`](../archive.lm2#L4994):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Dec(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a2cf273a70493174"></a>
## `z7_BranchConv_ARM64_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_ARM64_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_ARM64_Enc`](../archive.lm2#L5001):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Enc(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_35bfc5d3cd7c5b31"></a>
## `z7_BranchConv_ARMT_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_ARMT_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_ARMT_Dec`](../archive.lm2#L5008):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Dec(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1e5db40db9c4326a"></a>
## `z7_BranchConv_ARMT_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_ARMT_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_ARMT_Enc`](../archive.lm2#L5015):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Enc(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_eef83e40d737c30b"></a>
## `z7_BranchConv_ARM_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_ARM_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_ARM_Dec`](../archive.lm2#L5022):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Dec(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6af1ada2d827e494"></a>
## `z7_BranchConv_ARM_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_ARM_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_ARM_Enc`](../archive.lm2#L5029):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Enc(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_83b03597fad83491"></a>
## `z7_BranchConv_IA64_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_IA64_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_IA64_Dec`](../archive.lm2#L5036):**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Dec(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c5f45196498a6485"></a>
## `z7_BranchConv_IA64_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_IA64_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_IA64_Enc`](../archive.lm2#L5043):**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Enc(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_18ed28288f3866e2"></a>
## `z7_BranchConv_PPC_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_PPC_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_PPC_Dec`](../archive.lm2#L5050):**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Dec(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_28c433a141d7c620"></a>
## `z7_BranchConv_PPC_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_PPC_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_PPC_Enc`](../archive.lm2#L5057):**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Enc(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_dc33850622dff097"></a>
## `z7_BranchConv_RISCV_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_RISCV_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_RISCV_Dec`](../archive.lm2#L5064):**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Dec(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_10658db91cc58661"></a>
## `z7_BranchConv_RISCV_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_RISCV_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_RISCV_Enc`](../archive.lm2#L5071):**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Enc(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_faec3c867d44ea03"></a>
## `z7_BranchConv_SPARC_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_SPARC_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_SPARC_Dec`](../archive.lm2#L5078):**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Dec(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_eaa9173fe6d60cde"></a>
## `z7_BranchConv_SPARC_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@Byte` | Machine-code bytes transformed in place between relative branch addresses and compression-friendly addresses. † |
| `size` | `SizeT` | Number of machine-code bytes available to the branch converter. † |
| `pc` | `UInt32` | Instruction address corresponding to the start of the supplied data block. † |

**LMX result type:** `@Byte`.

```c
Byte * z7_BranchConv_SPARC_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Call shape [`z7_BranchConv_SPARC_Enc`](../archive.lm2#L5085):**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Enc(input_data input_size input_pc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a7286ebdd682fea0"></a>
## `z7_GetFunc_CrcUpdate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `algo` | `uint` | CRC update implementation selector; zero selects the default, other supported values select compiled software or hardware variants. † |

**LMX result type:** `Z7_CRC_UPDATE_FUNC`.

```c
Z7_CRC_UPDATE_FUNC z7_GetFunc_CrcUpdate ( unsigned algo )
```

**Native result:** `Z7_CRC_UPDATE_FUNC`.

**Call shape [`z7_GetFunc_CrcUpdate`](../archive.lm2#L7636):**

```lm2
archive\lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [7zCrc.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-377)

Source: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c062609fa27ee2a7"></a>
## `z7_LargePage_Set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `UInt32` | Z7_LARGE_PAGES_FLAG options selecting huge-page allocation/advice and explicit page-size or threshold settings. † |
| `pageSize` | `size_t` | Requested large-page size in bytes when explicitly selected by flags. † |
| `threshold` | `size_t` | Allocation-size threshold in bytes for applying the large-page policy. † |

```c
void z7_LargePage_Set ( UInt32 flags , size_t pageSize , size_t threshold )
```

**Native result:** `void`.

**Call shape [`z7_LargePage_Set`](../archive.lm2#L4926):**

```lm2
archive\lzma_sdk\z7_LargePage_Set(input_flags input_pageSize input_threshold)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Alloc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_af4a9199a63fb5ff"></a>
## `z7_SwapBytes2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@UInt16` | Array of 16- or 32-bit words whose byte order is reversed in place. † |
| `numItems` | `size_t` | Number of words to byte-swap, rather than a byte length. † |

**LMX result type:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void z7_SwapBytes2 ( UInt16 * data , size_t numItems )
```

SwapBytes.h -- Byte Swap conversion filter 2023-04-02 : Igor Pavlov : Public domain

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape [`z7_SwapBytes2`](../archive.lm2#L6323):**

```lm2
archive\lzma_sdk\z7_SwapBytes2(input_data input_numItems)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SwapBytes.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L1) · [SwapBytes.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L11)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5458b0869ad0b376"></a>
## `z7_SwapBytes4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@UInt32` | Array of 16- or 32-bit words whose byte order is reversed in place. † |
| `numItems` | `size_t` | Number of words to byte-swap, rather than a byte length. † |

```c
void z7_SwapBytes4 ( UInt32 * data , size_t numItems )
```

**Native result:** `void`.

**Call shape [`z7_SwapBytes4`](../archive.lm2#L6430):**

```lm2
archive\lzma_sdk\z7_SwapBytes4(input_data input_numItems)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SwapBytes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L12)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5a9b04cfcbe9285d"></a>
## `z7_SwapBytesPrepare`

### Arguments

No arguments.

```c
void z7_SwapBytesPrepare ( void )
```

**Native result:** `void`.

**Call shape [`z7_SwapBytesPrepare`](../archive.lm2#L6791):**

```lm2
archive\lzma_sdk\z7_SwapBytesPrepare()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [SwapBytes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_19e9ddf857a22d2f"></a>
## `z7_sysctlbyname_Get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | System-control property name queried through sysctlbyname. † |
| `buf` | `@` | Output buffer receiving the queried system-control value. † |
| `bufSize` | `@size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `int`.

```c
int z7_sysctlbyname_Get ( const char * name , void * buf , size_t * bufSize )
```

MY_HWCAP_CHECK_FUNC (SHA3)

**Native result:** `int`.

**Call shape [`z7_sysctlbyname_Get`](../archive.lm2#L4968):**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get(input_name input_buf input_bufSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [CpuArch.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-956)

Source: [CpuArch.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L942) · [CpuArch.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L713)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3108367a2ce8d9cc"></a>
## `z7_sysctlbyname_Get_UInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | System-control property name queried through sysctlbyname. † |
| `val` | `@UInt32` | Receives the queried system-control value as an unsigned 32-bit integer. † |

**LMX result type:** `int`.

```c
int z7_sysctlbyname_Get_UInt32 ( const char * name , UInt32 * val )
```

**Native result:** `int`.

**Call shape [`z7_sysctlbyname_Get_UInt32`](../archive.lm2#L4953):**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(input_name input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [CpuArch.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-961)

Source: [CpuArch.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L714)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_63c63ab0931369dd"></a>
## `z7_x86_cpuid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `UInt32_array_4` | Output CPUID register words in EAX, EBX, ECX, EDX order. † |
| `function` | `UInt32` | CPUID query leaf placed in EAX. † |

**LMX result type:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL z7_x86_cpuid ( UInt32 a [ 4 ] , UInt32 function )
```

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape [`z7_x86_cpuid`](../archive.lm2#L4886):**

```lm2
archive\lzma_sdk\z7_x86_cpuid(input_a input_function)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [CpuArch.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-84) · [CpuArch.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-147) · [CpuArch.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-195)

Source: [CpuArch.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L671)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ca4d8666c20ba872"></a>
## `z7_x86_cpuid_GetMaxFunc`

### Arguments

No arguments.

**LMX result type:** `UInt32_Z7_FASTCALL`.

```c
UInt32 Z7_FASTCALL z7_x86_cpuid_GetMaxFunc ( void )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Call shape [`z7_x86_cpuid_GetMaxFunc`](../archive.lm2#L6767):**

```lm2
archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [CpuArch.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-152) · [CpuArch.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-161)

Source: [CpuArch.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L672)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)
