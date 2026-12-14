# archives:lzma_sdk — method reference

Pinned source version: `26.06`. License: Public domain with explicit unrestricted SDK permission grant.

<a id="example"></a>
## LMX example · `CrcCalc`

Call `CrcGenerateTable` once before the first CRC-32 calculation. The buffer `digits` contains the nine ASCII bytes `123456789`.

```lm2
BlockChecksum:
    const: digits :@
    return: archive\lzma_sdk\UInt32_Z7_FASTCALL
    run:
        byteCount :size_t 9
        return: archive\lzma_sdk\CrcCalc(digits byteCount)
```

The checksum is `0xCBF43926`. Including a trailing zero byte would change it.

[`CrcCalc`](#method-capi_bbee104113a18a45)

## Practical examples

- [Prepare samples with a delta filter](#scenario-more_data_lzma_delta)

## Function examples

[`AesGenTables`](#worked-capi_fc7b57454c26dcce) · [`Bcj2Dec_Decode`](#worked-capi_a7fbb0305abbd0f6) · [`Bcj2Enc_Init`](#worked-capi_df1b693f0808e2ca) · [`CrcGenerateTable`](#worked-capi_191acfa161c0b61d)

[`File_GetLength`](#worked-capi_1c281f14de85fefe) · [`MtProgress_GetError`](#worked-capi_0572204ee180fa13) · [`Sha256_SetFunction`](#worked-capi_ff5051eb8ecbf20d) · [`z7_SwapBytes2`](#worked-capi_af4a9199a63fb5ff)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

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

**Call shape [`AesCbc_Decode`](../archive.lm2#L6200):**

```lm2
archive\lzma_sdk\AesCbc_Decode(input_ivAes input_data input_numBlocks)
```

Source: [Aes.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-48) · [LMX adapter: archive.lm2:6190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6190)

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

**Call shape [`AesCbc_Decode_HW`](../archive.lm2#L6208):**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW(input_ivAes input_data input_numBlocks)
```

Source: [Aes.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-52) · [LMX adapter: archive.lm2:6190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6190)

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

**Call shape [`AesCbc_Decode_HW_256`](../archive.lm2#L6216):**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW_256(input_ivAes input_data input_numBlocks)
```

Source: [Aes.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-55) · [LMX adapter: archive.lm2:6190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6190)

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

**Call shape [`AesCbc_Encode`](../archive.lm2#L6224):**

```lm2
archive\lzma_sdk\AesCbc_Encode(input_ivAes input_data input_numBlocks)
```

Source: [Aes.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-47) · [LMX adapter: archive.lm2:6190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6190)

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

**Call shape [`AesCbc_Encode_HW`](../archive.lm2#L6232):**

```lm2
archive\lzma_sdk\AesCbc_Encode_HW(input_ivAes input_data input_numBlocks)
```

Source: [Aes.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-51) · [LMX adapter: archive.lm2:6190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2676b74105034e19"></a>
## `AesCbc_Init`

ivAes - 16-byte aligned pointer to iv+keyMode+roundKeys sequence: UInt32[AES_NUM_IVMRK_WORDS]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ivAes` | `@UInt32` | 16-byte aligned pointer to iv+keyMode+roundKeys sequence: UInt32[AES_NUM_IVMRK_WORDS] |
| `iv` | `const: @Byte` | Input 16-byte initialization vector copied into the AES working state. † |

```c
void AesCbc_Init ( UInt32 * ivAes , const Byte * iv )
```

**Native result:** `void`.

**Call shape [`AesCbc_Init`](../archive.lm2#L6268):**

```lm2
archive\lzma_sdk\AesCbc_Init(input_ivAes input_iv)
```

Source: [Aes.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-27) · [LMX adapter: archive.lm2:6261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6261) · [Aes.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-28) · [LMX adapter: archive.lm2:6261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6261)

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

**Call shape [`AesCtr_Code`](../archive.lm2#L6240):**

```lm2
archive\lzma_sdk\AesCtr_Code(input_ivAes input_data input_numBlocks)
```

Source: [Aes.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-49) · [LMX adapter: archive.lm2:6190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6190)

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

**Call shape [`AesCtr_Code_HW`](../archive.lm2#L6248):**

```lm2
archive\lzma_sdk\AesCtr_Code_HW(input_ivAes input_data input_numBlocks)
```

Source: [Aes.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-53) · [LMX adapter: archive.lm2:6190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6190)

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

**Call shape [`AesCtr_Code_HW_256`](../archive.lm2#L6256):**

```lm2
archive\lzma_sdk\AesCtr_Code_HW_256(input_ivAes input_data input_numBlocks)
```

Source: [Aes.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-56) · [LMX adapter: archive.lm2:6190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fc7b57454c26dcce"></a>
## `AesGenTables`

Call AesGenTables one time before other AES functions

### Arguments

No arguments.

**LMX result type:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void AesGenTables ( void )
```

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape [`AesGenTables`](../archive.lm2#L6610):**

```lm2
archive\lzma_sdk\AesGenTables()
```

<a id="worked-capi_fc7b57454c26dcce"></a>
**LMX example · `AesGenTables`**

Count calls to `AesGenTables` while processing the next item.

```lm2
if: hasItem
    archive\lzma_sdk\AesGenTables()
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

Source: [Aes.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-13) · [LMX adapter: archive.lm2:6604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6604) · [Aes.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-14) · [LMX adapter: archive.lm2:6604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6604)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7892b6e326a9b602"></a>
## `Aes_SetKey_Dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aes` | `@UInt32` | 16-byte-aligned output storage for the key mode and expanded AES round keys. † |
| `key` | `const: @Byte` | Input AES key bytes, with keySize selecting a 16-, 24- or 32-byte key. † |
| `keySize` | `uint` | Length or extent of the data referenced by `key`. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL Aes_SetKey_Dec ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`Aes_SetKey_Dec`](../archive.lm2#L6282):**

```lm2
archive\lzma_sdk\Aes_SetKey_Dec(input_aes input_key input_keySize)
```

Source: [Aes.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-25) · [LMX adapter: archive.lm2:6273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6273)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d846925604349a1c"></a>
## `Aes_SetKey_Enc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aes` | `@UInt32` | 16-byte-aligned output storage for the key mode and expanded AES round keys. † |
| `key` | `const: @Byte` | Input AES key bytes, with keySize selecting a 16-, 24- or 32-byte key. † |
| `keySize` | `uint` | Length or extent of the data referenced by `key`. † |

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL Aes_SetKey_Enc ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`Aes_SetKey_Enc`](../archive.lm2#L6289):**

```lm2
archive\lzma_sdk\Aes_SetKey_Enc(input_aes input_key input_keySize)
```

Source: [Aes.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-24) · [LMX adapter: archive.lm2:6273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6273)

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

**Call shape [`AlignOffsetAlloc_CreateVTable`](../archive.lm2#L6721):**

```lm2
archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(input_p)
```

Source: [Alloc.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-71) · [LMX adapter: archive.lm2:6716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6716) · [Alloc.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-69) · [LMX adapter: archive.lm2:6716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6716)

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

**Call shape [`AutoResetEvent_Create`](../archive.lm2#L5137):**

```lm2
archive\lzma_sdk\AutoResetEvent_Create(input_p input_signaled)
```

Source: [Threads.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-173) · [LMX adapter: archive.lm2:5130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5130)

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

**Call shape [`AutoResetEvent_CreateNotSignaled`](../archive.lm2#L6731):**

```lm2
archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(input_p)
```

Source: [Threads.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-174) · [LMX adapter: archive.lm2:6726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6726)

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

**Call shape [`AutoResetEvent_OptCreate_And_Reset`](../archive.lm2#L6736):**

```lm2
archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(input_p)
```

Source: [Threads.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-256) · [LMX adapter: archive.lm2:6726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6726)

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

**Call shape [`Bcj2Dec_Decode`](../archive.lm2#L6748):**

```lm2
archive\lzma_sdk\Bcj2Dec_Decode(input_p)
```

<a id="worked-capi_a7fbb0305abbd0f6"></a>
**LMX example · `Bcj2Dec_Decode`**

Collect the inputs of `Bcj2Dec_Decode` in one method description.

```lm2
ReadBcj2DecDecode:
    p :@archive\lzma_sdk\CBcj2Dec
    return: archive\lzma_sdk\SRes
    run:
        return: archive\lzma_sdk\Bcj2Dec_Decode(p)
```

Calling `run` yields a `SRes` value that another method of the same input type can receive.

**C implementation:** [Bcj2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-28)

Source: [Bcj2.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-117) · [LMX adapter: archive.lm2:6741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6741) · [Bcj2.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-122) · [LMX adapter: archive.lm2:6741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6741) · [Bcj2.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-107) · [LMX adapter: archive.lm2:6741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6741)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3e211903061412d0"></a>
## `Bcj2Dec_Init`

Note: Bcj2Dec_Init() sets (CBcj2Dec::ip = 0) if (ip != 0) property is required, the caller must set CBcj2Dec::ip after Bcj2Dec_Init()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBcj2Dec` | BCJ2 x86 decoder state containing four input streams, output bounds, instruction address and range-decoding probabilities. † |

```c
void Bcj2Dec_Init ( CBcj2Dec * p )
```

**Native result:** `void`.

**Call shape [`Bcj2Dec_Init`](../archive.lm2#L6759):**

```lm2
archive\lzma_sdk\Bcj2Dec_Init(input_p)
```

<details>
<summary>Details from the library documentation</summary>

UInt32 bcj2_stats[256 + 2][2];

</details>

**C implementation:** [Bcj2.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-16)

Source: [Bcj2.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-14) · [Bcj2.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-110) · [LMX adapter: archive.lm2:6752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6752) · [Bcj2.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-114) · [LMX adapter: archive.lm2:6752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6752) · [Bcj2.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-107) · [LMX adapter: archive.lm2:6752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6752)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8059e7128a56d11b"></a>
## `Bcj2Enc_Encode`

at exit: p->State < BCJ2_NUM_STREAMS : we need more buffer space for output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : after fully encoded stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBcj2Enc` | BCJ2 x86 encoder state containing source/output stream positions, branch-conversion state and range-coder probabilities. † |

```c
void Bcj2Enc_Encode ( CBcj2Enc * p )
```

**Native result:** `void`.

**Call shape [`Bcj2Enc_Encode`](../archive.lm2#L6772):**

```lm2
archive\lzma_sdk\Bcj2Enc_Encode(input_p)
```

Source: [Bcj2.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-294) · [LMX adapter: archive.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6764) · [Bcj2.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-302) · [LMX adapter: archive.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6764) · [Bcj2.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-289) · [LMX adapter: archive.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6764)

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

**Call shape [`Bcj2Enc_Init`](../archive.lm2#L6778):**

```lm2
archive\lzma_sdk\Bcj2Enc_Init(input_p)
```

<a id="worked-capi_df1b693f0808e2ca"></a>
**LMX example · `Bcj2Enc_Init`**

Call `Bcj2Enc_Init` only after a settings change.

```lm2
if: settingsChanged
    archive\lzma_sdk\Bcj2Enc_Init(p)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

Source: [Bcj2.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-291) · [LMX adapter: archive.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6764) · [Bcj2.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-289) · [LMX adapter: archive.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6764)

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

**Call shape [`BigAlloc`](../archive.lm2#L7499):**

```lm2
archive\lzma_sdk\BigAlloc(input_size)
```

Source: [Alloc.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-53) · [LMX adapter: archive.lm2:7494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7494)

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

**Call shape [`BigFree`](../archive.lm2#L6675):**

```lm2
archive\lzma_sdk\BigFree(input_address)
```

Source: [Alloc.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-54) · [LMX adapter: archive.lm2:6671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6671)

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

**Call shape [`Bt3Zip_MatchFinder_GetMatches`](../archive.lm2#L5527):**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(input_p input_distances)
```

Source: [LzFind.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-150) · [LMX adapter: archive.lm2:5519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5519)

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

**Call shape [`Bt3Zip_MatchFinder_Skip`](../archive.lm2#L5478):**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(input_p input_num)
```

Source: [LzFind.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-153) · [LMX adapter: archive.lm2:5472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5472)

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

**Call shape [`Buf_Create`](../archive.lm2#L5162):**

```lm2
archive\lzma_sdk\Buf_Create(input_p input_size input_alloc)
```

**C implementation:** [7zBuf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-14)

Source: [7zBuf.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-18) · [LMX adapter: archive.lm2:5153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5153) · [7zBuf.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-15) · [LMX adapter: archive.lm2:5153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5153)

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

**Call shape [`Buf_Free`](../archive.lm2#L5148):**

```lm2
archive\lzma_sdk\Buf_Free(input_p input_alloc)
```

**C implementation:** [7zBuf.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-31)

Source: [7zBuf.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-19) · [LMX adapter: archive.lm2:5142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5142) · [7zBuf.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-15) · [LMX adapter: archive.lm2:5142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5142)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_63c5cf29c35b6006"></a>
## `Buf_Init`

7zBuf.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CBuf` | Buffer descriptor containing its byte-data pointer and allocated size. † |

```c
void Buf_Init ( CBuf * p )
```

**Native result:** `void`.

**Call shape [`Buf_Init`](../archive.lm2#L6788):**

```lm2
archive\lzma_sdk\Buf_Init(input_p)
```

**C implementation:** [7zBuf.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-8)

Source: [7zBuf.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-1) · [7zBuf.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-17) · [LMX adapter: archive.lm2:6783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6783) · [7zBuf.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-15) · [LMX adapter: archive.lm2:6783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6783)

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

**Call shape [`CPU_IsSupported_AES`](../archive.lm2#L6512):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AES()
```

**C implementation — source variants:** [CpuArch.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-459) · [CpuArch.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-855)

Source: [CpuArch.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-679) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_52cfaa9f009e8a94"></a>
## `CPU_IsSupported_AVX`

#define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AVX ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_AVX`](../archive.lm2#L6520):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX()
```

**C implementation:** [CpuArch.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-646)

Source: [CpuArch.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-638) · [CpuArch.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-680) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_AVX2`](../archive.lm2#L6525):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX2()
```

**C implementation:** [CpuArch.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-706)

Source: [CpuArch.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-681) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_AVX512F_AVX512VL`](../archive.lm2#L6530):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
```

**C implementation:** [CpuArch.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-722)

Source: [CpuArch.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-682) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_CMOV`](../archive.lm2#L6535):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CMOV()
```

**C implementation:** [CpuArch.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-421)

Source: [CpuArch.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-684) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_CRC32`](../archive.lm2#L6540):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRC32()
```

**C implementation — source variants:** [CpuArch.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-787) · [CpuArch.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-825)

Source: [CpuArch.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-695) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_CRYPTO`](../archive.lm2#L6545):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRYPTO()
```

**C implementation:** [CpuArch.c:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-788)

Source: [CpuArch.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-699) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_NEON`](../archive.lm2#L6550):**

```lm2
archive\lzma_sdk\CPU_IsSupported_NEON()
```

**C implementation — source variants:** [CpuArch.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-789) · [CpuArch.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-830) · [CpuArch.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-904) · [CpuArch.c:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-920)

Source: [CpuArch.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-696) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_PageGB`](../archive.lm2#L6555):**

```lm2
archive\lzma_sdk\CPU_IsSupported_PageGB()
```

**C implementation:** [CpuArch.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-767)

Source: [CpuArch.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-691) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_SHA`](../archive.lm2#L6560):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA()
```

**C implementation:** [CpuArch.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-474)

Source: [CpuArch.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-689) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4a61c69e3932e676"></a>
## `CPU_IsSupported_SHA1`

BoolInt CPU_IsSupported_SHA3(void) { return z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

### Arguments

No arguments.

**LMX result type:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA1 ( void )
```

**Native result:** `BoolInt`.

**Call shape [`CPU_IsSupported_SHA1`](../archive.lm2#L6566):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA1()
```

**C implementation:** [CpuArch.c:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-853)

Source: [CpuArch.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-840) · [CpuArch.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-704) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_SHA2`](../archive.lm2#L6571):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA2()
```

**C implementation:** [CpuArch.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-854)

Source: [CpuArch.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-705) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_SHA512`](../archive.lm2#L6576):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA512()
```

**C implementation — source variants:** [CpuArch.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-488) · [CpuArch.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-835)

Source: [CpuArch.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-690) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_SSE`](../archive.lm2#L6581):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE()
```

**C implementation:** [CpuArch.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-429)

Source: [CpuArch.h:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-685) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_SSE2`](../archive.lm2#L6586):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE2()
```

**C implementation:** [CpuArch.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-438)

Source: [CpuArch.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-686) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_SSE41`](../archive.lm2#L6591):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE41()
```

**C implementation:** [CpuArch.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-469)

Source: [CpuArch.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-688) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_SSSE3`](../archive.lm2#L6596):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSSE3()
```

**C implementation:** [CpuArch.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-464)

Source: [CpuArch.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-687) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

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

**Call shape [`CPU_IsSupported_VAES_AVX2`](../archive.lm2#L6601):**

```lm2
archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
```

**C implementation:** [CpuArch.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-750)

Source: [CpuArch.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-683) · [LMX adapter: archive.lm2:6507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6507)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bdf8aa0eb25c6746"></a>
## `Crc64GenerateTable`

extern UInt64 g_Crc64Table[];

### Arguments

No arguments.

**LMX result type:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL Crc64GenerateTable ( void )
```

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape [`Crc64GenerateTable`](../archive.lm2#L6625):**

```lm2
archive\lzma_sdk\Crc64GenerateTable()
```

Source: [XzCrc64.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=en#line-13) · [LMX adapter: archive.lm2:6619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6619) · [XzCrc64.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=en#line-15) · [LMX adapter: archive.lm2:6619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6619)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d653177390a6a770"></a>
## `Crc64Update`

#define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `UInt64` | Running CRC accumulator to update with the supplied bytes. † |
| `data` | `const: @` | Input bytes included in the CRC calculation. † |
| `size` | `size_t` | Number of input bytes included in the CRC. † |

**LMX result type:** `UInt64_Z7_FASTCALL`.

```c
UInt64 Z7_FASTCALL Crc64Update ( UInt64 crc , const void * data , size_t size )
```

**Native result:** `UInt64 Z7_FASTCALL`.

**Call shape [`Crc64Update`](../archive.lm2#L4770):**

```lm2
archive\lzma_sdk\Crc64Update(input_crc input_data input_size)
```

Source: [XzCrc64.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=en#line-19) · [LMX adapter: archive.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4760) · [XzCrc64.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=en#line-21) · [LMX adapter: archive.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4760)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bbee104113a18a45"></a>
## `CrcCalc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input bytes included in the CRC calculation. † |
| `size` | `size_t` | Number of input bytes included in the CRC. † |

**LMX result type:** `UInt32_Z7_FASTCALL`.

```c
UInt32 Z7_FASTCALL CrcCalc ( const void * data , size_t size )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Call shape [`CrcCalc`](../archive.lm2#L4809):**

```lm2
archive\lzma_sdk\CrcCalc(input_data input_size)
```

**C implementation:** [7zCrc.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-298)

Source: [7zCrc.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-21) · [LMX adapter: archive.lm2:4802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4802)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_191acfa161c0b61d"></a>
## `CrcGenerateTable`

Call CrcGenerateTable one time before other CRC functions

### Arguments

No arguments.

**LMX result type:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL CrcGenerateTable ( void )
```

**Native result:** `void Z7_FASTCALL`.

**Call shape [`CrcGenerateTable`](../archive.lm2#L6666):**

```lm2
archive\lzma_sdk\CrcGenerateTable()
```

<a id="worked-capi_191acfa161c0b61d"></a>
**LMX example · `CrcGenerateTable`**

Count calls to `CrcGenerateTable` while processing the next item.

```lm2
if: hasItem
    archive\lzma_sdk\CrcGenerateTable()
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [7zCrc.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-308)

Source: [7zCrc.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-13) · [LMX adapter: archive.lm2:6660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6660) · [7zCrc.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-14) · [LMX adapter: archive.lm2:6660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6660)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ab260654a8551074"></a>
## `CrcUpdate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `UInt32` | Running CRC accumulator to update with the supplied bytes. † |
| `data` | `const: @` | Input bytes included in the CRC calculation. † |
| `size` | `size_t` | Number of input bytes included in the CRC. † |

**LMX result type:** `UInt32_Z7_FASTCALL`.

```c
UInt32 Z7_FASTCALL CrcUpdate ( UInt32 crc , const void * data , size_t size )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Call shape [`CrcUpdate`](../archive.lm2#L4729):**

```lm2
archive\lzma_sdk\CrcUpdate(input_crc input_data input_size)
```

Source: [7zCrc.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-20) · [LMX adapter: archive.lm2:4720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4720)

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

**Call shape [`CriticalSection_Delete`](../archive.lm2#L6797):**

```lm2
archive\lzma_sdk\CriticalSection_Delete(input_cs)
```

Source: [Threads.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-247) · [LMX adapter: archive.lm2:6793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6793)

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

**Call shape [`CriticalSection_Enter`](../archive.lm2#L6802):**

```lm2
archive\lzma_sdk\CriticalSection_Enter(input_cs)
```

Source: [Threads.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-248) · [LMX adapter: archive.lm2:6793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6793)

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

**Call shape [`CriticalSection_Init`](../archive.lm2#L6816):**

```lm2
archive\lzma_sdk\CriticalSection_Init(input_p)
```

Source: [Threads.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-187) · [LMX adapter: archive.lm2:6811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6811)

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

**Call shape [`CriticalSection_Leave`](../archive.lm2#L6807):**

```lm2
archive\lzma_sdk\CriticalSection_Leave(input_cs)
```

Source: [Threads.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-249) · [LMX adapter: archive.lm2:6793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6793)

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

**Call shape [`Delta_Decode`](../archive.lm2#L5116):**

```lm2
archive\lzma_sdk\Delta_Decode(input_state input_delta input_data input_size)
```

**C implementation:** [Delta.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-89)

Source: [Delta.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=en#line-15) · [LMX adapter: archive.lm2:5105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5105)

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

**Call shape [`Delta_Encode`](../archive.lm2#L5125):**

```lm2
archive\lzma_sdk\Delta_Encode(input_state input_delta input_data input_size)
```

**C implementation:** [Delta.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-16)

Source: [Delta.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=en#line-14) · [LMX adapter: archive.lm2:5105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5105)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

<a id="scenario-more_data_lzma_delta"></a>
**Prepare samples with a delta filter**

A delta filter replaces bytes with differences from earlier samples; repeated differences can then compress well. Use a distance of one byte for samples 10, 13, 16, 19.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"

LzmaDelta:
    return: int
    run:
        state :[256]uint8_t
        [4]uint8_t:
            samples := [10, 13, 16, 19]
            original := [10, 13, 16, 19]
        archive\Delta_Init(@state[0])
        archive\Delta_Encode(@state[0], 1, @samples[0], 4)
        Standard\assert(samples[0] = 10 && samples[1] = 3 && samples[2] = 3 && samples[3] = 3)
        archive\Delta_Init(@state[0])
        archive\Delta_Decode(@state[0], 1, @samples[0], 4)
        Standard\assert(Standard\memcmp(@samples[0], @original[0], 4) = 0)
        Standard\puts("delta: 10, 3, 3, 3; restored 4 samples")
        return: 0
```

The encoded sequence is 10, 3, 3, 3. Reset the state before decoding and verify exact recovery of the original four samples.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_lzma_delta.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_lzma_delta.lm3&lang=en&ref=main#line-1)


<a id="method-capi_a5ff9fe9acfe68f4"></a>
## `Delta_Init`

Delta.h -- Delta converter 2023-03-03 : Igor Pavlov : Public domain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@Byte` | Persistent 256-byte delta-filter history, initialized before processing and updated across blocks. † |

**LMX result type:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void Delta_Init ( Byte * state )
```

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape [`Delta_Init`](../archive.lm2#L6711):**

```lm2
archive\lzma_sdk\Delta_Init(input_state)
```

<details>
<summary>Details from the library documentation</summary>

Delta.c -- Delta converter
2021-02-09 : Igor Pavlov : Public domain

</details>

**C implementation:** [Delta.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-8)

Source: [Delta.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-1) · [Delta.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=en#line-1) · [LMX adapter: archive.lm2:6704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6704) · [Delta.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=en#line-13) · [LMX adapter: archive.lm2:6704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6704)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c48af674e304c716"></a>
## `DynBuf_Construct`

7zBuf2.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CDynBuf` | Growable byte buffer containing data storage, capacity and current write position. † |

```c
void DynBuf_Construct ( CDynBuf * p )
```

**Native result:** `void`.

**Call shape [`DynBuf_Construct`](../archive.lm2#L6826):**

```lm2
archive\lzma_sdk\DynBuf_Construct(input_p)
```

**C implementation:** [7zBuf2.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-10)

Source: [7zBuf2.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-1) · [7zBuf.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-28) · [LMX adapter: archive.lm2:6821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6821) · [7zBuf.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-26) · [LMX adapter: archive.lm2:6821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6821)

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

**Call shape [`DynBuf_Free`](../archive.lm2#L5173):**

```lm2
archive\lzma_sdk\DynBuf_Free(input_p input_alloc)
```

**C implementation:** [7zBuf2.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-46)

Source: [7zBuf.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-31) · [LMX adapter: archive.lm2:5167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5167) · [7zBuf.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-26) · [LMX adapter: archive.lm2:5167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5167)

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

**Call shape [`DynBuf_SeekToBeg`](../archive.lm2#L6831):**

```lm2
archive\lzma_sdk\DynBuf_SeekToBeg(input_p)
```

**C implementation:** [7zBuf2.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-17)

Source: [7zBuf.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-29) · [LMX adapter: archive.lm2:6821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6821) · [7zBuf.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-26) · [LMX adapter: archive.lm2:6821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6821)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_98a720ba8fdfaefb"></a>
## `DynBuf_Write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CDynBuf` | Growable byte buffer containing data storage, capacity and current write position. † |
| `buf` | `const: @Byte` | Source bytes appended at the dynamic buffer current position. † |
| `size` | `size_t` | Number of source bytes copied into the dynamic buffer. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `int`.

```c
int DynBuf_Write ( CDynBuf * p , const Byte * buf , size_t size , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Call shape [`DynBuf_Write`](../archive.lm2#L5189):**

```lm2
archive\lzma_sdk\DynBuf_Write(input_p input_buf input_size input_alloc)
```

**C implementation:** [7zBuf2.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-22)

Source: [7zBuf.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-30) · [LMX adapter: archive.lm2:5178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5178) · [7zBuf.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-26) · [LMX adapter: archive.lm2:5178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5178)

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

**Call shape [`Event_Close`](../archive.lm2#L6841):**

```lm2
archive\lzma_sdk\Event_Close(input_p)
```

Source: [Threads.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-218) · [LMX adapter: archive.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6836)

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

**Call shape [`Event_Reset`](../archive.lm2#L6846):**

```lm2
archive\lzma_sdk\Event_Reset(input_p)
```

Source: [Threads.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-170) · [LMX adapter: archive.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6836)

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

**Call shape [`Event_Set`](../archive.lm2#L6851):**

```lm2
archive\lzma_sdk\Event_Set(input_p)
```

Source: [Threads.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-169) · [LMX adapter: archive.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6836)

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

**Call shape [`Event_Wait`](../archive.lm2#L6856):**

```lm2
archive\lzma_sdk\Event_Wait(input_p)
```

Source: [Threads.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-217) · [LMX adapter: archive.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6836)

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

**Call shape [`FileInStream_CreateVTable`](../archive.lm2#L6866):**

```lm2
archive\lzma_sdk\FileInStream_CreateVTable(input_p)
```

**C implementation:** [7zFile.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-423)

Source: [7zFile.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-77) · [LMX adapter: archive.lm2:6861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6861) · [7zFile.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-75) · [LMX adapter: archive.lm2:6861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6861)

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

**Call shape [`FileOutStream_CreateVTable`](../archive.lm2#L6876):**

```lm2
archive\lzma_sdk\FileOutStream_CreateVTable(input_p)
```

**C implementation:** [7zFile.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-440)

Source: [7zFile.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-87) · [LMX adapter: archive.lm2:6871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6871) · [7zFile.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-85) · [LMX adapter: archive.lm2:6871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6871)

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

**Call shape [`FileSeqInStream_CreateVTable`](../archive.lm2#L6886):**

```lm2
archive\lzma_sdk\FileSeqInStream_CreateVTable(input_p)
```

**C implementation:** [7zFile.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-399)

Source: [7zFile.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-67) · [LMX adapter: archive.lm2:6881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6881) · [7zFile.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-65) · [LMX adapter: archive.lm2:6881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6881)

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

**Call shape [`File_Close`](../archive.lm2#L7272):**

```lm2
archive\lzma_sdk\File_Close(input_p)
```

**C implementation:** [7zFile.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-115)

Source: [7zFile.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-46) · [LMX adapter: archive.lm2:7267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7267)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cef4c69fcb86a3ed"></a>
## `File_Construct`

ReadFile and WriteFile functions in Windows have BUG: If you Read or Write 64MB or more (probably min_failure_size = 64MB - 32KB + 1) from/to Network file, it returns ERROR_NO_SYSTEM_RESOURCES (Insufficient system resources exist to complete the requested service). Probably in some version of Windows there are problems with other sizes: for 32 MB (maybe also for 16 MB). And message can be "Network connection was lost"

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |

```c
void File_Construct ( CSzFile * p )
```

**Native result:** `void`.

**Call shape [`File_Construct`](../archive.lm2#L7284):**

```lm2
archive\lzma_sdk\File_Construct(input_p)
```

**C implementation:** [7zFile.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-40)

Source: [7zFile.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-26) · [7zFile.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-37) · [LMX adapter: archive.lm2:7276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7276)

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

**Call shape [`File_GetLength`](../archive.lm2#L5806):**

```lm2
archive\lzma_sdk\File_GetLength(input_p input_length)
```

<a id="worked-capi_1c281f14de85fefe"></a>
**LMX example · `File_GetLength`**

Collect the inputs of `File_GetLength` in one method description.

```lm2
ReadFileGetLength:
    p :@archive\lzma_sdk\CSzFile
    length :@archive\lzma_sdk\UInt64
    return: archive\lzma_sdk\WRes
    run:
        return: archive\lzma_sdk\File_GetLength(p length)
```

Calling `run` yields a `WRes` value that another method of the same input type can receive.

**C implementation:** [7zFile.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-344)

Source: [7zFile.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-55) · [LMX adapter: archive.lm2:5799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5799)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_88b7ec68c55a7bc7"></a>
## `File_Read`

reads max(*size, remain file's size) bytes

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

**Native result:** `WRes`.

**Call shape [`File_Read`](../archive.lm2#L5821):**

```lm2
archive\lzma_sdk\File_Read(input_p input_data input_size)
```

**C implementation:** [7zFile.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-155)

Source: [7zFile.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-48) · [LMX adapter: archive.lm2:5811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5811) · [7zFile.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-49) · [LMX adapter: archive.lm2:5811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5811)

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

**Call shape [`File_Seek`](../archive.lm2#L5794):**

```lm2
archive\lzma_sdk\File_Seek(input_p input_pos input_origin)
```

**C implementation:** [7zFile.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-283)

Source: [7zFile.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-54) · [LMX adapter: archive.lm2:5785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5785)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2ac31661116890ca"></a>
## `File_Write`

writes *size bytes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `data` | `const: @` | Source bytes to write to the file. † |
| `size` | `@size_t` | Requested byte count on entry; receives the number of bytes actually written. † |

**LMX result type:** `WRes`.

```c
WRes File_Write ( CSzFile * p , const void * data , size_t * size )
```

**Native result:** `WRes`.

**Call shape [`File_Write`](../archive.lm2#L5780):**

```lm2
archive\lzma_sdk\File_Write(input_p input_data input_size)
```

**C implementation:** [7zFile.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-221)

Source: [7zFile.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-51) · [LMX adapter: archive.lm2:5770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5770) · [7zFile.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-52) · [LMX adapter: archive.lm2:5770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5770)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_76e59a883c275a6a"></a>
## `GetMatchesSpec1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lenLimit` | `UInt32` | Maximum number of bytes to compare for a candidate match. † |
| `curMatch` | `UInt32` | History position of the candidate from which the match-tree search starts. † |
| `pos` | `UInt32` | Logical current input position used to compute backward distances. † |
| `buffer` | `const: @Byte` | Pointer to the current input bytes compared with prior history positions. † |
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

**Call shape [`GetMatchesSpec1`](../archive.lm2#L4703):**

```lm2
archive\lzma_sdk\GetMatchesSpec1(input_lenLimit input_curMatch input_pos input_buffer input_son input__cyclicBufferPos input__cyclicBufferSize input__cutValue input_distances input_maxLen)
```

Source: [LzFind.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-117) · [LMX adapter: archive.lm2:4682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4682)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_231a075e47eb45ea"></a>
## `HandlePtr_Close`

#pragma message(" ==== _GNU_SOURCE set") we need _GNU_SOURCE for cpu_set_t, if we compile for MUSL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `@HANDLE` | Address of the operating-system handle to close and update. † |

**LMX result type:** `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER_Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER_EXTERN_C_BEGIN_WRes`.

```c
Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes HandlePtr_Close ( HANDLE * h )
```

**Native result:** `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes`.

**Call shape [`HandlePtr_Close`](../archive.lm2#L7400):**

```lm2
archive\lzma_sdk\HandlePtr_Close(input_h)
```

Source: [Threads.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-21) · [LMX adapter: archive.lm2:7394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7394) · [Threads.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-41) · [LMX adapter: archive.lm2:7394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7394)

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

**Call shape [`Handle_WaitObject`](../archive.lm2#L4186):**

```lm2
archive\lzma_sdk\Handle_WaitObject(input_h)
```

Source: [Threads.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-42) · [LMX adapter: archive.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4181)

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

**Call shape [`Hc3Zip_MatchFinder_GetMatches`](../archive.lm2#L5534):**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(input_p input_distances)
```

Source: [LzFind.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-151) · [LMX adapter: archive.lm2:5519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5519)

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

**Call shape [`Hc3Zip_MatchFinder_Skip`](../archive.lm2#L5484):**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(input_p input_num)
```

Source: [LzFind.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-154) · [LMX adapter: archive.lm2:5472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c92c38cdfc7401b4"></a>
## `HeapSort`

Sort.h -- Sort functions : Igor Pavlov : Public domain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@UInt32` | Array of unsigned 32-bit values sorted in place. † |
| `size` | `size_t` | Number of 32-bit array elements to sort. † |

**LMX result type:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL HeapSort ( UInt32 * p , size_t size )
```

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape [`HeapSort`](../archive.lm2#L6312):**

```lm2
archive\lzma_sdk\HeapSort(input_p input_size)
```

Source: [Sort.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSort.h&lang=en#line-1) · [LMX adapter: archive.lm2:6304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6304) · [Sort.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSort.h&lang=en#line-11) · [LMX adapter: archive.lm2:6304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6304)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9230b9fb3288f6ac"></a>
## `InFile_Open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `name` | `const: @char` | Filesystem path opened for input or output; the W variant takes a wide-character path. † |

**LMX result type:** `WRes`.

```c
WRes InFile_Open ( CSzFile * p , const char * name )
```

**Native result:** `WRes`.

**Call shape [`InFile_Open`](../archive.lm2#L5759):**

```lm2
archive\lzma_sdk\InFile_Open(input_p input_name)
```

**C implementation:** [7zFile.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-86)

Source: [7zFile.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-39) · [LMX adapter: archive.lm2:5752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5752)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b9e19c1fd3036a0a"></a>
## `InFile_OpenW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `name` | `const: @WCHAR` | Filesystem path opened for input or output; the W variant takes a wide-character path. † |

**LMX result type:** `WRes`.

```c
WRes InFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Native result:** `WRes`.

**Call shape [`InFile_OpenW`](../archive.lm2#L5833):**

```lm2
archive\lzma_sdk\InFile_OpenW(input_p input_name)
```

**C implementation:** [7zFile.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-111)

Source: [7zFile.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-43) · [LMX adapter: archive.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5826)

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

**Call shape [`InterlockedDecrement`](../archive.lm2#L7410):**

```lm2
archive\lzma_sdk\InterlockedDecrement(input_addend)
```

Source: [Threads.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-252) · [LMX adapter: archive.lm2:7405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7405)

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

**Call shape [`InterlockedIncrement`](../archive.lm2#L7415):**

```lm2
archive\lzma_sdk\InterlockedIncrement(input_addend)
```

Source: [Threads.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-251) · [LMX adapter: archive.lm2:7405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7405)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0c8db74485af222b"></a>
## `LoadSecurityDlls`

### Arguments

No arguments.

```c
void LoadSecurityDlls ( void )
```

**Native result:** `void`.

**Call shape [`LoadSecurityDlls`](../archive.lm2#L6640):**

```lm2
archive\lzma_sdk\LoadSecurityDlls()
```

Source: [DllSecur.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=en#line-14) · [LMX adapter: archive.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6636)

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

**Call shape [`LookInStream_LookRead`](../archive.lm2#L4558):**

```lm2
archive\lzma_sdk\LookInStream_LookRead(input_stream input_buf input_size)
```

**C implementation:** [7zStream.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-67)

Source: [7zTypes.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-402) · [LMX adapter: archive.lm2:4548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4548)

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

**Call shape [`LookInStream_Read`](../archive.lm2#L4572):**

```lm2
archive\lzma_sdk\LookInStream_Read(input_stream input_buf input_size)
```

**C implementation:** [7zStream.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-91)

Source: [7zTypes.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-407) · [LMX adapter: archive.lm2:4563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4563)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_56f634c61f74c9bb"></a>
## `LookInStream_Read2`

reads via ILookInStream::Read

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

**Native result:** `SRes`.

**Call shape [`LookInStream_Read2`](../archive.lm2#L4589):**

```lm2
archive\lzma_sdk\LookInStream_Read2(input_stream input_buf input_size input_errorType)
```

**C implementation:** [7zStream.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-77)

Source: [7zTypes.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-405) · [LMX adapter: archive.lm2:4577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4577) · [7zTypes.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-406) · [LMX adapter: archive.lm2:4577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4577)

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

**Call shape [`LookInStream_SeekTo`](../archive.lm2#L4543):**

```lm2
archive\lzma_sdk\LookInStream_SeekTo(input_stream input_offset)
```

**C implementation:** [7zStream.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-61)

Source: [7zTypes.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-403) · [LMX adapter: archive.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4536)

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

**Call shape [`LookToRead2_CreateVTable`](../archive.lm2#L5201):**

```lm2
archive\lzma_sdk\LookToRead2_CreateVTable(input_p input_lookahead)
```

**C implementation:** [7zStream.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-167)

Source: [7zTypes.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-423) · [LMX adapter: archive.lm2:5194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5194) · [7zTypes.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-421) · [LMX adapter: archive.lm2:5194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5194)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_83e70464d4cc3ad9"></a>
## `LzFindPrepare`

### Arguments

No arguments.

```c
void LzFindPrepare ( void )
```

**Native result:** `void`.

**Call shape [`LzFindPrepare`](../archive.lm2#L6645):**

```lm2
archive\lzma_sdk\LzFindPrepare()
```

Source: [LzFind.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-156) · [LMX adapter: archive.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6636)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2564707aa1fc50d4"></a>
## `Lzma2DecMtProps_Init`

init to single-thread mode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2DecMtProps` | LZMA2 decoder settings for single-thread buffer sizes and optional parallel thread/block limits. † |

```c
void Lzma2DecMtProps_Init ( CLzma2DecMtProps * p )
```

**Native result:** `void`.

**Call shape [`Lzma2DecMtProps_Init`](../archive.lm2#L6906):**

```lm2
archive\lzma_sdk\Lzma2DecMtProps_Init(input_p)
```

Source: [Lzma2DecMt.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-24) · [LMX adapter: archive.lm2:6900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6900) · [Lzma2DecMt.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-25) · [LMX adapter: archive.lm2:6900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6900) · [Lzma2DecMt.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-22) · [LMX adapter: archive.lm2:6900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6900)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_74f1966981851baf"></a>
## `Lzma2DecMt_Create`

Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocMid` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `CLzma2DecMtHandle`.

```c
CLzma2DecMtHandle Lzma2DecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

**Native result:** `CLzma2DecMtHandle`.

**Call shape [`Lzma2DecMt_Create`](../archive.lm2#L4230):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Create(input_alloc input_allocMid)
```

Source: [Lzma2DecMt.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-43) · [LMX adapter: archive.lm2:4223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4223) · [Lzma2DecMt.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-45) · [LMX adapter: archive.lm2:4223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4223)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_69d76e2ac2570be0"></a>
## `Lzma2DecMt_Decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Handle of the LZMA2 decoder that coordinates streaming input, block decoding and optional worker threads. † |
| `prop` | `Byte` | Encoded LZMA2 dictionary-size property byte. † |
| `props` | `const: @CLzma2DecMtProps` | LZMA2 decoder settings for single-thread buffer sizes and optional parallel thread/block limits. † |
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |
| `outDataSize` | `const: @UInt64` | NULL means undefined |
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

**Call shape [`Lzma2DecMt_Decode`](../archive.lm2#L4280):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Decode(input_p input_prop input_props input_outStream input_outDataSize input_finishMode input_inStream input_inProcessed input_isMT input_progress)
```

Source: [Lzma2DecMt.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-48) · [LMX adapter: archive.lm2:4255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4255) · [Lzma2DecMt.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-53) · [LMX adapter: archive.lm2:4255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4255) · [Lzma2DecMt.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-60) · [LMX adapter: archive.lm2:4255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4255) · [Lzma2DecMt.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-52) · [LMX adapter: archive.lm2:4255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4255) · [Lzma2DecMt.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-22) · [LMX adapter: archive.lm2:4255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4255)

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

**Call shape [`Lzma2DecMt_Destroy`](../archive.lm2#L4120):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Destroy(input_p)
```

Source: [Lzma2DecMt.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-46) · [LMX adapter: archive.lm2:4115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4115)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c7421b40f79c0dbc"></a>
## `Lzma2DecMt_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Handle of the LZMA2 decoder that coordinates streaming input, block decoding and optional worker threads. † |
| `prop` | `Byte` | Encoded LZMA2 dictionary-size property byte. † |
| `props` | `const: @CLzma2DecMtProps` | LZMA2 decoder settings for single-thread buffer sizes and optional parallel thread/block limits. † |
| `outDataSize` | `const: @UInt64` | Optional expected uncompressed size; NULL leaves the output size unspecified. † |
| `finishMode` | `int` | Zero allows partial output; one requires the LZMA2 stream to finish. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2DecMt_Init ( CLzma2DecMtHandle pp , Byte prop , const CLzma2DecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream )
```

**Native result:** `SRes`.

**Call shape [`Lzma2DecMt_Init`](../archive.lm2#L4302):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Init(input_pp input_prop input_props input_outDataSize input_finishMode input_inStream)
```

Source: [Lzma2DecMt.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-68) · [LMX adapter: archive.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4285) · [Lzma2DecMt.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-22) · [LMX adapter: archive.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4285)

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

**Call shape [`Lzma2DecMt_Read`](../archive.lm2#L4320):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Read(input_pp input_data input_outSize input_inStreamProcessed)
```

Source: [Lzma2DecMt.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-74) · [LMX adapter: archive.lm2:4307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4307)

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

**Call shape [`Lzma2Dec_Allocate`](../archive.lm2#L5215):**

```lm2
archive\lzma_sdk\Lzma2Dec_Allocate(input_p input_prop input_alloc)
```

**C implementation:** [Lzma2Dec.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-78)

Source: [Lzma2Dec.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-31) · [LMX adapter: archive.lm2:5206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5206)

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

**Call shape [`Lzma2Dec_AllocateProbs`](../archive.lm2#L5222):**

```lm2
archive\lzma_sdk\Lzma2Dec_AllocateProbs(input_p input_prop input_alloc)
```

**C implementation:** [Lzma2Dec.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-71)

Source: [Lzma2Dec.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-30) · [LMX adapter: archive.lm2:5206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5206)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ad8be639ead7ed24"></a>
## `Lzma2Dec_DecodeToBuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ELzmaFinishMode` | Whether decoding may stop at the output limit or must also reach the stream end marker. † |
| `status` | `@ELzmaStatus` | Output decoding status distinguishing end-marker completion, incomplete stream and need for more input. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Dec_DecodeToBuf ( CLzma2Dec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

**Native result:** `SRes`.

**Call shape [`Lzma2Dec_DecodeToBuf`](../archive.lm2#L5290):**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

**C implementation:** [Lzma2Dec.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-430)

Source: [Lzma2Dec.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-52) · [LMX adapter: archive.lm2:5271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5271)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_33284b84197f5bcf"></a>
## `Lzma2Dec_DecodeToDic`

finishMode: It has meaning only if the decoding reaches output limit (*destLen or dicLimit). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |
| `dicLimit` | `SizeT` | Exclusive output limit within the decoder dictionary buffer. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (*destLen or dicLimit). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding |
| `status` | `@ELzmaStatus` | LZMA_STATUS_FINISHED_WITH_MARK LZMA_STATUS_NOT_FINISHED LZMA_STATUS_NEEDS_MORE_INPUT |

**LMX result type:** `SRes`.

```c
SRes Lzma2Dec_DecodeToDic ( CLzma2Dec * p , SizeT dicLimit , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

**Result:** SZ_OK
status:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
LZMA_STATUS_NEEDS_MORE_INPUT
SZ_ERROR_DATA - Data error

**Call shape [`Lzma2Dec_DecodeToDic`](../archive.lm2#L5247):**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
```

**C implementation:** [Lzma2Dec.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-178)

Source: [Lzma2Dec.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-34) · [LMX adapter: archive.lm2:5227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5227) · [Lzma2Dec.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-49) · [LMX adapter: archive.lm2:5227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5227) · [Lzma2Dec.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-35) · [LMX adapter: archive.lm2:5227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5227) · [Lzma2Dec.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-42) · [LMX adapter: archive.lm2:5227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5227)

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

**Call shape [`Lzma2Dec_Init`](../archive.lm2#L6895):**

```lm2
archive\lzma_sdk\Lzma2Dec_Init(input_p)
```

**C implementation:** [Lzma2Dec.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-85)

Source: [Lzma2Dec.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-32) · [LMX adapter: archive.lm2:6891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6891)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_af80a79fc8a3bcc2"></a>
## `Lzma2Dec_Parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzma2Dec` | LZMA decompression state. † |
| `outSize` | `SizeT` | output size |
| `src` | `const: @Byte` | Input LZMA2 packet bytes inspected by the structural parser. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `checkFinishBlock` | `int` | set (checkFinishBlock = 1), if it must read full input data, if decoder.dicPos reaches blockMax position. |

**LMX result type:** `ELzma2ParseStatus`.

```c
ELzma2ParseStatus Lzma2Dec_Parse ( CLzma2Dec * p , SizeT outSize , const Byte * src , SizeT * srcLen , int checkFinishBlock )
```

**Native result:** `ELzma2ParseStatus`.

**Call shape [`Lzma2Dec_Parse`](../archive.lm2#L5266):**

```lm2
archive\lzma_sdk\Lzma2Dec_Parse(input_p input_outSize input_src input_srcLen input_checkFinishBlock)
```

**C implementation:** [Lzma2Dec.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-309)

Source: [Lzma2Dec.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-79) · [LMX adapter: archive.lm2:5252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5252) · [Lzma2Dec.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-82) · [LMX adapter: archive.lm2:5252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5252) · [Lzma2Dec.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-80) · [LMX adapter: archive.lm2:5252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5252)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b8abfc8ac2ef4898"></a>
## `Lzma2Decode`

finishMode: It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `prop` | `Byte` | Encoded LZMA2 dictionary-size property byte. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding |
| `status` | `@ELzmaStatus` | LZMA_STATUS_FINISHED_WITH_MARK LZMA_STATUS_NOT_FINISHED |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , Byte prop , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )
```

**Result:** SZ_OK
status:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
SZ_ERROR_DATA - Data error
SZ_ERROR_MEM  - Memory allocation error
SZ_ERROR_UNSUPPORTED - Unsupported properties
SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).

**Call shape [`Lzma2Decode`](../archive.lm2#L5045):**

```lm2
archive\lzma_sdk\Lzma2Decode(input_dest input_destLen input_src input_srcLen input_prop input_finishMode input_status input_alloc)
```

**C implementation:** [Lzma2Dec.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-471)

Source: [Lzma2Dec.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-99) · [LMX adapter: archive.lm2:5020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5020) · [Lzma2Dec.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-116) · [LMX adapter: archive.lm2:5020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5020) · [Lzma2Dec.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-100) · [LMX adapter: archive.lm2:5020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5020) · [Lzma2Dec.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-107) · [LMX adapter: archive.lm2:5020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5020)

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

**Call shape [`Lzma2EncProps_Init`](../archive.lm2#L6916):**

```lm2
archive\lzma_sdk\Lzma2EncProps_Init(input_p)
```

Source: [Lzma2Enc.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-24) · [LMX adapter: archive.lm2:6911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6911) · [Lzma2Enc.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-22) · [LMX adapter: archive.lm2:6911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6911)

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

**Call shape [`Lzma2EncProps_Normalize`](../archive.lm2#L6922):**

```lm2
archive\lzma_sdk\Lzma2EncProps_Normalize(input_p)
```

Source: [Lzma2Enc.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-25) · [LMX adapter: archive.lm2:6911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6911) · [Lzma2Enc.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-22) · [LMX adapter: archive.lm2:6911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6911)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_756b24afadc650b9"></a>
## `Lzma2Enc_Create`

Z7_DECLARE_HANDLE(CLzma2EncHandle)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocBig` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `CLzma2EncHandle`.

```c
CLzma2EncHandle Lzma2Enc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `CLzma2EncHandle`.

**Call shape [`Lzma2Enc_Create`](../archive.lm2#L4208):**

```lm2
archive\lzma_sdk\Lzma2Enc_Create(input_alloc input_allocBig)
```

Source: [Lzma2Enc.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-42) · [LMX adapter: archive.lm2:4201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4201) · [Lzma2Enc.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-44) · [LMX adapter: archive.lm2:4201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4201)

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

**Call shape [`Lzma2Enc_Destroy`](../archive.lm2#L4138):**

```lm2
archive\lzma_sdk\Lzma2Enc_Destroy(input_p)
```

Source: [Lzma2Enc.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-45) · [LMX adapter: archive.lm2:4134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4134)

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
| `inData` | `const: @Byte` | Uncompressed source memory used by the memory-input interface. † |
| `inDataSize` | `size_t` | Length or extent of the data referenced by `inData`. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Enc_Encode2 ( CLzma2EncHandle p , ISeqOutStreamPtr outStream , Byte * outBuf , size_t * outBufSize , ISeqInStreamPtr inStream , const Byte * inData , size_t inDataSize , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape [`Lzma2Enc_Encode2`](../archive.lm2#L4344):**

```lm2
archive\lzma_sdk\Lzma2Enc_Encode2(input_p input_outStream input_outBuf input_outBufSize input_inStream input_inData input_inDataSize input_progress)
```

Source: [Lzma2Enc.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-49) · [LMX adapter: archive.lm2:4325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4325)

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

**Call shape [`Lzma2Enc_SetDataSize`](../archive.lm2#L4355):**

```lm2
archive\lzma_sdk\Lzma2Enc_SetDataSize(input_p input_expectedDataSiize)
```

Source: [Lzma2Enc.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-47) · [LMX adapter: archive.lm2:4349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4349)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ca29934f029a232d"></a>
## `Lzma2Enc_SetProps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzma2EncHandle` | LZMA compression encoder state. † |
| `props` | `const: @CLzma2EncProps` | LZMA2 settings combining the LZMA model properties, block size and block/total thread counts. † |

**LMX result type:** `SRes`.

```c
SRes Lzma2Enc_SetProps ( CLzma2EncHandle p , const CLzma2EncProps * props )
```

**Native result:** `SRes`.

**Call shape [`Lzma2Enc_SetProps`](../archive.lm2#L4368):**

```lm2
archive\lzma_sdk\Lzma2Enc_SetProps(input_p input_props)
```

Source: [Lzma2Enc.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-46) · [LMX adapter: archive.lm2:4360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4360) · [Lzma2Enc.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-22) · [LMX adapter: archive.lm2:4360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4360)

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

**Call shape [`Lzma2Enc_WriteProperties`](../archive.lm2#L4130):**

```lm2
archive\lzma_sdk\Lzma2Enc_WriteProperties(input_p)
```

Source: [Lzma2Enc.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-48) · [LMX adapter: archive.lm2:4125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4125)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b1342c6a681d7eaa"></a>
## `Lzma86_Decode`

Lzma86_Decode: In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | output data |
| `destLen` | `@SizeT` | output data size |
| `src` | `const: @Byte` | input data |
| `srcLen` | `@SizeT` | input data size |

**LMX result type:** `SRes`.

```c
SRes Lzma86_Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen )
```

**Native result:** `SRes`.

**Call shape [`Lzma86_Decode`](../archive.lm2#L5015):**

```lm2
archive\lzma_sdk\Lzma86_Decode(input_dest input_destLen input_src input_srcLen)
```

Source: [Lzma86.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-89) · [LMX adapter: archive.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5001) · [Lzma86.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-107) · [LMX adapter: archive.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5001) · [Lzma86.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-92) · [LMX adapter: archive.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5001) · [Lzma86.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-93) · [LMX adapter: archive.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5001) · [Lzma86.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-94) · [LMX adapter: archive.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5001) · [Lzma86.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-95) · [LMX adapter: archive.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5001)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_85de16af4b40dca2"></a>
## `Lzma86_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@size_t` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `size_t` | Length or extent of the data referenced by `src`. † |
| `level` | `int` | LZMA compression level from 0 through 9. † |
| `dictSize` | `UInt32` | LZMA history dictionary size in bytes. † |
| `filterMode` | `int` | Selects no x86 branch filter, forced filtering or automatic comparison of both alternatives. † |

**LMX result type:** `SRes`.

```c
SRes Lzma86_Encode ( Byte * dest , size_t * destLen , const Byte * src , size_t srcLen , int level , UInt32 dictSize , int filterMode )
```

**Native result:** `SRes`.

**Call shape [`Lzma86_Encode`](../archive.lm2#L5100):**

```lm2
archive\lzma_sdk\Lzma86_Encode(input_dest input_destLen input_src input_srcLen input_level input_dictSize input_filterMode)
```

Source: [Lzma86.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-71) · [LMX adapter: archive.lm2:5083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5083)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_41feba63899392cc"></a>
## `Lzma86_GetUnpackSize`

Lzma86_GetUnpackSize: In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @Byte` | input data |
| `srcLen` | `SizeT` | input data size |
| `unpackSize` | `@UInt64` | size of uncompressed stream |

**LMX result type:** `SRes`.

```c
SRes Lzma86_GetUnpackSize ( const Byte * src , SizeT srcLen , UInt64 * unpackSize )
```

**Native result:** `SRes`.

**Call shape [`Lzma86_GetUnpackSize`](../archive.lm2#L6340):**

```lm2
archive\lzma_sdk\Lzma86_GetUnpackSize(input_src input_srcLen input_unpackSize)
```

Source: [Lzma86.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-75) · [LMX adapter: archive.lm2:6329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6329) · [Lzma86.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-87) · [LMX adapter: archive.lm2:6329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6329) · [Lzma86.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-78) · [LMX adapter: archive.lm2:6329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6329) · [Lzma86.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-79) · [LMX adapter: archive.lm2:6329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6329) · [Lzma86.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-81) · [LMX adapter: archive.lm2:6329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6329)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_dbb5fe3d0f1a2708"></a>
## `LzmaCompress`

LzmaCompress ------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | output data buffer |
| `destLen` | `@size_t` | output data buffer size |
| `src` | `const: @uchar` | input data |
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

**Result:** SZ_OK               - OK
SZ_ERROR_MEM        - Memory allocation error
SZ_ERROR_PARAM      - Incorrect paramater
SZ_ERROR_OUTPUT_EOF - output buffer overflow
SZ_ERROR_THREAD     - errors in multithreading functions (only for Mt version)

**Call shape [`LzmaCompress`](../archive.lm2#L6503):**

```lm2
archive\lzma_sdk\LzmaCompress(input_dest input_destLen input_src input_srcLen input_outProps input_outPropsSize input_level input_dictSize input_lc input_lp input_pb input_fb input_numThreads)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

Source: [LzmaLib.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-28) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-103) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-89) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-90) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-59) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-80) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-66) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-40) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-70) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-85) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-104) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-76) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-91) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464) · [LzmaLib.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-92) · [LMX adapter: archive.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6464)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_38050a1c80788e0f"></a>
## `LzmaDec_Allocate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `props` | `const: @Byte` | Five encoded LZMA property bytes specifying lc/lp/pb and dictionary size. † |
| `propsSize` | `uint` | Length or extent of the data referenced by `props`. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes LzmaDec_Allocate ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape [`LzmaDec_Allocate`](../archive.lm2#L5376):**

```lm2
archive\lzma_sdk\LzmaDec_Allocate(input_p input_props input_propsSize input_alloc)
```

**C implementation:** [LzmaDec.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1312)

Source: [LzmaDec.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-143) · [LMX adapter: archive.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5365)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bfa5133ef6dbb568"></a>
## `LzmaDec_AllocateProbs`

There are two variants to allocate state for Dictionary Interface: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs You can use variant 2, if you set dictionary buffer manually. For Buffer Interface you must always use variant 1.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `props` | `const: @Byte` | Five encoded LZMA property bytes specifying lc/lp/pb and dictionary size. † |
| `propsSize` | `uint` | Length or extent of the data referenced by `props`. † |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes LzmaDec_AllocateProbs ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Call shape [`LzmaDec_AllocateProbs`](../archive.lm2#L5387):**

```lm2
archive\lzma_sdk\LzmaDec_AllocateProbs(input_p input_props input_propsSize input_alloc)
```

<details>
<summary>Details from the library documentation</summary>

LzmaDec_Allocate* can return:
SZ_OK
SZ_ERROR_MEM         - Memory allocation error
SZ_ERROR_UNSUPPORTED - Unsupported properties

</details>

**C implementation:** [LzmaDec.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1303)

Source: [LzmaDec.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-128) · [LMX adapter: archive.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5365) · [LzmaDec.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-140) · [LMX adapter: archive.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5365)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ee6c3eba5faf4fa7"></a>
## `LzmaDec_DecodeToBuf`

It's zlib-like interface. See LzmaDec_DecodeToDic description for information about STEPS and return results, but you must use LzmaDec_DecodeToBuf instead of LzmaDec_DecodeToDic and you don't need to work with CLzmaDec variables manually.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - Decode just destLen bytes. LZMA_FINISH_END - Stream must be finished after (*destLen). |
| `status` | `@ELzmaStatus` | Output decoding status distinguishing end-marker completion, incomplete stream and need for more input. † |

**LMX result type:** `SRes`.

```c
SRes LzmaDec_DecodeToBuf ( CLzmaDec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

**Native result:** `SRes`.

**Call shape [`LzmaDec_DecodeToBuf`](../archive.lm2#L5360):**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

<details>
<summary>Details from the library documentation</summary>

finishMode:
It has meaning only if the decoding reaches output limit (*destLen).
LZMA_FINISH_ANY - Decode just destLen bytes.
LZMA_FINISH_END - Stream must be finished after (*destLen).

</details>

**C implementation:** [LzmaDec.c:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1204)

Source: [LzmaDec.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-194) · [LMX adapter: archive.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5338) · [LzmaDec.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-205) · [LMX adapter: archive.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5338) · [LzmaDec.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-199) · [LMX adapter: archive.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5338)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ab84a067825a1aa5"></a>
## `LzmaDec_DecodeToDic`

LzmaDec_DecodeToDic

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaDec` | LZMA decompression state. † |
| `dicLimit` | `SizeT` | Exclusive output limit within the decoder dictionary buffer. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (dicLimit). LZMA_FINISH_ANY - Decode just dicLimit bytes. LZMA_FINISH_END - Stream must be finished after dicLimit. |
| `status` | `@ELzmaStatus` | LZMA_STATUS_FINISHED_WITH_MARK LZMA_STATUS_NOT_FINISHED LZMA_STATUS_NEEDS_MORE_INPUT LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK |

**LMX result type:** `SRes`.

```c
SRes LzmaDec_DecodeToDic ( CLzmaDec * p , SizeT dicLimit , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

**Result:** SZ_OK
status:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
LZMA_STATUS_NEEDS_MORE_INPUT
LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
SZ_ERROR_DATA - Data error
SZ_ERROR_FAIL - Some unexpected error: internal error of code, memory corruption or hardware failure

**Call shape [`LzmaDec_DecodeToDic`](../archive.lm2#L5333):**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
```

<details>
<summary>Details from the library documentation</summary>

The decoding to internal dictionary buffer (CLzmaDec::dic).
You must manually update CLzmaDec::dicPos, if it reaches CLzmaDec::dicBufSize !!!

finishMode:
It has meaning only if the decoding reaches output limit (dicLimit).
LZMA_FINISH_ANY - Decode just dicLimit bytes.
LZMA_FINISH_END - Stream must be finished after dicLimit.

</details>

**C implementation:** [LzmaDec.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-956)

Source: [LzmaDec.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-167) · [LMX adapter: archive.lm2:5312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5312) · [LzmaDec.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-188) · [LMX adapter: archive.lm2:5312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5312) · [LzmaDec.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-172) · [LMX adapter: archive.lm2:5312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5312) · [LzmaDec.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-179) · [LMX adapter: archive.lm2:5312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5312)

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

**Call shape [`LzmaDec_Free`](../archive.lm2#L5301):**

```lm2
archive\lzma_sdk\LzmaDec_Free(input_p input_alloc)
```

**C implementation:** [LzmaDec.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1256)

Source: [LzmaDec.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-144) · [LMX adapter: archive.lm2:5295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5295)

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

**Call shape [`LzmaDec_FreeProbs`](../archive.lm2#L5307):**

```lm2
archive\lzma_sdk\LzmaDec_FreeProbs(input_p input_alloc)
```

**C implementation:** [LzmaDec.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1244)

Source: [LzmaDec.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-141) · [LMX adapter: archive.lm2:5295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5295)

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

**Call shape [`LzmaDec_Init`](../archive.lm2#L6931):**

```lm2
archive\lzma_sdk\LzmaDec_Init(input_p)
```

**C implementation:** [LzmaDec.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-926)

Source: [LzmaDec.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-79) · [LMX adapter: archive.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6927)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_10053ab7084b6456"></a>
## `LzmaDecode`

LzmaDecode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `propData` | `const: @Byte` | Encoded LZMA properties required to decode the source stream. † |
| `propSize` | `uint` | Byte length of the encoded LZMA properties, normally five. † |
| `finishMode` | `ELzmaFinishMode` | It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - Decode just destLen bytes. LZMA_FINISH_END - Stream must be finished after (*destLen). |
| `status` | `@ELzmaStatus` | LZMA_STATUS_FINISHED_WITH_MARK LZMA_STATUS_NOT_FINISHED LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK |
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `SRes`.

```c
SRes LzmaDecode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , const Byte * propData , unsigned propSize , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )
```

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

**Call shape [`LzmaDecode`](../archive.lm2#L5078):**

```lm2
archive\lzma_sdk\LzmaDecode(input_dest input_destLen input_src input_srcLen input_propData input_propSize input_finishMode input_status input_alloc)
```

<details>
<summary>Details from the library documentation</summary>

finishMode:
It has meaning only if the decoding reaches output limit (*destLen).
LZMA_FINISH_ANY - Decode just destLen bytes.
LZMA_FINISH_END - Stream must be finished after (*destLen).

</details>

**C implementation:** [LzmaDec.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1344)

Source: [LzmaDec.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-211) · [LMX adapter: archive.lm2:5050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5050) · [LzmaDec.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-231) · [LMX adapter: archive.lm2:5050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5050) · [LzmaDec.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-213) · [LMX adapter: archive.lm2:5050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5050) · [LzmaDec.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-220) · [LMX adapter: archive.lm2:5050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5050)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_aa6ea01878db3f15"></a>
## `LzmaEncProps_GetDictSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `props2` | `const: @CLzmaEncProps` | LZMA encoder settings including dictionary size, literal/position context bits, match-finder effort, compression level and threading. † |

**LMX result type:** `UInt32`.

```c
UInt32 LzmaEncProps_GetDictSize ( const CLzmaEncProps * props2 )
```

**Native result:** `UInt32`.

**Call shape [`LzmaEncProps_GetDictSize`](../archive.lm2#L7426):**

```lm2
archive\lzma_sdk\LzmaEncProps_GetDictSize(input_props2)
```

Source: [LzmaEnc.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-43) · [LMX adapter: archive.lm2:7420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7420) · [LzmaEnc.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:7420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7420)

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

**Call shape [`LzmaEncProps_Init`](../archive.lm2#L6941):**

```lm2
archive\lzma_sdk\LzmaEncProps_Init(input_p)
```

Source: [LzmaEnc.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-41) · [LMX adapter: archive.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6936) · [LzmaEnc.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6936)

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

**Call shape [`LzmaEncProps_Normalize`](../archive.lm2#L6947):**

```lm2
archive\lzma_sdk\LzmaEncProps_Normalize(input_p)
```

Source: [LzmaEnc.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-42) · [LMX adapter: archive.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6936) · [LzmaEnc.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6936)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_94339ddec32d49c6"></a>
## `LzmaEnc_Create`

Z7_DECLARE_HANDLE(CLzmaEncHandle)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `CLzmaEncHandle`.

```c
CLzmaEncHandle LzmaEnc_Create ( ISzAllocPtr alloc )
```

**Native result:** `CLzmaEncHandle`.

**Call shape [`LzmaEnc_Create`](../archive.lm2#L4250):**

```lm2
archive\lzma_sdk\LzmaEnc_Create(input_alloc)
```

Source: [LzmaEnc.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-61) · [LMX adapter: archive.lm2:4244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4244) · [LzmaEnc.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-63) · [LMX adapter: archive.lm2:4244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4244)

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

**Call shape [`LzmaEnc_Destroy`](../archive.lm2#L4399):**

```lm2
archive\lzma_sdk\LzmaEnc_Destroy(input_p input_alloc input_allocBig)
```

Source: [LzmaEnc.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-64) · [LMX adapter: archive.lm2:4392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4392)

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

**Call shape [`LzmaEnc_Encode`](../archive.lm2#L4387):**

```lm2
archive\lzma_sdk\LzmaEnc_Encode(input_p input_outStream input_inStream input_progress input_alloc input_allocBig)
```

Source: [LzmaEnc.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-71) · [LMX adapter: archive.lm2:4373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4373)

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

**Call shape [`LzmaEnc_IsWriteEndMark`](../archive.lm2#L4148):**

```lm2
archive\lzma_sdk\LzmaEnc_IsWriteEndMark(input_p)
```

Source: [LzmaEnc.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-69) · [LMX adapter: archive.lm2:4143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4143)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_20ac83f2ab6dd867"></a>
## `LzmaEnc_MemEncode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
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

**Call shape [`LzmaEnc_MemEncode`](../archive.lm2#L4449):**

```lm2
archive\lzma_sdk\LzmaEnc_MemEncode(input_p input_dest input_destLen input_src input_srcLen input_writeEndMark input_progress input_alloc input_allocBig)
```

Source: [LzmaEnc.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-73) · [LMX adapter: archive.lm2:4429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4429)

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

**Call shape [`LzmaEnc_SetDataSize`](../archive.lm2#L4410):**

```lm2
archive\lzma_sdk\LzmaEnc_SetDataSize(input_p input_expectedDataSiize)
```

Source: [LzmaEnc.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-67) · [LMX adapter: archive.lm2:4404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4404)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_edbef6ce52337374"></a>
## `LzmaEnc_SetProps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CLzmaEncHandle` | LZMA compression encoder state. † |
| `props` | `const: @CLzmaEncProps` | LZMA encoder settings including dictionary size, literal/position context bits, match-finder effort, compression level and threading. † |

**LMX result type:** `SRes`.

```c
SRes LzmaEnc_SetProps ( CLzmaEncHandle p , const CLzmaEncProps * props )
```

**Native result:** `SRes`.

**Call shape [`LzmaEnc_SetProps`](../archive.lm2#L4462):**

```lm2
archive\lzma_sdk\LzmaEnc_SetProps(input_p input_props)
```

Source: [LzmaEnc.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-66) · [LMX adapter: archive.lm2:4454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4454) · [LzmaEnc.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:4454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4454)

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

**Call shape [`LzmaEnc_WriteProperties`](../archive.lm2#L4424):**

```lm2
archive\lzma_sdk\LzmaEnc_WriteProperties(input_p input_properties input_size)
```

Source: [LzmaEnc.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-68) · [LMX adapter: archive.lm2:4415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4415)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_93b2bea978caf310"></a>
## `LzmaEncode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `SizeT` | Length or extent of the data referenced by `src`. † |
| `props` | `const: @CLzmaEncProps` | LZMA encoder settings including dictionary size, literal/position context bits, match-finder effort, compression level and threading. † |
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

**Call shape [`LzmaEncode`](../archive.lm2#L4996):**

```lm2
archive\lzma_sdk\LzmaEncode(input_dest input_destLen input_src input_srcLen input_props input_propsEncoded input_propsSize input_writeEndMark input_progress input_alloc input_allocBig)
```

Source: [LzmaEnc.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-79) · [LMX adapter: archive.lm2:4971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4971) · [LzmaEnc.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:4971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4971)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cba760168e78c782"></a>
## `LzmaProps_Decode`

LzmaProps_Decode - decodes properties

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CLzmaProps` | Output LZMA properties record receiving lc/lp/pb context settings and dictionary size. † |
| `data` | `const: @Byte` | Input encoded LZMA property bytes to parse. † |
| `size` | `uint` | Number of input bytes available for the five-byte LZMA properties. † |

**LMX result type:** `SRes`.

```c
SRes LzmaProps_Decode ( CLzmaProps * p , const Byte * data , unsigned size )
```

**Result:** SZ_OK
SZ_ERROR_UNSUPPORTED - Unsupported properties

**Call shape [`LzmaProps_Decode`](../archive.lm2#L5403):**

```lm2
archive\lzma_sdk\LzmaProps_Decode(input_p input_data input_size)
```

**C implementation:** [LzmaDec.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1262)

Source: [LzmaDec.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-37) · [LMX adapter: archive.lm2:5392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5392) · [LzmaDec.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-43) · [LMX adapter: archive.lm2:5392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5392) · [LzmaDec.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-35) · [LMX adapter: archive.lm2:5392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2c17b07ecf284df4"></a>
## `LzmaUncompress`

LzmaUncompress -------------- In: dest - output data buffer destLen - output data buffer size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | output data buffer |
| `destLen` | `@size_t` | output data buffer size |
| `src` | `const: @uchar` | input data |
| `srcLen` | `@SizeT` | input data size |
| `props` | `const: @uchar` | Five encoded LZMA property bytes specifying lc/lp/pb and dictionary size. † |
| `propsSize` | `size_t` | Length or extent of the data referenced by `props`. † |

**LMX result type:** `Z7_STDAPI`.

```c
Z7_STDAPI LzmaUncompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , SizeT * srcLen , const unsigned char * props , size_t propsSize )
```

**Result:** SZ_OK                - OK
SZ_ERROR_DATA        - Data error
SZ_ERROR_MEM         - Memory allocation arror
SZ_ERROR_UNSUPPORTED - Unsupported properties
SZ_ERROR_INPUT_EOF   - it needs more bytes in input buffer (src)

**Call shape [`LzmaUncompress`](../archive.lm2#L6459):**

```lm2
archive\lzma_sdk\LzmaUncompress(input_dest input_destLen input_src input_srcLen input_props input_propsSize)
```

Source: [LzmaLib.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-114) · [LMX adapter: archive.lm2:6440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6440) · [LzmaLib.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-133) · [LMX adapter: archive.lm2:6440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6440) · [LzmaLib.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-118) · [LMX adapter: archive.lm2:6440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6440) · [LzmaLib.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-119) · [LMX adapter: archive.lm2:6440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6440) · [LzmaLib.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-120) · [LMX adapter: archive.lm2:6440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6440) · [LzmaLib.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-121) · [LMX adapter: archive.lm2:6440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6440)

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

**Call shape [`ManualResetEvent_Create`](../archive.lm2#L5415):**

```lm2
archive\lzma_sdk\ManualResetEvent_Create(input_p input_signaled)
```

Source: [Threads.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-171) · [LMX adapter: archive.lm2:5408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5408)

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

**Call shape [`ManualResetEvent_CreateNotSignaled`](../archive.lm2#L6957):**

```lm2
archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(input_p)
```

Source: [Threads.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-172) · [LMX adapter: archive.lm2:6952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6952)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2decd468b05e047f"></a>
## `MatchFinderMt_Construct`

only for Mt part

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinderMt` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinderMt_Construct ( CMatchFinderMt * p )
```

**Native result:** `void`.

**Call shape [`MatchFinderMt_Construct`](../archive.lm2#L7023):**

```lm2
archive\lzma_sdk\MatchFinderMt_Construct(input_p)
```

Source: [LzFindMt.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-100) · [LMX adapter: archive.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7018) · [LzFindMt.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-101) · [LMX adapter: archive.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7018)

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

**Call shape [`MatchFinderMt_Create`](../archive.lm2#L5444):**

```lm2
archive\lzma_sdk\MatchFinderMt_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
```

Source: [LzFindMt.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-104) · [LMX adapter: archive.lm2:5431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5431)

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

**Call shape [`MatchFinderMt_CreateVTable`](../archive.lm2#L5456):**

```lm2
archive\lzma_sdk\MatchFinderMt_CreateVTable(input_p input_vTable)
```

Source: [LzFindMt.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-106) · [LMX adapter: archive.lm2:5449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5449)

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

**Call shape [`MatchFinderMt_Destruct`](../archive.lm2#L5426):**

```lm2
archive\lzma_sdk\MatchFinderMt_Destruct(input_p input_alloc)
```

Source: [LzFindMt.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-102) · [LMX adapter: archive.lm2:5420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5420)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_653465804516f13d"></a>
## `MatchFinderMt_InitMt`

call MatchFinderMt_InitMt() before IMatchFinder::Init()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinderMt` | Match-finder state used to locate repeated input sequences. † |

**LMX result type:** `SRes`.

```c
SRes MatchFinderMt_InitMt ( CMatchFinderMt * p )
```

**Native result:** `SRes`.

**Call shape [`MatchFinderMt_InitMt`](../archive.lm2#L7014):**

```lm2
archive\lzma_sdk\MatchFinderMt_InitMt(input_p)
```

Source: [LzFindMt.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-108) · [LMX adapter: archive.lm2:7008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7008) · [LzFindMt.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-109) · [LMX adapter: archive.lm2:7008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7008)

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

**Call shape [`MatchFinderMt_ReleaseStream`](../archive.lm2#L7028):**

```lm2
archive\lzma_sdk\MatchFinderMt_ReleaseStream(input_p)
```

Source: [LzFindMt.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-110) · [LMX adapter: archive.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7018)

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

**Call shape [`MatchFinder_Construct`](../archive.lm2#L6977):**

```lm2
archive\lzma_sdk\MatchFinder_Construct(input_p)
```

Source: [LzFind.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-72) · [LMX adapter: archive.lm2:6973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6973)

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

**Call shape [`MatchFinder_Create`](../archive.lm2#L5502):**

```lm2
archive\lzma_sdk\MatchFinder_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
```

Source: [LzFind.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-99) · [LMX adapter: archive.lm2:5489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5489)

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

**Call shape [`MatchFinder_CreateVTable`](../archive.lm2#L5514):**

```lm2
archive\lzma_sdk\MatchFinder_CreateVTable(input_p input_vTable)
```

Source: [LzFind.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-142) · [LMX adapter: archive.lm2:5507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5507)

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

**Call shape [`MatchFinder_Free`](../archive.lm2#L5467):**

```lm2
archive\lzma_sdk\MatchFinder_Free(input_p input_alloc)
```

Source: [LzFind.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-102) · [LMX adapter: archive.lm2:5461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5461)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c4a4fe4a12ab3a91"></a>
## `MatchFinder_Init`

void MatchFinder_Init(CMatchFinder *p);

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | CMatchFinder object whose history positions, hash links and input state are initialized. † |

```c
void MatchFinder_Init ( void * p )
```

**Native result:** `void`.

**Call shape [`MatchFinder_Init`](../archive.lm2#L6694):**

```lm2
archive\lzma_sdk\MatchFinder_Init(input_p)
```

Source: [LzFind.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-147) · [LMX adapter: archive.lm2:6689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6689) · [LzFind.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-148) · [LMX adapter: archive.lm2:6689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6689)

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

**Call shape [`MatchFinder_Init_4`](../archive.lm2#L6982):**

```lm2
archive\lzma_sdk\MatchFinder_Init_4(input_p)
```

Source: [LzFind.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-146) · [LMX adapter: archive.lm2:6973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6973)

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

**Call shape [`MatchFinder_Init_HighHash`](../archive.lm2#L6987):**

```lm2
archive\lzma_sdk\MatchFinder_Init_HighHash(input_p)
```

Source: [LzFind.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-145) · [LMX adapter: archive.lm2:6973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6973)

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

**Call shape [`MatchFinder_Init_LowHash`](../archive.lm2#L6992):**

```lm2
archive\lzma_sdk\MatchFinder_Init_LowHash(input_p)
```

Source: [LzFind.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-144) · [LMX adapter: archive.lm2:6973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6973)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2f61eaf6328d196d"></a>
## `MatchFinder_MoveBlock`

Byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

```c
void MatchFinder_MoveBlock ( CMatchFinder * p )
```

**Native result:** `void`.

**Call shape [`MatchFinder_MoveBlock`](../archive.lm2#L6998):**

```lm2
archive\lzma_sdk\MatchFinder_MoveBlock(input_p)
```

Source: [LzFind.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-68) · [LMX adapter: archive.lm2:6973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6973) · [LzFind.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-69) · [LMX adapter: archive.lm2:6973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6973)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5101770240f841b1"></a>
## `MatchFinder_NeedMove`

#define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMatchFinder` | Match-finder state used to locate repeated input sequences. † |

**LMX result type:** `int`.

```c
int MatchFinder_NeedMove ( CMatchFinder * p )
```

**Native result:** `int`.

**Call shape [`MatchFinder_NeedMove`](../archive.lm2#L6969):**

```lm2
archive\lzma_sdk\MatchFinder_NeedMove(input_p)
```

Source: [LzFind.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-60) · [LMX adapter: archive.lm2:6962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6962) · [LzFind.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-67) · [LMX adapter: archive.lm2:6962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6962)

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

**Call shape [`MatchFinder_Normalize3`](../archive.lm2#L4742):**

```lm2
archive\lzma_sdk\MatchFinder_Normalize3(input_subValue input_items input_numItems)
```

Source: [LzFind.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-103) · [LMX adapter: archive.lm2:4734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4734)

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

**Call shape [`MatchFinder_ReadIfRequired`](../archive.lm2#L7003):**

```lm2
archive\lzma_sdk\MatchFinder_ReadIfRequired(input_p)
```

Source: [LzFind.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-70) · [LMX adapter: archive.lm2:6973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6973)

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

**Call shape [`MidAlloc`](../archive.lm2#L7504):**

```lm2
archive\lzma_sdk\MidAlloc(input_size)
```

Source: [Alloc.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-32) · [LMX adapter: archive.lm2:7494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7494)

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

**Call shape [`MidFree`](../archive.lm2#L6680):**

```lm2
archive\lzma_sdk\MidFree(input_address)
```

Source: [Alloc.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-33) · [LMX adapter: archive.lm2:6671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6671)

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

**Call shape [`MtCoder_Code`](../archive.lm2#L7038):**

```lm2
archive\lzma_sdk\MtCoder_Code(input_p)
```

Source: [MtCoder.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-136) · [LMX adapter: archive.lm2:7033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7033)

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

**Call shape [`MtCoder_Construct`](../archive.lm2#L7046):**

```lm2
archive\lzma_sdk\MtCoder_Construct(input_p)
```

Source: [MtCoder.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-134) · [LMX adapter: archive.lm2:7042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7042)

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

**Call shape [`MtCoder_Destruct`](../archive.lm2#L7051):**

```lm2
archive\lzma_sdk\MtCoder_Destruct(input_p)
```

Source: [MtCoder.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-135) · [LMX adapter: archive.lm2:7042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7042)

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

**Call shape [`MtDecThread_FreeInBufs`](../archive.lm2#L7104):**

```lm2
archive\lzma_sdk\MtDecThread_FreeInBufs(input_t)
```

Source: [MtDec.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-56) · [LMX adapter: archive.lm2:7099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7099) · [MtDec.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-54) · [LMX adapter: archive.lm2:7099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7099)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_53230e60128dc070"></a>
## `MtDec_Code`

MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtDec` | Multithreaded compression/decompression worker state. † |

**LMX result type:** `SRes`.

```c
SRes MtDec_Code ( CMtDec * p )
```

**Native result:** `SRes`.

**Call shape [`MtDec_Code`](../archive.lm2#L7063):**

```lm2
archive\lzma_sdk\MtDec_Code(input_p)
```

Source: [MtDec.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-186) · [LMX adapter: archive.lm2:7056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7056) · [MtDec.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-192) · [LMX adapter: archive.lm2:7056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7056)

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

**Call shape [`MtDec_Construct`](../archive.lm2#L7089):**

```lm2
archive\lzma_sdk\MtDec_Construct(input_p)
```

Source: [MtDec.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-183) · [LMX adapter: archive.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7085)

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

**Call shape [`MtDec_Destruct`](../archive.lm2#L7094):**

```lm2
archive\lzma_sdk\MtDec_Destruct(input_p)
```

Source: [MtDec.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-184) · [LMX adapter: archive.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7085)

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

**Call shape [`MtDec_GetCrossBuff`](../archive.lm2#L7081):**

```lm2
archive\lzma_sdk\MtDec_GetCrossBuff(input_p)
```

Source: [MtDec.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-193) · [LMX adapter: archive.lm2:7076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7076)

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

**Call shape [`MtDec_PrepareRead`](../archive.lm2#L7072):**

```lm2
archive\lzma_sdk\MtDec_PrepareRead(input_p)
```

Source: [MtDec.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-195) · [LMX adapter: archive.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7067)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_288615ba6cf109fe"></a>
## `MtDec_Read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CMtDec` | Multithreaded compression/decompression worker state. † |
| `inLim` | `@size_t` | Byte length associated with the input span returned by the multithread decoder reader. † |

**LMX result type:** `const: @Byte`.

```c
const Byte * MtDec_Read ( CMtDec * p , size_t * inLim )
```

**Native result:** `const Byte *`.

**Call shape [`MtDec_Read`](../archive.lm2#L5546):**

```lm2
archive\lzma_sdk\MtDec_Read(input_p input_inLim)
```

Source: [MtDec.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-196) · [LMX adapter: archive.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5539)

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

**Call shape [`MtProgressThunk_CreateVTable`](../archive.lm2#L7131):**

```lm2
archive\lzma_sdk\MtProgressThunk_CreateVTable(input_p)
```

Source: [MtCoder.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-38) · [LMX adapter: archive.lm2:7126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7126) · [MtCoder.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-36) · [LMX adapter: archive.lm2:7126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7126)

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

**Call shape [`MtProgress_GetError`](../archive.lm2#L7115):**

```lm2
archive\lzma_sdk\MtProgress_GetError(input_p)
```

<a id="worked-capi_0572204ee180fa13"></a>
**LMX example · `MtProgress_GetError`**

Collect the inputs of `MtProgress_GetError` in one method description.

```lm2
ReadMtProgressGetError:
    p :@archive\lzma_sdk\CMtProgress
    return: archive\lzma_sdk\SRes
    run:
        return: archive\lzma_sdk\MtProgress_GetError(p)
```

Calling `run` yields a `SRes` value that another method of the same input type can receive.

Source: [MtDec.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-36) · [LMX adapter: archive.lm2:7109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7109) · [MtDec.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:7109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7109)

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

**Call shape [`MtProgress_Init`](../archive.lm2#L5558):**

```lm2
archive\lzma_sdk\MtProgress_Init(input_p input_progress)
```

Source: [MtDec.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-33) · [LMX adapter: archive.lm2:5551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5551) · [MtDec.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:5551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5551)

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

**Call shape [`MtProgress_ProgressAdd`](../archive.lm2#L5584):**

```lm2
archive\lzma_sdk\MtProgress_ProgressAdd(input_p input_inSize input_outSize)
```

Source: [MtDec.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-35) · [LMX adapter: archive.lm2:5575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5575) · [MtDec.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:5575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5575)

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

**Call shape [`MtProgress_Progress_ST`](../archive.lm2#L7121):**

```lm2
archive\lzma_sdk\MtProgress_Progress_ST(input_p)
```

Source: [MtDec.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-34) · [LMX adapter: archive.lm2:7109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7109) · [MtDec.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:7109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7109)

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

**Call shape [`MtProgress_SetError`](../archive.lm2#L5570):**

```lm2
archive\lzma_sdk\MtProgress_SetError(input_p input_res)
```

Source: [MtDec.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-37) · [LMX adapter: archive.lm2:5563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5563) · [MtDec.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:5563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5563)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fdaaec6546c064eb"></a>
## `MyAlloc`

is allowed, as free(NULL) MyAlloc(0) : returns NULL : but malloc(0) is allowed to return NULL or non_NULL MyRealloc(NULL, 0) : returns NULL : but realloc(NULL, 0) is allowed to return NULL or non_NULL MyRealloc() is similar to realloc() for the following cases: MyRealloc(non_NULL, 0) : returns NULL and always calls MyFree(ptr) MyRealloc(NULL, non_ZERO) : returns NULL, if allocation failed MyRealloc(non_NULL, non_ZERO) : returns NULL, if reallocation failed

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void * MyAlloc ( size_t size )
```

**Native result:** `EXTERN_C_BEGIN void *`.

**Call shape [`MyAlloc`](../archive.lm2#L7522):**

```lm2
archive\lzma_sdk\MyAlloc(input_size)
```

Source: [Alloc.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-11) · [LMX adapter: archive.lm2:7513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7513) · [Alloc.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-21) · [LMX adapter: archive.lm2:7513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7513)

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

**Call shape [`MyFree`](../archive.lm2#L6685):**

```lm2
archive\lzma_sdk\MyFree(input_address)
```

Source: [Alloc.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-22) · [LMX adapter: archive.lm2:6671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6671)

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

**Call shape [`MyRealloc`](../archive.lm2#L6324):**

```lm2
archive\lzma_sdk\MyRealloc(input_address input_size)
```

Source: [Alloc.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-23) · [LMX adapter: archive.lm2:6317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6317)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e9065355e35f6e3e"></a>
## `My_SetDefaultDllDirectories`

DllSecur.h -- DLL loading for security 2023-03-03 : Igor Pavlov : Public domain

### Arguments

No arguments.

**LMX result type:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void My_SetDefaultDllDirectories ( void )
```

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape [`My_SetDefaultDllDirectories`](../archive.lm2#L6616):**

```lm2
archive\lzma_sdk\My_SetDefaultDllDirectories()
```

Source: [DllSecur.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=en#line-1) · [LMX adapter: archive.lm2:6604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6604) · [DllSecur.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=en#line-13) · [LMX adapter: archive.lm2:6604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6604)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bb3fcdeabc8cc937"></a>
## `OutFile_Open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `name` | `const: @char` | Filesystem path opened for input or output; the W variant takes a wide-character path. † |

**LMX result type:** `WRes`.

```c
WRes OutFile_Open ( CSzFile * p , const char * name )
```

**Native result:** `WRes`.

**Call shape [`OutFile_Open`](../archive.lm2#L5765):**

```lm2
archive\lzma_sdk\OutFile_Open(input_p input_name)
```

**C implementation:** [7zFile.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-88)

Source: [7zFile.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-40) · [LMX adapter: archive.lm2:5752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5752)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_28118bd0c223b982"></a>
## `OutFile_OpenW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSzFile` | File handle used by the compression SDK. † |
| `name` | `const: @WCHAR` | Filesystem path opened for input or output; the W variant takes a wide-character path. † |

**LMX result type:** `WRes`.

```c
WRes OutFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Native result:** `WRes`.

**Call shape [`OutFile_OpenW`](../archive.lm2#L5839):**

```lm2
archive\lzma_sdk\OutFile_OpenW(input_p input_name)
```

**C implementation:** [7zFile.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-112)

Source: [7zFile.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-44) · [LMX adapter: archive.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5826)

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

**Call shape [`Ppmd7_Alloc`](../archive.lm2#L5609):**

```lm2
archive\lzma_sdk\Ppmd7_Alloc(input_p input_size input_alloc)
```

**C implementation:** [Ppmd7.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-92)

Source: [Ppmd7.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-107) · [LMX adapter: archive.lm2:5600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5600)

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

**Call shape [`Ppmd7_Construct`](../archive.lm2#L7155):**

```lm2
archive\lzma_sdk\Ppmd7_Construct(input_p)
```

**C implementation:** [Ppmd7.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-52)

Source: [Ppmd7.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-106) · [LMX adapter: archive.lm2:7151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7151)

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

**Call shape [`Ppmd7_Free`](../archive.lm2#L5595):**

```lm2
archive\lzma_sdk\Ppmd7_Free(input_p input_alloc)
```

**C implementation:** [Ppmd7.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-84)

Source: [Ppmd7.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-108) · [LMX adapter: archive.lm2:5589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5589)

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

**Call shape [`Ppmd7_Init`](../archive.lm2#L5633):**

```lm2
archive\lzma_sdk\Ppmd7_Init(input_p input_maxOrder)
```

**C implementation:** [Ppmd7.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-431)

Source: [Ppmd7.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-109) · [LMX adapter: archive.lm2:5627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5627)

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

**Call shape [`Ppmd7_MakeEscFreq`](../archive.lm2#L5648):**

```lm2
archive\lzma_sdk\Ppmd7_MakeEscFreq(input_p input_numMasked input_scale)
```

**C implementation:** [Ppmd7.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-930)

Source: [Ppmd7.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-135) · [LMX adapter: archive.lm2:5638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5638)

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

**Call shape [`Ppmd7_Update1`](../archive.lm2#L7160):**

```lm2
archive\lzma_sdk\Ppmd7_Update1(input_p)
```

**C implementation:** [Ppmd7.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-970)

Source: [Ppmd7.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-119) · [LMX adapter: archive.lm2:7151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7151)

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

**Call shape [`Ppmd7_Update1_0`](../archive.lm2#L7165):**

```lm2
archive\lzma_sdk\Ppmd7_Update1_0(input_p)
```

**C implementation:** [Ppmd7.c:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-988)

Source: [Ppmd7.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-120) · [LMX adapter: archive.lm2:7151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f4cfc7d0816c0c7f"></a>
## `Ppmd7_Update2`

void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

```c
void Ppmd7_Update2 ( CPpmd7 * p )
```

**Native result:** `void`.

**Call shape [`Ppmd7_Update2`](../archive.lm2#L7172):**

```lm2
archive\lzma_sdk\Ppmd7_Update2(input_p)
```

**C implementation:** [Ppmd7.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-1016)

Source: [Ppmd7.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-1005) · [Ppmd7.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-121) · [LMX adapter: archive.lm2:7151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7151)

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

**Call shape [`Ppmd7a_DecodeSymbol`](../archive.lm2#L7141):**

```lm2
archive\lzma_sdk\Ppmd7a_DecodeSymbol(input_p)
```

Source: [Ppmd7.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-163) · [LMX adapter: archive.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7136)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8db2325d20765e99"></a>
## `Ppmd7a_RangeDec_Init`

Ppmd7a_* : original PPMdH

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7_RangeDec` | PPMd range-decoder state containing the input byte stream and arithmetic range/code state. † |

**LMX result type:** `BoolInt`.

```c
BoolInt Ppmd7a_RangeDec_Init ( CPpmd7_RangeDec * p )
```

**Native result:** `BoolInt`.

**Call shape [`Ppmd7a_RangeDec_Init`](../archive.lm2#L7194):**

```lm2
archive\lzma_sdk\Ppmd7a_RangeDec_Init(input_p)
```

Source: [Ppmd7.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-160) · [LMX adapter: archive.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7187) · [Ppmd7.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-161) · [LMX adapter: archive.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7187) · [Ppmd7.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-59) · [LMX adapter: archive.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7187)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_85c270961063ece7"></a>
## `Ppmd7z_DecodeSymbol`

Z7_FORCE_INLINE static

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |

**LMX result type:** `int`.

```c
int Ppmd7z_DecodeSymbol ( CPpmd7 * p )
```

**Native result:** `int`.

**Call shape [`Ppmd7z_DecodeSymbol`](../archive.lm2#L7147):**

```lm2
archive\lzma_sdk\Ppmd7z_DecodeSymbol(input_p)
```

**C implementation:** [Ppmd7Dec.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-64)

Source: [Ppmd7Dec.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-62) · [Ppmd7.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-168) · [LMX adapter: archive.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7136)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cffad1c5bc3d1803"></a>
## `Ppmd7z_EncodeSymbols`

void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7` | PPMd model and coding state. † |
| `buf` | `const: @Byte` | First input byte in the sequence of symbols to encode. † |
| `lim` | `const: @Byte` | One-past-end pointer of the input symbol sequence. † |

```c
void Ppmd7z_EncodeSymbols ( CPpmd7 * p , const Byte * buf , const Byte * lim )
```

**Native result:** `void`.

**Call shape [`Ppmd7z_EncodeSymbols`](../archive.lm2#L5622):**

```lm2
archive\lzma_sdk\Ppmd7z_EncodeSymbols(input_p input_buf input_lim)
```

Source: [Ppmd7.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-176) · [LMX adapter: archive.lm2:5614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5614) · [Ppmd7.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-177) · [LMX adapter: archive.lm2:5614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5614)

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

**Call shape [`Ppmd7z_Flush_RangeEnc`](../archive.lm2#L7177):**

```lm2
archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(input_p)
```

Source: [Ppmd7.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-175) · [LMX adapter: archive.lm2:7151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7151)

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

**Call shape [`Ppmd7z_Init_RangeEnc`](../archive.lm2#L7182):**

```lm2
archive\lzma_sdk\Ppmd7z_Init_RangeEnc(input_p)
```

Source: [Ppmd7.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-174) · [LMX adapter: archive.lm2:7151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_95482de3e29f1f83"></a>
## `Ppmd7z_RangeDec_Init`

Ppmd7z_* : modified PPMdH with 7z Range Coder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CPpmd7_RangeDec` | PPMd range-decoder state containing the input byte stream and arithmetic range/code state. † |

**LMX result type:** `BoolInt`.

```c
BoolInt Ppmd7z_RangeDec_Init ( CPpmd7_RangeDec * p )
```

**Native result:** `BoolInt`.

**Call shape [`Ppmd7z_RangeDec_Init`](../archive.lm2#L7201):**

```lm2
archive\lzma_sdk\Ppmd7z_RangeDec_Init(input_p)
```

<details>
<summary>Details from the library documentation</summary>

Ppmd7Dec.c -- Ppmd7z (PPMdH with 7z Range Coder) Decoder
2023-09-07 : Igor Pavlov : Public domain
This code is based on:
PPMd var.H (2001): Dmitry Shkarin : Public domain

</details>

**C implementation:** [Ppmd7Dec.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-16)

Source: [Ppmd7Dec.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-1) · [Ppmd7.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-165) · [LMX adapter: archive.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7187) · [Ppmd7.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-166) · [LMX adapter: archive.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7187) · [Ppmd7.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-59) · [LMX adapter: archive.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7187)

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

**Call shape [`SecToLook_CreateVTable`](../archive.lm2#L7210):**

```lm2
archive\lzma_sdk\SecToLook_CreateVTable(input_p)
```

**C implementation:** [7zStream.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-185)

Source: [7zTypes.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-434) · [LMX adapter: archive.lm2:7206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7206) · [7zTypes.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-432) · [LMX adapter: archive.lm2:7206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7206)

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

**Call shape [`SecToRead_CreateVTable`](../archive.lm2#L7219):**

```lm2
archive\lzma_sdk\SecToRead_CreateVTable(input_p)
```

**C implementation:** [7zStream.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-196)

Source: [7zTypes.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-444) · [LMX adapter: archive.lm2:7215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7215) · [7zTypes.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-442) · [LMX adapter: archive.lm2:7215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7215)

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

**Call shape [`Semaphore_Close`](../archive.lm2#L7229):**

```lm2
archive\lzma_sdk\Semaphore_Close(input_p)
```

Source: [Threads.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-238) · [LMX adapter: archive.lm2:7224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7224)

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

**Call shape [`Semaphore_Create`](../archive.lm2#L5673):**

```lm2
archive\lzma_sdk\Semaphore_Create(input_p input_initCount input_maxCount)
```

Source: [Threads.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-181) · [LMX adapter: archive.lm2:5665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5665)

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

**Call shape [`Semaphore_OptCreateInit`](../archive.lm2#L5680):**

```lm2
archive\lzma_sdk\Semaphore_OptCreateInit(input_p input_initCount input_maxCount)
```

Source: [Threads.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-182) · [LMX adapter: archive.lm2:5665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5665)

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

**Call shape [`Semaphore_Release1`](../archive.lm2#L7234):**

```lm2
archive\lzma_sdk\Semaphore_Release1(input_p)
```

Source: [Threads.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-184) · [LMX adapter: archive.lm2:7224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7224)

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

**Call shape [`Semaphore_ReleaseN`](../archive.lm2#L5660):**

```lm2
archive\lzma_sdk\Semaphore_ReleaseN(input_p input_num)
```

Source: [Threads.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-183) · [LMX adapter: archive.lm2:5653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5653)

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

**Call shape [`Semaphore_Wait`](../archive.lm2#L7239):**

```lm2
archive\lzma_sdk\Semaphore_Wait(input_p)
```

Source: [Threads.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-237) · [LMX adapter: archive.lm2:7224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7224)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3af223889aafd1b0"></a>
## `SeqInStream_ReadByte`

SRes SeqInStream_Read(ISeqInStreamPtr stream, void *buf, size_t size); SRes SeqInStream_Read2(ISeqInStreamPtr stream, void *buf, size_t size, SRes errorType);

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `buf` | `@Byte` | Output location receiving one input byte. † |

**LMX result type:** `SRes`.

```c
SRes SeqInStream_ReadByte ( ISeqInStreamPtr stream , Byte * buf )
```

**Native result:** `SRes`.

**Call shape [`SeqInStream_ReadByte`](../archive.lm2#L4603):**

```lm2
archive\lzma_sdk\SeqInStream_ReadByte(input_stream input_buf)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [7zStream.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-52)

Source: [7zStream.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-30) · [7zTypes.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-353) · [LMX adapter: archive.lm2:4594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4594) · [7zTypes.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-355) · [LMX adapter: archive.lm2:4594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4594)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e604efaf8baf89a2"></a>
## `SeqInStream_ReadMax`

try to read as much as avail in stream and limited by (*processedSize)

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

**Native result:** `SRes`.

**Call shape [`SeqInStream_ReadMax`](../archive.lm2#L4619):**

```lm2
archive\lzma_sdk\SeqInStream_ReadMax(input_stream input_buf input_processedSize)
```

<details>
<summary>Details from the library documentation</summary>

7zStream.c -- 7z Stream functions
2023-04-02 : Igor Pavlov : Public domain

</details>

**C implementation:** [7zStream.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-11)

Source: [7zStream.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-1) · [7zTypes.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-350) · [LMX adapter: archive.lm2:4608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4608) · [7zTypes.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-351) · [LMX adapter: archive.lm2:4608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4608)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6058ff26ea4d79ba"></a>
## `Sha256Prepare`

call Sha256Prepare() once at program start. It prepares all supported implementations, and detects the fastest implementation.

### Arguments

No arguments.

```c
void Sha256Prepare ( void )
```

**Native result:** `void`.

**Call shape [`Sha256Prepare`](../archive.lm2#L6652):**

```lm2
archive\lzma_sdk\Sha256Prepare()
```

Source: [Sha256.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-77) · [LMX adapter: archive.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6636) · [Sha256.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-82) · [LMX adapter: archive.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6636)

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

**Call shape [`Sha256_Final`](../archive.lm2#L5691):**

```lm2
archive\lzma_sdk\Sha256_Final(input_p input_digest)
```

Source: [Sha256.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-70) · [LMX adapter: archive.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5685)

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

**Call shape [`Sha256_Init`](../archive.lm2#L7248):**

```lm2
archive\lzma_sdk\Sha256_Init(input_p)
```

Source: [Sha256.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-68) · [LMX adapter: archive.lm2:7244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7244)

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

**Call shape [`Sha256_InitState`](../archive.lm2#L7253):**

```lm2
archive\lzma_sdk\Sha256_InitState(input_p)
```

Source: [Sha256.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-67) · [LMX adapter: archive.lm2:7244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7244)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ff5051eb8ecbf20d"></a>
## `Sha256_SetFunction`

Sha256_SetFunction()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSha256` | Incremental SHA-256 hashing state. † |
| `algo` | `uint` | Implementation selector: default/fastest, software or hardware SHA-256. † |

**LMX result type:** `BoolInt`.

```c
BoolInt Sha256_SetFunction ( CSha256 * p , unsigned algo )
```

**Result:** 0 - (algo) value is not supported, and func_UpdateBlocks was not changed
1 - func_UpdateBlocks was set according (algo) value.

**Call shape [`Sha256_SetFunction`](../archive.lm2#L5719):**

```lm2
archive\lzma_sdk\Sha256_SetFunction(input_p input_algo)
```

<a id="worked-capi_ff5051eb8ecbf20d"></a>
**LMX example · `Sha256_SetFunction`**

Collect the inputs of `Sha256_SetFunction` in one method description.

```lm2
ReadSha256SetFunction:
    p :@archive\lzma_sdk\CSha256
    algo :uint
    return: archive\lzma_sdk\BoolInt
    run:
        return: archive\lzma_sdk\Sha256_SetFunction(p algo)
```

Calling `run` yields a `BoolInt` value that another method of the same input type can receive.

Source: [Sha256.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-58) · [LMX adapter: archive.lm2:5709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5709) · [Sha256.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-65) · [LMX adapter: archive.lm2:5709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5709)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1847108accd55c54"></a>
## `Sha256_Update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CSha256` | Incremental SHA-256 hashing state. † |
| `data` | `const: @Byte` | Input bytes added to the SHA-256 message digest. † |
| `size` | `size_t` | Number of message bytes supplied in this update. † |

```c
void Sha256_Update ( CSha256 * p , const Byte * data , size_t size )
```

**Native result:** `void`.

**Call shape [`Sha256_Update`](../archive.lm2#L5704):**

```lm2
archive\lzma_sdk\Sha256_Update(input_p input_data input_size)
```

Source: [Sha256.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-69) · [LMX adapter: archive.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5696)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_46dd6a691edb7b39"></a>
## `SzAlloc`

7zAlloc.h -- Allocation functions 2023-03-04 : Igor Pavlov : Public domain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void * SzAlloc ( ISzAllocPtr p , size_t size )
```

**Native result:** `EXTERN_C_BEGIN void *`.

**Call shape [`SzAlloc`](../archive.lm2#L4677):**

```lm2
archive\lzma_sdk\SzAlloc(input_p input_size)
```

**C implementation:** [7zAlloc.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-38)

Source: [7zAlloc.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-1) · [LMX adapter: archive.lm2:4669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4669) · [7zAlloc.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-11) · [LMX adapter: archive.lm2:4669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4669)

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

**Call shape [`SzAllocTemp`](../archive.lm2#L4665):**

```lm2
archive\lzma_sdk\SzAllocTemp(input_p input_size)
```

**C implementation:** [7zAlloc.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-59)

Source: [7zAlloc.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-14) · [LMX adapter: archive.lm2:4658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4658)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_129fb708ed963e15"></a>
## `SzArEx_Extract`

SzArEx_Extract extracts file from archive

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `const: @CSzArEx` | 7-Zip archive directory and decoding metadata. † |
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

**Native result:** `SRes`.

**Call shape [`SzArEx_Extract`](../archive.lm2#L6381):**

```lm2
archive\lzma_sdk\SzArEx_Extract(input_db input_inStream input_fileIndex input_blockIndex input_outBuffer input_outBufferSize input_offset input_outSizeProcessed input_allocMain input_allocTemp)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [7zArcIn.c:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1603)

Source: [7z.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-155) · [LMX adapter: archive.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6360) · [7z.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-175) · [LMX adapter: archive.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6360) · [7z.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-179) · [LMX adapter: archive.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6360) · [7z.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-178) · [LMX adapter: archive.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6360) · [7z.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-182) · [LMX adapter: archive.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6360) · [7z.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-180) · [LMX adapter: archive.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6360) · [7z.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-181) · [LMX adapter: archive.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6360) · [7z.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-183) · [LMX adapter: archive.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6360)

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

**Call shape [`SzArEx_Free`](../archive.lm2#L5747):**

```lm2
archive\lzma_sdk\SzArEx_Free(input_p input_alloc)
```

Source: [7z.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-136) · [LMX adapter: archive.lm2:5741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5741)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7915902e2274ebd4"></a>
## `SzArEx_GetFileNameUtf16`

if dest == NULL, the return value specifies the required size of the buffer, in 16-bit characters, including the null-terminating character. if dest != NULL, the return value specifies the number of 16-bit characters that are written to the dest, including the null-terminating character.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `fileIndex` | `size_t` | Index of the archive member whose UTF-16 name is requested. † |
| `dest` | `@UInt16` | Output UTF-16 code-unit buffer including the terminating zero; NULL queries the required length in 16-bit units. † |

**LMX result type:** `size_t`.

```c
size_t SzArEx_GetFileNameUtf16 ( const CSzArEx * p , size_t fileIndex , UInt16 * dest )
```

**Native result:** `size_t`.

**Call shape [`SzArEx_GetFileNameUtf16`](../archive.lm2#L6399):**

```lm2
archive\lzma_sdk\SzArEx_GetFileNameUtf16(input_p input_fileIndex input_dest)
```

**C implementation:** [7zArcIn.c:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1680)

Source: [7z.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-140) · [LMX adapter: archive.lm2:6386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6386) · [7z.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-146) · [LMX adapter: archive.lm2:6386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6386)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_891e9f66a39807ee"></a>
## `SzArEx_GetFolderFullPackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `folderIndex` | `UInt32` | Index of the 7z coding folder, which may contain a solid group of multiple archive files. † |
| `resSize` | `@UInt64` | Receives the total packed byte size of all streams belonging to the selected folder. † |

**LMX result type:** `int`.

```c
int SzArEx_GetFolderFullPackSize ( const CSzArEx * p , UInt32 folderIndex , UInt64 * resSize )
```

**Native result:** `int`.

**Call form `SzArEx_GetFolderFullPackSize`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [7z.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-138) · [LMX description: archives_lzma_sdk.lmx:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_lzma_sdk.lmx&lang=en#line-452)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_402528a16b0f02bc"></a>
## `SzArEx_GetFolderStreamPos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CSzArEx` | 7-Zip archive directory and decoding metadata. † |
| `folderIndex` | `UInt32` | Index of the 7z coding folder, which may contain a solid group of multiple archive files. † |
| `indexInFolder` | `UInt32` | Packed-stream index within the selected coding folder. † |

**LMX result type:** `UInt64`.

```c
UInt64 SzArEx_GetFolderStreamPos ( const CSzArEx * p , UInt32 folderIndex , UInt32 indexInFolder )
```

**Native result:** `UInt64`.

**Call form `SzArEx_GetFolderStreamPos`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [7z.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-137) · [LMX description: archives_lzma_sdk.lmx:453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_lzma_sdk.lmx&lang=en#line-453)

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

**Call shape [`SzArEx_Init`](../archive.lm2#L7262):**

```lm2
archive\lzma_sdk\SzArEx_Init(input_p)
```

Source: [7z.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-135) · [LMX adapter: archive.lm2:7258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7258)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_095cda4e784a1bfd"></a>
## `SzArEx_Open`

SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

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

**Native result:** `SRes`.

**Call shape [`SzArEx_Open`](../archive.lm2#L5736):**

```lm2
archive\lzma_sdk\SzArEx_Open(input_p input_inStream input_allocMain input_allocTemp)
```

**C implementation:** [7zArcIn.c:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1593)

Source: [7z.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-188) · [LMX adapter: archive.lm2:5724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5724) · [7z.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-199) · [LMX adapter: archive.lm2:5724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5724)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_370a7833effae010"></a>
## `SzAr_DecodeFolder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CSzAr` | 7-Zip archive directory and decoding metadata. † |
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

**Call shape [`SzAr_DecodeFolder`](../archive.lm2#L6435):**

```lm2
archive\lzma_sdk\SzAr_DecodeFolder(input_p input_folderIndex input_stream input_startPos input_outBuffer input_outSize input_allocMain)
```

**C implementation:** [7zDec.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zDec.c&lang=en#line-630)

Source: [7z.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-100) · [LMX adapter: archive.lm2:6417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6417)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_67e42cf1bc4e0005"></a>
## `SzAr_GetFolderUnpackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CSzAr` | 7-Zip archive directory and decoding metadata. † |
| `folderIndex` | `UInt32` | Index of the 7z coding folder, which may contain a solid group of multiple archive files. † |

**LMX result type:** `UInt64`.

```c
UInt64 SzAr_GetFolderUnpackSize ( const CSzAr * p , UInt32 folderIndex )
```

**Native result:** `UInt64`.

**Call shape [`SzAr_GetFolderUnpackSize`](../archive.lm2#L6412):**

```lm2
archive\lzma_sdk\SzAr_GetFolderUnpackSize(input_p input_folderIndex)
```

**C implementation:** [7zArcIn.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-816)

Source: [7z.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-98) · [LMX adapter: archive.lm2:6404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6404)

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

**Call shape [`SzFree`](../archive.lm2#L4647):**

```lm2
archive\lzma_sdk\SzFree(input_p input_address)
```

**C implementation:** [7zAlloc.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-49)

Source: [7zAlloc.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-12) · [LMX adapter: archive.lm2:4641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4641)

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

**Call shape [`SzFreeTemp`](../archive.lm2#L4653):**

```lm2
archive\lzma_sdk\SzFreeTemp(input_p input_address)
```

**C implementation:** [7zAlloc.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-75)

Source: [7zAlloc.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-15) · [LMX adapter: archive.lm2:4641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4641)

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

**Call shape [`SzGetNextFolderItem`](../archive.lm2#L5851):**

```lm2
archive\lzma_sdk\SzGetNextFolderItem(input_f input_sd)
```

**C implementation:** [7zArcIn.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-424)

Source: [7z.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-54) · [LMX adapter: archive.lm2:5844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5844) · [7z.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-51) · [LMX adapter: archive.lm2:5844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5844) · [7z.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-20) · [LMX adapter: archive.lm2:5844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5844)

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

**Call shape [`ThreadNextGroup_GetNext`](../archive.lm2#L7309):**

```lm2
archive\lzma_sdk\ThreadNextGroup_GetNext(input_p)
```

Source: [Threads.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-157) · [LMX adapter: archive.lm2:7304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7304) · [Threads.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-154) · [LMX adapter: archive.lm2:7304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7304)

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

**Call shape [`ThreadNextGroup_Init`](../archive.lm2#L5863):**

```lm2
archive\lzma_sdk\ThreadNextGroup_Init(input_p input_numGroups input_startGroup)
```

Source: [Threads.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-156) · [LMX adapter: archive.lm2:5856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5856) · [Threads.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-154) · [LMX adapter: archive.lm2:5856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5856)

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

**Call shape [`Thread_Close`](../archive.lm2#L7294):**

```lm2
archive\lzma_sdk\Thread_Close(input_p)
```

Source: [Threads.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-83) · [LMX adapter: archive.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7289)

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

**Call shape [`Thread_Create`](../archive.lm2#L5877):**

```lm2
archive\lzma_sdk\Thread_Create(input_p input_func input_param)
```

Source: [Threads.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-138) · [LMX adapter: archive.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5868)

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

**Call shape [`Thread_Create_With_Affinity`](../archive.lm2#L5893):**

```lm2
archive\lzma_sdk\Thread_Create_With_Affinity(input_p input_func input_param input_affinity)
```

Source: [Threads.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-139) · [LMX adapter: archive.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5882)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5f33c35acd21637f"></a>
## `Thread_Create_With_CpuSet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CThread` | Worker-thread object. † |
| `func` | `THREAD_FUNC_TYPE` | Thread entry callback invoked with param. † |
| `param` | `LPVOID` | Opaque argument passed to the new thread entry callback. † |
| `cpuSet` | `const: @CCpuSet` | Processor set restricting the new thread CPU affinity. † |

**LMX result type:** `WRes`.

```c
WRes Thread_Create_With_CpuSet ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , const CCpuSet * cpuSet )
```

**Native result:** `WRes`.

**Call shape [`Thread_Create_With_CpuSet`](../archive.lm2#L5909):**

```lm2
archive\lzma_sdk\Thread_Create_With_CpuSet(input_p input_func input_param input_cpuSet)
```

Source: [Threads.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-147) · [LMX adapter: archive.lm2:5898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5898)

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

**Call shape [`Thread_Create_With_Group`](../archive.lm2#L5927):**

```lm2
archive\lzma_sdk\Thread_Create_With_Group(input_p input_func input_param input_group input_affinityMask)
```

Source: [Threads.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-143) · [LMX adapter: archive.lm2:5914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5914)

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

**Call shape [`Thread_Wait_Close`](../archive.lm2#L7299):**

```lm2
archive\lzma_sdk\Thread_Wait_Close(input_p)
```

Source: [Threads.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-140) · [LMX adapter: archive.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7289)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_384306a894335c5d"></a>
## `XzBlock_Parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzBlock` | Output XZ block description containing packed/unpacked sizes, block flags and filter identifiers/properties. † |
| `header` | `const: @Byte` | Encoded XZ block-header bytes containing flags, sizes and filter properties. † |

**LMX result type:** `SRes`.

```c
SRes XzBlock_Parse ( CXzBlock * p , const Byte * header )
```

**Native result:** `SRes`.

**Call shape [`XzBlock_Parse`](../archive.lm2#L5957):**

```lm2
archive\lzma_sdk\XzBlock_Parse(input_p input_header)
```

Source: [Xz.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-58) · [LMX adapter: archive.lm2:5949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5949) · [Xz.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-51) · [LMX adapter: archive.lm2:5949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5949)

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

**Call shape [`XzBlock_ReadHeader`](../archive.lm2#L5944):**

```lm2
archive\lzma_sdk\XzBlock_ReadHeader(input_p input_inStream input_isIndex input_headerSizeRes)
```

Source: [Xz.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-59) · [LMX adapter: archive.lm2:5932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5932) · [Xz.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-51) · [LMX adapter: archive.lm2:5932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5932)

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

**Call shape [`XzCheck_Final`](../archive.lm2#L5984):**

```lm2
archive\lzma_sdk\XzCheck_Final(input_p input_digest)
```

Source: [Xz.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-97) · [LMX adapter: archive.lm2:5976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5976) · [Xz.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-93) · [LMX adapter: archive.lm2:5976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5976)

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

**Call shape [`XzCheck_Init`](../archive.lm2#L5996):**

```lm2
archive\lzma_sdk\XzCheck_Init(input_p input_mode)
```

Source: [Xz.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-95) · [LMX adapter: archive.lm2:5989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5989) · [Xz.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-93) · [LMX adapter: archive.lm2:5989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5989)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_49f8f083c267fd22"></a>
## `XzCheck_Update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzCheck` | XZ integrity-check state containing the chosen check identifier and CRC32, CRC64 or SHA-256 accumulator. † |
| `data` | `const: @` | Input bytes included in the XZ integrity check. † |
| `size` | `size_t` | Number of input bytes added to the integrity check. † |

```c
void XzCheck_Update ( CXzCheck * p , const void * data , size_t size )
```

**Native result:** `void`.

**Call shape [`XzCheck_Update`](../archive.lm2#L5971):**

```lm2
archive\lzma_sdk\XzCheck_Update(input_p input_data input_size)
```

Source: [Xz.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-96) · [LMX adapter: archive.lm2:5962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5962) · [Xz.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-93) · [LMX adapter: archive.lm2:5962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5962)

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

**Call shape [`XzDecMtProps_Init`](../archive.lm2#L7319):**

```lm2
archive\lzma_sdk\XzDecMtProps_Init(input_p)
```

Source: [Xz.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-457) · [LMX adapter: archive.lm2:7314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7314) · [Xz.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-455) · [LMX adapter: archive.lm2:7314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7314)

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

**Call shape [`XzDecMt_Create`](../archive.lm2#L4240):**

```lm2
archive\lzma_sdk\XzDecMt_Create(input_alloc input_allocMid)
```

Source: [Xz.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-463) · [LMX adapter: archive.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4234) · [Xz.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-468) · [LMX adapter: archive.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4234)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_299ee1d125f40022"></a>
## `XzDecMt_Decode`

XzDecMt_Decode() SRes: it's combined decoding result. It also is equal to stat->CombinedRes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CXzDecMtHandle` | XZ stream unpacker state. † |
| `props` | `const: @CXzDecMtProps` | XZ decoder settings including buffer sizes, optional error recovery and multithread memory/thread limits. † |
| `outDataSize` | `const: @UInt64` | NULL means undefined |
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

**Native result:** `SRes`.

**Call shape [`XzDecMt_Decode`](../archive.lm2#L4491):**

```lm2
archive\lzma_sdk\XzDecMt_Decode(input_p input_props input_outDataSize input_finishMode input_outStream input_inStream input_stat input_isMT input_progress)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

Source: [Xz.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-504) · [LMX adapter: archive.lm2:4467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4467) · [Xz.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-527) · [LMX adapter: archive.lm2:4467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4467) · [Xz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-530) · [LMX adapter: archive.lm2:4467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4467) · [Xz.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-536) · [LMX adapter: archive.lm2:4467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4467) · [Xz.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-529) · [LMX adapter: archive.lm2:4467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4467) · [Xz.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-455) · [LMX adapter: archive.lm2:4467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4467) · [Xz.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-535) · [LMX adapter: archive.lm2:4467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4467)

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

**Call shape [`XzDecMt_Destroy`](../archive.lm2#L4157):**

```lm2
archive\lzma_sdk\XzDecMt_Destroy(input_p)
```

Source: [Xz.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-469) · [LMX adapter: archive.lm2:4153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4153)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e4e67b2a14f85836"></a>
## `XzEnc_Create`

Z7_DECLARE_HANDLE(CXzEncHandle)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |
| `allocBig` | `ISzAllocPtr` | Allocation and release interface used by the compression library. † |

**LMX result type:** `CXzEncHandle`.

```c
CXzEncHandle XzEnc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `CXzEncHandle`.

**Call shape [`XzEnc_Create`](../archive.lm2#L4219):**

```lm2
archive\lzma_sdk\XzEnc_Create(input_alloc input_allocBig)
```

Source: [XzEnc.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-47) · [LMX adapter: archive.lm2:4212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4212) · [XzEnc.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-49) · [LMX adapter: archive.lm2:4212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4212)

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

**Call shape [`XzEnc_Destroy`](../archive.lm2#L4166):**

```lm2
archive\lzma_sdk\XzEnc_Destroy(input_p)
```

Source: [XzEnc.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-50) · [LMX adapter: archive.lm2:4162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4162)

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

**Call shape [`XzEnc_Encode`](../archive.lm2#L4507):**

```lm2
archive\lzma_sdk\XzEnc_Encode(input_p input_outStream input_inStream input_progress)
```

Source: [XzEnc.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-53) · [LMX adapter: archive.lm2:4496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4496)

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

**Call shape [`XzEnc_SetDataSize`](../archive.lm2#L4518):**

```lm2
archive\lzma_sdk\XzEnc_SetDataSize(input_p input_expectedDataSiize)
```

Source: [XzEnc.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-52) · [LMX adapter: archive.lm2:4512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4512)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d0a72de0f62d9f8f"></a>
## `XzEnc_SetProps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `CXzEncHandle` | XZ stream encoder state. † |
| `props` | `const: @CXzProps` | XZ encoding configuration combining LZMA2/filter properties, checksum type, block sizing and threading. † |

**LMX result type:** `SRes`.

```c
SRes XzEnc_SetProps ( CXzEncHandle p , const CXzProps * props )
```

**Native result:** `SRes`.

**Call shape [`XzEnc_SetProps`](../archive.lm2#L4531):**

```lm2
archive\lzma_sdk\XzEnc_SetProps(input_p input_props)
```

Source: [XzEnc.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-51) · [LMX adapter: archive.lm2:4523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4523) · [XzEnc.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-41) · [LMX adapter: archive.lm2:4523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4523)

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

**Call shape [`XzFilterProps_Init`](../archive.lm2#L7329):**

```lm2
archive\lzma_sdk\XzFilterProps_Init(input_p)
```

Source: [XzEnc.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-26) · [LMX adapter: archive.lm2:7324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7324) · [XzEnc.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-24) · [LMX adapter: archive.lm2:7324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7324)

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

**Call shape [`XzFlags_GetCheckSize`](../archive.lm2#L4176):**

```lm2
archive\lzma_sdk\XzFlags_GetCheckSize(input_f)
```

Source: [Xz.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-104) · [LMX adapter: archive.lm2:4171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4171)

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

**Call shape [`XzProps_Init`](../archive.lm2#L7339):**

```lm2
archive\lzma_sdk\XzProps_Init(input_p)
```

Source: [XzEnc.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-43) · [LMX adapter: archive.lm2:7334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7334) · [XzEnc.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-41) · [LMX adapter: archive.lm2:7334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7334)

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

**Call shape [`XzStatInfo_Clear`](../archive.lm2#L7349):**

```lm2
archive\lzma_sdk\XzStatInfo_Clear(input_p)
```

Source: [Xz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-502) · [LMX adapter: archive.lm2:7344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7344) · [Xz.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-500) · [LMX adapter: archive.lm2:7344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7344)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ac9a919122bc76ea"></a>
## `XzUnpacker_Code`

finishMode: It has meaning only if the decoding reaches output limit (*destLen). CODER_FINISH_ANY - use smallest number of input bytes CODER_FINISH_END - read EndOfStream marker after decoding

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `srcFinished` | `int` | Indicates that no more source bytes follow the supplied input. † |
| `finishMode` | `ECoderFinishMode` | It has meaning only if the decoding reaches output limit (*destLen). CODER_FINISH_ANY - use smallest number of input bytes CODER_FINISH_END - read EndOfStream marker after decoding |
| `status` | `@ECoderStatus` | CODER_STATUS_NOT_FINISHED, CODER_STATUS_NEEDS_MORE_INPUT - the decoder can return it in two cases: 1) it needs more input data to finish current xz stream 2) xz stream was finished successfully. But the decoder supports multiple concatented xz streams. So it expects more input data for new xz streams. Call XzUnpacker_IsStreamWasFinished() to check that latest xz stream was finished successfully. |

**LMX result type:** `SRes`.

```c
SRes XzUnpacker_Code ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , int srcFinished , ECoderFinishMode finishMode , ECoderStatus * status )
```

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

**Call shape [`XzUnpacker_Code`](../archive.lm2#L6107):**

```lm2
archive\lzma_sdk\XzUnpacker_Code(input_p input_dest input_destLen input_src input_srcLen input_srcFinished input_finishMode input_status)
```

Source: [Xz.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-333) · [LMX adapter: archive.lm2:6071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6071) · [Xz.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-365) · [LMX adapter: archive.lm2:6071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6071) · [Xz.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-334) · [LMX adapter: archive.lm2:6071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6071) · [Xz.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-341) · [LMX adapter: archive.lm2:6071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6071)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9ed6eba5267164cc"></a>
## `XzUnpacker_CodeFull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |
| `dest` | `@Byte` | Destination storage for the operation result. † |
| `destLen` | `@SizeT` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @Byte` | Source data used by the operation. † |
| `srcLen` | `@SizeT` | Length or extent of the data referenced by `src`. † |
| `finishMode` | `ECoderFinishMode` | Whether decoding may stop at the output limit or must also reach the stream end marker. † |
| `status` | `@ECoderStatus` | Output decoding status distinguishing end-marker completion, incomplete stream and need for more input. † |

**LMX result type:** `SRes`.

```c
SRes XzUnpacker_CodeFull ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ECoderFinishMode finishMode , ECoderStatus * status )
```

**Native result:** `SRes`.

**Call shape [`XzUnpacker_CodeFull`](../archive.lm2#L6066):**

```lm2
archive\lzma_sdk\XzUnpacker_CodeFull(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

Source: [Xz.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-369) · [LMX adapter: archive.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6047)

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

**Call shape [`XzUnpacker_Construct`](../archive.lm2#L6042):**

```lm2
archive\lzma_sdk\XzUnpacker_Construct(input_p input_alloc)
```

Source: [Xz.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-281) · [LMX adapter: archive.lm2:6036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6036) · [Xz.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-282) · [LMX adapter: archive.lm2:6036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6036)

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

**Call shape [`XzUnpacker_Free`](../archive.lm2#L7367):**

```lm2
archive\lzma_sdk\XzUnpacker_Free(input_p)
```

Source: [Xz.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-285) · [LMX adapter: archive.lm2:7363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7363)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cb841abc19aaeba2"></a>
## `XzUnpacker_GetExtraSize`

XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state. These bytes can be some data after xz archive, or it can be start of new xz stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CXzUnpacker` | XZ stream unpacker state. † |

**LMX result type:** `UInt64`.

```c
UInt64 XzUnpacker_GetExtraSize ( const CXzUnpacker * p )
```

**Native result:** `UInt64`.

**Call shape [`XzUnpacker_GetExtraSize`](../archive.lm2#L7472):**

```lm2
archive\lzma_sdk\XzUnpacker_GetExtraSize(input_p)
```

<details>
<summary>Details from the library documentation</summary>

Call XzUnpacker_GetExtraSize() after XzUnpacker_Code() function to detect real size of
xz stream in two cases, if XzUnpacker_Code() returns:
res == SZ_OK && status == CODER_STATUS_NEEDS_MORE_INPUT
res == SZ_ERROR_NO_ARCHIVE

</details>

Source: [Xz.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-380) · [LMX adapter: archive.lm2:7464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7464) · [Xz.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-392) · [LMX adapter: archive.lm2:7464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7464)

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

**Call shape [`XzUnpacker_Init`](../archive.lm2#L7372):**

```lm2
archive\lzma_sdk\XzUnpacker_Init(input_p)
```

Source: [Xz.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-283) · [LMX adapter: archive.lm2:7363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7363)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8d2bb4d4b69f56ca"></a>
## `XzUnpacker_IsBlockFinished`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CXzUnpacker` | XZ stream unpacker state. † |

**LMX result type:** `BoolInt`.

```c
BoolInt XzUnpacker_IsBlockFinished ( const CXzUnpacker * p )
```

**Native result:** `BoolInt`.

**Call shape [`XzUnpacker_IsBlockFinished`](../archive.lm2#L7453):**

```lm2
archive\lzma_sdk\XzUnpacker_IsBlockFinished(input_p)
```

Source: [Xz.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-408) · [LMX adapter: archive.lm2:7448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7448)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_623bf777b5095345"></a>
## `XzUnpacker_IsStreamWasFinished`

If you decode full xz stream(s), then you can call XzUnpacker_IsStreamWasFinished() after successful XzUnpacker_CodeFull() or after last call of XzUnpacker_Code().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CXzUnpacker` | XZ stream unpacker state. † |

**LMX result type:** `BoolInt`.

```c
BoolInt XzUnpacker_IsStreamWasFinished ( const CXzUnpacker * p )
```

**Native result:** `BoolInt`.

**Call shape [`XzUnpacker_IsStreamWasFinished`](../archive.lm2#L7460):**

```lm2
archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(input_p)
```

Source: [Xz.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-373) · [LMX adapter: archive.lm2:7448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7448) · [Xz.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-378) · [LMX adapter: archive.lm2:7448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7448)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d97732b5346d8643"></a>
## `XzUnpacker_PrepareToRandomBlockDecoding`

for random block decoding: XzUnpacker_Init(); set CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzUnpacker` | XZ stream unpacker state. † |

```c
void XzUnpacker_PrepareToRandomBlockDecoding ( CXzUnpacker * p )
```

**Native result:** `void`.

**Call shape [`XzUnpacker_PrepareToRandomBlockDecoding`](../archive.lm2#L7379):**

```lm2
archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(input_p)
```

Source: [Xz.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-395) · [LMX adapter: archive.lm2:7363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7363) · [Xz.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-407) · [LMX adapter: archive.lm2:7363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7363)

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

**Call shape [`XzUnpacker_SetOutBuf`](../archive.lm2#L6121):**

```lm2
archive\lzma_sdk\XzUnpacker_SetOutBuf(input_p input_outBuf input_outBufSize)
```

Source: [Xz.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-284) · [LMX adapter: archive.lm2:6112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6112)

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

**Call shape [`Xz_Construct`](../archive.lm2#L7358):**

```lm2
archive\lzma_sdk\Xz_Construct(input_p)
```

Source: [Xz.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-125) · [LMX adapter: archive.lm2:7354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7354) · [Xz.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-122) · [LMX adapter: archive.lm2:7354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7354)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_31b9667a45821fde"></a>
## `Xz_Encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Output-stream interface receiving encoded or decoded bytes. † |
| `inStream` | `ISeqInStreamPtr` | Input-stream interface supplying compressed or uncompressed bytes. † |
| `props` | `const: @CXzProps` | XZ encoding configuration combining LZMA2/filter properties, checksum type, block sizing and threading. † |
| `progress` | `ICompressProgressPtr` | Progress-reporting callback interface for the compression operation. † |

**LMX result type:** `SRes`.

```c
SRes Xz_Encode ( ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , const CXzProps * props , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Call shape [`Xz_Encode`](../archive.lm2#L4636):**

```lm2
archive\lzma_sdk\Xz_Encode(input_outStream input_inStream input_props input_progress)
```

Source: [XzEnc.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-55) · [LMX adapter: archive.lm2:4624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4624) · [XzEnc.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-41) · [LMX adapter: archive.lm2:4624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4624)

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

**Call shape [`Xz_EncodeEmpty`](../archive.lm2#L4196):**

```lm2
archive\lzma_sdk\Xz_EncodeEmpty(input_outStream)
```

Source: [XzEnc.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-58) · [LMX adapter: archive.lm2:4191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4191)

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

**Call shape [`Xz_Free`](../archive.lm2#L6031):**

```lm2
archive\lzma_sdk\Xz_Free(input_p input_alloc)
```

Source: [Xz.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-126) · [LMX adapter: archive.lm2:6025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6025) · [Xz.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-122) · [LMX adapter: archive.lm2:6025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6025)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b39f2d9f97fe21f0"></a>
## `Xz_GetPackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CXzStream` | XZ stream index with stream flags, block packed/unpacked sizes and archive starting offset. † |

**LMX result type:** `UInt64`.

```c
UInt64 Xz_GetPackSize ( const CXzStream * p )
```

**Native result:** `UInt64`.

**Call shape [`Xz_GetPackSize`](../archive.lm2#L7437):**

```lm2
archive\lzma_sdk\Xz_GetPackSize(input_p)
```

Source: [Xz.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-131) · [LMX adapter: archive.lm2:7431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7431) · [Xz.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-122) · [LMX adapter: archive.lm2:7431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9c9a3171f7884100"></a>
## `Xz_GetUnpackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CXzStream` | XZ stream index with stream flags, block packed/unpacked sizes and archive starting offset. † |

**LMX result type:** `UInt64`.

```c
UInt64 Xz_GetUnpackSize ( const CXzStream * p )
```

**Native result:** `UInt64`.

**Call shape [`Xz_GetUnpackSize`](../archive.lm2#L7443):**

```lm2
archive\lzma_sdk\Xz_GetUnpackSize(input_p)
```

Source: [Xz.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-130) · [LMX adapter: archive.lm2:7431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7431) · [Xz.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-122) · [LMX adapter: archive.lm2:7431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_204286e8e6b2c457"></a>
## `Xz_ParseHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@CXzStreamFlags` | Receives the validated XZ stream flags, including the integrity-check identifier. † |
| `buf` | `const: @Byte` | Input XZ stream-header bytes containing signature, flags and header CRC. † |

**LMX result type:** `SRes`.

```c
SRes Xz_ParseHeader ( CXzStreamFlags * p , const Byte * buf )
```

**Native result:** `SRes`.

**Call shape [`Xz_ParseHeader`](../archive.lm2#L6020):**

```lm2
archive\lzma_sdk\Xz_ParseHeader(input_p input_buf)
```

Source: [Xz.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-106) · [LMX adapter: archive.lm2:6013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6013)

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

**Call shape [`Xz_ReadHeader`](../archive.lm2#L6008):**

```lm2
archive\lzma_sdk\Xz_ReadHeader(input_p input_inStream)
```

Source: [Xz.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-107) · [LMX adapter: archive.lm2:6001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6001)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ee478932fdf30738"></a>
## `Xz_ReadVarInt`

Xz.h - Xz interface Igor Pavlov : Public domain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @Byte` | Input bytes of an XZ variable-length unsigned integer. † |
| `maxSize` | `size_t` | Maximum input bytes available when decoding the variable-length integer. † |
| `value` | `@UInt64` | Receives the decoded unsigned integer. † |

**LMX result type:** `EXTERN_C_BEGIN_unsigned`.

```c
EXTERN_C_BEGIN unsigned Xz_ReadVarInt ( const Byte * p , size_t maxSize , UInt64 * value )
```

**Native result:** `EXTERN_C_BEGIN unsigned`.

**Call shape [`Xz_ReadVarInt`](../archive.lm2#L6355):**

```lm2
archive\lzma_sdk\Xz_ReadVarInt(input_p input_maxSize input_value)
```

Source: [Xz.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-1) · [LMX adapter: archive.lm2:6345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6345) · [Xz.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-24) · [LMX adapter: archive.lm2:6345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6345)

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

**Call shape [`Xz_StateCoder_Bc_SetFromMethod_Func`](../archive.lm2#L6172):**

```lm2
archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(input_p input_id input_func input_alloc)
```

Source: [Xz.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-198) · [LMX adapter: archive.lm2:6160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6160)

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

**Call shape [`Xz_WriteVarInt`](../archive.lm2#L4966):**

```lm2
archive\lzma_sdk\Xz_WriteVarInt(input_buf input_v)
```

Source: [Xz.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-25) · [LMX adapter: archive.lm2:4959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4959)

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

**Call shape [`Xzs_Construct`](../archive.lm2#L7389):**

```lm2
archive\lzma_sdk\Xzs_Construct(input_p)
```

Source: [Xz.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-141) · [LMX adapter: archive.lm2:7384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7384) · [Xz.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:7384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7384)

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

**Call shape [`Xzs_Free`](../archive.lm2#L6155):**

```lm2
archive\lzma_sdk\Xzs_Free(input_p input_alloc)
```

Source: [Xz.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-142) · [LMX adapter: archive.lm2:6148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6148) · [Xz.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:6148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6148)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b4022215fd42b336"></a>
## `Xzs_GetNumBlocks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CXzs` | Collection of XZ stream indexes, with stream count, allocated capacity and per-stream block metadata. † |

**LMX result type:** `UInt64`.

```c
UInt64 Xzs_GetNumBlocks ( const CXzs * p )
```

**Native result:** `UInt64`.

**Call shape [`Xzs_GetNumBlocks`](../archive.lm2#L7483):**

```lm2
archive\lzma_sdk\Xzs_GetNumBlocks(input_p)
```

Source: [Xz.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-149) · [LMX adapter: archive.lm2:7477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7477) · [Xz.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:7477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7477)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a4f6d97e7e1ed5b9"></a>
## `Xzs_GetUnpackSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @CXzs` | Collection of XZ stream indexes, with stream count, allocated capacity and per-stream block metadata. † |

**LMX result type:** `UInt64`.

```c
UInt64 Xzs_GetUnpackSize ( const CXzs * p )
```

**Native result:** `UInt64`.

**Call shape [`Xzs_GetUnpackSize`](../archive.lm2#L7489):**

```lm2
archive\lzma_sdk\Xzs_GetUnpackSize(input_p)
```

Source: [Xz.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-150) · [LMX adapter: archive.lm2:7477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7477) · [Xz.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:7477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7477)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3d5563a82d6a5a9c"></a>
## `Xzs_ReadBackward`

Xzs_ReadBackward() must be called for empty CXzs object. Xzs_ReadBackward() can return non empty object with (p->num != 0) even in case of error.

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

**Native result:** `SRes`.

**Call shape [`Xzs_ReadBackward`](../archive.lm2#L6143):**

```lm2
archive\lzma_sdk\Xzs_ReadBackward(input_p input_inStream input_startOffset input_progress input_alloc)
```

Source: [Xz.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-143) · [LMX adapter: archive.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6126) · [Xz.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-147) · [LMX adapter: archive.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6126) · [Xz.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6126)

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

**Call shape [`z7_AlignedAlloc`](../archive.lm2#L7509):**

```lm2
archive\lzma_sdk\z7_AlignedAlloc(input_size)
```

Source: [Alloc.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-25) · [LMX adapter: archive.lm2:7494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7494)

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

**Call shape [`z7_AlignedFree`](../archive.lm2#L6699):**

```lm2
archive\lzma_sdk\z7_AlignedFree(input_p)
```

Source: [Alloc.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-26) · [LMX adapter: archive.lm2:6689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6689)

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

**Call shape [`z7_BranchConvSt_X86_Dec`](../archive.lm2#L4945):**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Dec(input_data input_size input_pc input_state)
```

Source: [Bra.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-27) · [LMX adapter: archive.lm2:4933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4933)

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

**Call shape [`z7_BranchConvSt_X86_Enc`](../archive.lm2#L4954):**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Enc(input_data input_size input_pc input_state)
```

Source: [Bra.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-28) · [LMX adapter: archive.lm2:4933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4933)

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

**Call shape [`z7_BranchConv_ARM64_Dec`](../archive.lm2#L4824):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Dec(input_data input_size input_pc)
```

Source: [Bra.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-34) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_ARM64_Enc`](../archive.lm2#L4832):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Enc(input_data input_size input_pc)
```

Source: [Bra.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-34) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_ARMT_Dec`](../archive.lm2#L4840):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Dec(input_data input_size input_pc)
```

Source: [Bra.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-36) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_ARMT_Enc`](../archive.lm2#L4848):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Enc(input_data input_size input_pc)
```

Source: [Bra.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-36) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_ARM_Dec`](../archive.lm2#L4856):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Dec(input_data input_size input_pc)
```

Source: [Bra.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-35) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_ARM_Enc`](../archive.lm2#L4864):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Enc(input_data input_size input_pc)
```

Source: [Bra.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-35) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_IA64_Dec`](../archive.lm2#L4872):**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Dec(input_data input_size input_pc)
```

Source: [Bra.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-39) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_IA64_Enc`](../archive.lm2#L4880):**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Enc(input_data input_size input_pc)
```

Source: [Bra.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-39) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_PPC_Dec`](../archive.lm2#L4888):**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Dec(input_data input_size input_pc)
```

Source: [Bra.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-37) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_PPC_Enc`](../archive.lm2#L4896):**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Enc(input_data input_size input_pc)
```

Source: [Bra.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-37) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_RISCV_Dec`](../archive.lm2#L4904):**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Dec(input_data input_size input_pc)
```

Source: [Bra.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-40) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_RISCV_Enc`](../archive.lm2#L4912):**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Enc(input_data input_size input_pc)
```

Source: [Bra.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-40) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_SPARC_Dec`](../archive.lm2#L4920):**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Dec(input_data input_size input_pc)
```

Source: [Bra.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-38) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_BranchConv_SPARC_Enc`](../archive.lm2#L4928):**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Enc(input_data input_size input_pc)
```

Source: [Bra.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-38) · [LMX adapter: archive.lm2:4814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4814)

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

**Call shape [`z7_GetFunc_CrcUpdate`](../archive.lm2#L7533):**

```lm2
archive\lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
```

**C implementation:** [7zCrc.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-377)

Source: [7zCrc.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-24) · [LMX adapter: archive.lm2:7527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7527)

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

**Call shape [`z7_LargePage_Set`](../archive.lm2#L4755):**

```lm2
archive\lzma_sdk\z7_LargePage_Set(input_flags input_pageSize input_threshold)
```

Source: [Alloc.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-51) · [LMX adapter: archive.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4747)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_af4a9199a63fb5ff"></a>
## `z7_SwapBytes2`

SwapBytes.h -- Byte Swap conversion filter 2023-04-02 : Igor Pavlov : Public domain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@UInt16` | Array of 16- or 32-bit words whose byte order is reversed in place. † |
| `numItems` | `size_t` | Number of words to byte-swap, rather than a byte length. † |

**LMX result type:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void z7_SwapBytes2 ( UInt16 * data , size_t numItems )
```

**Native result:** `EXTERN_C_BEGIN void`.

**Call shape [`z7_SwapBytes2`](../archive.lm2#L6185):**

```lm2
archive\lzma_sdk\z7_SwapBytes2(input_data input_numItems)
```

<a id="worked-capi_af4a9199a63fb5ff"></a>
**LMX example · `z7_SwapBytes2`**

Count calls to `z7_SwapBytes2` while processing the next item.

```lm2
if: hasItem
    archive\lzma_sdk\z7_SwapBytes2(data numItems)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

Source: [SwapBytes.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=en#line-1) · [LMX adapter: archive.lm2:6177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6177) · [SwapBytes.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=en#line-11) · [LMX adapter: archive.lm2:6177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6177)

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

**Call shape [`z7_SwapBytes4`](../archive.lm2#L6300):**

```lm2
archive\lzma_sdk\z7_SwapBytes4(input_data input_numItems)
```

Source: [SwapBytes.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=en#line-12) · [LMX adapter: archive.lm2:6294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6294)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5a9b04cfcbe9285d"></a>
## `z7_SwapBytesPrepare`

### Arguments

No arguments.

```c
void z7_SwapBytesPrepare ( void )
```

**Native result:** `void`.

**Call shape [`z7_SwapBytesPrepare`](../archive.lm2#L6657):**

```lm2
archive\lzma_sdk\z7_SwapBytesPrepare()
```

Source: [SwapBytes.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=en#line-13) · [LMX adapter: archive.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6636)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_19e9ddf857a22d2f"></a>
## `z7_sysctlbyname_Get`

MY_HWCAP_CHECK_FUNC (SHA3)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | System-control property name queried through sysctlbyname. † |
| `buf` | `@` | Output buffer receiving the queried system-control value. † |
| `bufSize` | `@size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `int`.

```c
int z7_sysctlbyname_Get ( const char * name , void * buf , size_t * bufSize )
```

**Native result:** `int`.

**Call shape [`z7_sysctlbyname_Get`](../archive.lm2#L4797):**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get(input_name input_buf input_bufSize)
```

**C implementation:** [CpuArch.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-956)

Source: [CpuArch.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-942) · [CpuArch.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-713) · [LMX adapter: archive.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4787)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3108367a2ce8d9cc"></a>
## `z7_sysctlbyname_Get_UInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | System-control property name queried through sysctlbyname. † |
| `val` | `@UInt32` | Receives the queried system-control value as an unsigned 32-bit integer. † |

**LMX result type:** `int`.

```c
int z7_sysctlbyname_Get_UInt32 ( const char * name , UInt32 * val )
```

**Native result:** `int`.

**Call shape [`z7_sysctlbyname_Get_UInt32`](../archive.lm2#L4782):**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(input_name input_val)
```

**C implementation:** [CpuArch.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-961)

Source: [CpuArch.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-714) · [LMX adapter: archive.lm2:4775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4775)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_63c63ab0931369dd"></a>
## `z7_x86_cpuid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[]UInt32` | Output CPUID register words in EAX, EBX, ECX, EDX order. † |
| `function` | `UInt32` | CPUID query leaf placed in EAX. † |

**LMX result type:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL z7_x86_cpuid ( UInt32 a [ 4 ] , UInt32 function )
```

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Call shape [`z7_x86_cpuid`](../archive.lm2#L4715):**

```lm2
archive\lzma_sdk\z7_x86_cpuid(input_a input_function)
```

**C implementation — source variants:** [CpuArch.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-84) · [CpuArch.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-147) · [CpuArch.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-195)

Source: [CpuArch.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-671) · [LMX adapter: archive.lm2:4708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4708)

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

**Call shape [`z7_x86_cpuid_GetMaxFunc`](../archive.lm2#L6633):**

```lm2
archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
```

**C implementation — source variants:** [CpuArch.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-152) · [CpuArch.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-161)

Source: [CpuArch.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-672) · [LMX adapter: archive.lm2:6628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6628)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)
