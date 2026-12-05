# LZMA SDK — lzma_sdk/C/7z.h … lzma_sdk/C/SwapBytes.h

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

<a id="library-archives-lzma-sdk"></a>
## LZMA SDK

Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. Объекты кодека используют выбранные вызывающим аллокаторы и явную инициализацию.

[Справка библиотеки](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) · [Каталог операций](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx)

### Пример

Вычисление стандартной CRC-32 для девяти ASCII-байтов 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_lzma_sdk\capi_bbee104113a18a45(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | `"123456789"` — A readable nine-byte native buffer containing ASCII 123456789. |
| `size` | `9` — The byte count, excluding a terminating zero. |

Условия примера:

- Run CrcGenerateTable once before admitting checksum requests; keep the input buffer alive for the call.
- The UInt32 return is hidden by Z7\_FASTCALL in the scanned declaration; admit its exact unsigned 32-bit ABI before decoding the result.

В проверке примера ожидается: `3421780262`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `lzma_sdk/C/7z.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\SzArEx_Extract`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L175) | SzArEx\_Extract extracts file from archive `SRes SzArEx_Extract ( const CSzArEx * db , ILookInStreamPtr inStream , UInt32 fileIndex , UInt32 * blockIndex , Byte * * outBuffer , size_t * outBufferSize , size_t * offset , size_t * outSizeProcessed , ISzAllocPtr allocMain , ISzAllocPtr allocTemp )` |
| [`archive\SzArEx_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L136) | `void SzArEx_Free ( CSzArEx * p , ISzAllocPtr alloc )` |
| [`archive\SzArEx_GetFileNameUtf16`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L146) | `size_t SzArEx_GetFileNameUtf16 ( const CSzArEx * p , size_t fileIndex , UInt16 * dest )` |
| [`archive\SzArEx_GetFolderFullPackSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L138) | `int SzArEx_GetFolderFullPackSize ( const CSzArEx * p , UInt32 folderIndex , UInt64 * resSize )` |
| [`archive\SzArEx_GetFolderStreamPos`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L137) | `UInt64 SzArEx_GetFolderStreamPos ( const CSzArEx * p , UInt32 folderIndex , UInt32 indexInFolder )` |
| [`archive\SzArEx_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L135) | `void SzArEx_Init ( CSzArEx * p )` |
| [`archive\SzArEx_Open`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L199) | SzArEx\_Open Errors: SZ\_ERROR\_NO\_ARCHIVE SZ\_ERROR\_ARCHIVE SZ\_ERROR\_UNSUPPORTED SZ\_ERROR\_MEM SZ\_ERROR\_CRC SZ\_ERROR\_INPUT\_EOF SZ\_ERROR\_FAIL `SRes SzArEx_Open ( CSzArEx * p , ILookInStreamPtr inStream , ISzAllocPtr allocMain , ISzAllocPtr allocTemp )` |
| [`archive\SzAr_DecodeFolder`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L100) | `SRes SzAr_DecodeFolder ( const CSzAr * p , UInt32 folderIndex , ILookInStreamPtr stream , UInt64 startPos , Byte * outBuffer , size_t outSize , ISzAllocPtr allocMain )` |
| [`archive\SzAr_GetFolderUnpackSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L98) | `UInt64 SzAr_GetFolderUnpackSize ( const CSzAr * p , UInt32 folderIndex )` |
| [`archive\SzGetNextFolderItem`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L54) | `SRes SzGetNextFolderItem ( CSzFolder * f , CSzData * sd )` |

#### `lzma_sdk/C/7zAlloc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\SzAlloc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L11) | `EXTERN_C_BEGIN void * SzAlloc ( ISzAllocPtr p , size_t size )` |
| [`archive\SzAllocTemp`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L14) | `void * SzAllocTemp ( ISzAllocPtr p , size_t size )` |
| [`archive\SzFree`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L12) | `void SzFree ( ISzAllocPtr p , void * address )` |
| [`archive\SzFreeTemp`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L15) | `void SzFreeTemp ( ISzAllocPtr p , void * address )` |

#### `lzma_sdk/C/7zBuf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Buf_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L18) | `int Buf_Create ( CBuf * p , size_t size , ISzAllocPtr alloc )` |
| [`archive\Buf_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L19) | `void Buf_Free ( CBuf * p , ISzAllocPtr alloc )` |
| [`archive\Buf_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L17) | `void Buf_Init ( CBuf * p )` |
| [`archive\DynBuf_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L28) | `void DynBuf_Construct ( CDynBuf * p )` |
| [`archive\DynBuf_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L31) | `void DynBuf_Free ( CDynBuf * p , ISzAllocPtr alloc )` |
| [`archive\DynBuf_SeekToBeg`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L29) | `void DynBuf_SeekToBeg ( CDynBuf * p )` |
| [`archive\DynBuf_Write`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L30) | `int DynBuf_Write ( CDynBuf * p , const Byte * buf , size_t size , ISzAllocPtr alloc )` |

#### `lzma_sdk/C/7zCrc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\CrcCalc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21) | `UInt32 Z7_FASTCALL CrcCalc ( const void * data , size_t size )` |
| [`archive\CrcGenerateTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14) | `void Z7_FASTCALL CrcGenerateTable ( void )` |
| [`archive\CrcUpdate`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20) | `UInt32 Z7_FASTCALL CrcUpdate ( UInt32 crc , const void * data , size_t size )` |
| [`archive\z7_GetFunc_CrcUpdate`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24) | `Z7_CRC_UPDATE_FUNC z7_GetFunc_CrcUpdate ( unsigned algo )` |

#### `lzma_sdk/C/7zFile.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\FileInStream_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L77) | `void FileInStream_CreateVTable ( CFileInStream * p )` |
| [`archive\FileOutStream_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L87) | `void FileOutStream_CreateVTable ( CFileOutStream * p )` |
| [`archive\FileSeqInStream_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L67) | `void FileSeqInStream_CreateVTable ( CFileSeqInStream * p )` |
| [`archive\File_Close`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L46) | `WRes File_Close ( CSzFile * p )` |
| [`archive\File_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L37) | `void File_Construct ( CSzFile * p )` |
| [`archive\File_GetLength`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L55) | `WRes File_GetLength ( CSzFile * p , UInt64 * length )` |
| [`archive\File_Read`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L49) | `WRes File_Read ( CSzFile * p , void * data , size_t * size )` |
| [`archive\File_Seek`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L54) | `WRes File_Seek ( CSzFile * p , Int64 * pos , ESzSeek origin )` |
| [`archive\File_Write`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L52) | `WRes File_Write ( CSzFile * p , const void * data , size_t * size )` |
| [`archive\InFile_Open`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L39) | `WRes InFile_Open ( CSzFile * p , const char * name )` |
| [`archive\InFile_OpenW`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L43) | `WRes InFile_OpenW ( CSzFile * p , const WCHAR * name )` |
| [`archive\OutFile_Open`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L40) | `WRes OutFile_Open ( CSzFile * p , const char * name )` |
| [`archive\OutFile_OpenW`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L44) | `WRes OutFile_OpenW ( CSzFile * p , const WCHAR * name )` |

#### `lzma_sdk/C/7zTypes.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\LookInStream_LookRead`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L402) | `SRes LookInStream_LookRead ( ILookInStreamPtr stream , void * buf , size_t * size )` |
| [`archive\LookInStream_Read`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L407) | `SRes LookInStream_Read ( ILookInStreamPtr stream , void * buf , size_t size )` |
| [`archive\LookInStream_Read2`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L406) | `SRes LookInStream_Read2 ( ILookInStreamPtr stream , void * buf , size_t size , SRes errorType )` |
| [`archive\LookInStream_SeekTo`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L403) | `SRes LookInStream_SeekTo ( ILookInStreamPtr stream , UInt64 offset )` |
| [`archive\LookToRead2_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L423) | `void LookToRead2_CreateVTable ( CLookToRead2 * p , int lookahead )` |
| [`archive\SecToLook_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L434) | `void SecToLook_CreateVTable ( CSecToLook * p )` |
| [`archive\SecToRead_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L444) | `void SecToRead_CreateVTable ( CSecToRead * p )` |
| [`archive\SeqInStream_ReadByte`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L355) | `SRes SeqInStream_ReadByte ( ISeqInStreamPtr stream , Byte * buf )` |
| [`archive\SeqInStream_ReadMax`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L351) | `SRes SeqInStream_ReadMax ( ISeqInStreamPtr stream , void * buf , size_t * processedSize )` |

#### `lzma_sdk/C/Aes.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\AesCbc_Decode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L48) | `void Z7_FASTCALL AesCbc_Decode ( UInt32 * ivAes , Byte * data , size_t numBlocks )` |
| [`archive\AesCbc_Decode_HW`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L52) | `void Z7_FASTCALL AesCbc_Decode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )` |
| [`archive\AesCbc_Decode_HW_256`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L55) | `void Z7_FASTCALL AesCbc_Decode_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )` |
| [`archive\AesCbc_Encode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L47) | `void Z7_FASTCALL AesCbc_Encode ( UInt32 * ivAes , Byte * data , size_t numBlocks )` |
| [`archive\AesCbc_Encode_HW`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L51) | `void Z7_FASTCALL AesCbc_Encode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )` |
| [`archive\AesCbc_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L28) | `void AesCbc_Init ( UInt32 * ivAes , const Byte * iv )` |
| [`archive\AesCtr_Code`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L49) | `void Z7_FASTCALL AesCtr_Code ( UInt32 * ivAes , Byte * data , size_t numBlocks )` |
| [`archive\AesCtr_Code_HW`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L53) | `void Z7_FASTCALL AesCtr_Code_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )` |
| [`archive\AesCtr_Code_HW_256`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L56) | `void Z7_FASTCALL AesCtr_Code_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )` |
| [`archive\AesGenTables`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L14) | `EXTERN_C_BEGIN void AesGenTables ( void )` |
| [`archive\Aes_SetKey_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L25) | `void Z7_FASTCALL Aes_SetKey_Dec ( UInt32 * aes , const Byte * key , unsigned keySize )` |
| [`archive\Aes_SetKey_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L24) | `void Z7_FASTCALL Aes_SetKey_Enc ( UInt32 * aes , const Byte * key , unsigned keySize )` |

#### `lzma_sdk/C/Alloc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\AlignOffsetAlloc_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L71) | `void AlignOffsetAlloc_CreateVTable ( CAlignOffsetAlloc * p )` |
| [`archive\BigAlloc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L53) | `void * BigAlloc ( size_t size )` |
| [`archive\BigFree`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L54) | `void BigFree ( void * address )` |
| [`archive\MidAlloc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L32) | `void * MidAlloc ( size_t size )` |
| [`archive\MidFree`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L33) | `void MidFree ( void * address )` |
| [`archive\MyAlloc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L21) | `EXTERN_C_BEGIN void * MyAlloc ( size_t size )` |
| [`archive\MyFree`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L22) | `void MyFree ( void * address )` |
| [`archive\MyRealloc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L23) | `void * MyRealloc ( void * address , size_t size )` |
| [`archive\z7_AlignedAlloc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L25) | `void * z7_AlignedAlloc ( size_t size )` |
| [`archive\z7_AlignedFree`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L26) | `void z7_AlignedFree ( void * p )` |
| [`archive\z7_LargePage_Set`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L51) | `void z7_LargePage_Set ( UInt32 flags , size_t pageSize , size_t threshold )` |

#### `lzma_sdk/C/Bcj2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Bcj2Dec_Decode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L122) | `SRes Bcj2Dec_Decode ( CBcj2Dec * p )` |
| [`archive\Bcj2Dec_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L114) | `void Bcj2Dec_Init ( CBcj2Dec * p )` |
| [`archive\Bcj2Enc_Encode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L302) | at exit: p->State < BCJ2\_NUM\_STREAMS : we need more buffer space for output stream (bufs\[p->State\] == lims\[p->State\]) p->State == BCJ2\_ENC\_STATE\_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2\_ENC\_STATE\_FINISHED : after fully encoded stream `void Bcj2Enc_Encode ( CBcj2Enc * p )` |
| [`archive\Bcj2Enc_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L291) | `void Bcj2Enc_Init ( CBcj2Enc * p )` |

#### `lzma_sdk/C/Bra.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\z7_BranchConvSt_X86_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L27) | `Byte * z7_BranchConvSt_X86_Dec ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )` |
| [`archive\z7_BranchConvSt_X86_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L28) | `Byte * z7_BranchConvSt_X86_Enc ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )` |
| [`archive\z7_BranchConv_ARM64_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34) | `Byte * z7_BranchConv_ARM64_Dec ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_ARM64_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34) | `Byte * z7_BranchConv_ARM64_Enc ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_ARMT_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36) | `Byte * z7_BranchConv_ARMT_Dec ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_ARMT_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36) | `Byte * z7_BranchConv_ARMT_Enc ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_ARM_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35) | `Byte * z7_BranchConv_ARM_Dec ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_ARM_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35) | `Byte * z7_BranchConv_ARM_Enc ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_IA64_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39) | `Byte * z7_BranchConv_IA64_Dec ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_IA64_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39) | `Byte * z7_BranchConv_IA64_Enc ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_PPC_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37) | `Byte * z7_BranchConv_PPC_Dec ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_PPC_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37) | `Byte * z7_BranchConv_PPC_Enc ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_RISCV_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40) | `Byte * z7_BranchConv_RISCV_Dec ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_RISCV_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40) | `Byte * z7_BranchConv_RISCV_Enc ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_SPARC_Dec`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38) | `Byte * z7_BranchConv_SPARC_Dec ( Byte * data , SizeT size , UInt32 pc )` |
| [`archive\z7_BranchConv_SPARC_Enc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38) | `Byte * z7_BranchConv_SPARC_Enc ( Byte * data , SizeT size , UInt32 pc )` |

#### `lzma_sdk/C/CpuArch.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\CPU_IsSupported_AES`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L679) | `BoolInt CPU_IsSupported_AES ( void )` |
| [`archive\CPU_IsSupported_AVX`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L680) | `BoolInt CPU_IsSupported_AVX ( void )` |
| [`archive\CPU_IsSupported_AVX2`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L681) | `BoolInt CPU_IsSupported_AVX2 ( void )` |
| [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L682) | `BoolInt CPU_IsSupported_AVX512F_AVX512VL ( void )` |
| [`archive\CPU_IsSupported_CMOV`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L684) | `BoolInt CPU_IsSupported_CMOV ( void )` |
| [`archive\CPU_IsSupported_CRC32`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695) | `BoolInt CPU_IsSupported_CRC32 ( void )` |
| [`archive\CPU_IsSupported_CRYPTO`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L699) | `BoolInt CPU_IsSupported_CRYPTO ( void )` |
| [`archive\CPU_IsSupported_NEON`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L696) | `BoolInt CPU_IsSupported_NEON ( void )` |
| [`archive\CPU_IsSupported_PageGB`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L691) | `BoolInt CPU_IsSupported_PageGB ( void )` |
| [`archive\CPU_IsSupported_SHA`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689) | `BoolInt CPU_IsSupported_SHA ( void )` |
| [`archive\CPU_IsSupported_SHA1`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704) | `BoolInt CPU_IsSupported_SHA1 ( void )` |
| [`archive\CPU_IsSupported_SHA2`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705) | `BoolInt CPU_IsSupported_SHA2 ( void )` |
| [`archive\CPU_IsSupported_SHA512`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690) | `BoolInt CPU_IsSupported_SHA512 ( void )` |
| [`archive\CPU_IsSupported_SSE`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L685) | `BoolInt CPU_IsSupported_SSE ( void )` |
| [`archive\CPU_IsSupported_SSE2`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L686) | `BoolInt CPU_IsSupported_SSE2 ( void )` |
| [`archive\CPU_IsSupported_SSE41`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L688) | `BoolInt CPU_IsSupported_SSE41 ( void )` |
| [`archive\CPU_IsSupported_SSSE3`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L687) | `BoolInt CPU_IsSupported_SSSE3 ( void )` |
| [`archive\CPU_IsSupported_VAES_AVX2`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L683) | `BoolInt CPU_IsSupported_VAES_AVX2 ( void )` |
| [`archive\z7_sysctlbyname_Get`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L713) | `int z7_sysctlbyname_Get ( const char * name , void * buf , size_t * bufSize )` |
| [`archive\z7_sysctlbyname_Get_UInt32`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L714) | `int z7_sysctlbyname_Get_UInt32 ( const char * name , UInt32 * val )` |
| [`archive\z7_x86_cpuid`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L671) | `EXTERN_C_BEGIN void Z7_FASTCALL z7_x86_cpuid ( UInt32 a [ 4 ] , UInt32 function )` |
| [`archive\z7_x86_cpuid_GetMaxFunc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L672) | `UInt32 Z7_FASTCALL z7_x86_cpuid_GetMaxFunc ( void )` |

#### `lzma_sdk/C/Delta.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Delta_Decode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L15) | `void Delta_Decode ( Byte * state , unsigned delta , Byte * data , SizeT size )` |
| [`archive\Delta_Encode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L14) | `void Delta_Encode ( Byte * state , unsigned delta , Byte * data , SizeT size )` |
| [`archive\Delta_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L13) | `EXTERN_C_BEGIN void Delta_Init ( Byte * state )` |

#### `lzma_sdk/C/DllSecur.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\LoadSecurityDlls`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L14) | `void LoadSecurityDlls ( void )` |
| [`archive\My_SetDefaultDllDirectories`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L13) | `EXTERN_C_BEGIN void My_SetDefaultDllDirectories ( void )` |

#### `lzma_sdk/C/LzFind.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Bt3Zip_MatchFinder_GetMatches`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L150) | `UInt32 * Bt3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )` |
| [`archive\Bt3Zip_MatchFinder_Skip`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L153) | `void Bt3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )` |
| [`archive\GetMatchesSpec1`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L117) | `UInt32 * GetMatchesSpec1 ( UInt32 lenLimit , UInt32 curMatch , UInt32 pos , const Byte * buffer , CLzRef * son , size_t _cyclicBufferPos , UInt32 _cyclicBufferSize , UInt32 _cutValue , UInt32 * distances , UInt32 maxLen )` |
| [`archive\Hc3Zip_MatchFinder_GetMatches`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L151) | `UInt32 * Hc3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )` |
| [`archive\Hc3Zip_MatchFinder_Skip`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L154) | `void Hc3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )` |
| [`archive\LzFindPrepare`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L156) | `void LzFindPrepare ( void )` |
| [`archive\MatchFinder_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L72) | `void MatchFinder_Construct ( CMatchFinder * p )` |
| [`archive\MatchFinder_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L99) | `int MatchFinder_Create ( CMatchFinder * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )` |
| [`archive\MatchFinder_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L142) | `void MatchFinder_CreateVTable ( CMatchFinder * p , IMatchFinder2 * vTable )` |
| [`archive\MatchFinder_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L102) | `void MatchFinder_Free ( CMatchFinder * p , ISzAllocPtr alloc )` |
| [`archive\MatchFinder_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L148) | `void MatchFinder_Init ( void * p )` |
| [`archive\MatchFinder_Init_4`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L146) | `void MatchFinder_Init_4 ( CMatchFinder * p )` |
| [`archive\MatchFinder_Init_HighHash`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L145) | `void MatchFinder_Init_HighHash ( CMatchFinder * p )` |
| [`archive\MatchFinder_Init_LowHash`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L144) | `void MatchFinder_Init_LowHash ( CMatchFinder * p )` |
| [`archive\MatchFinder_MoveBlock`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L69) | `void MatchFinder_MoveBlock ( CMatchFinder * p )` |
| [`archive\MatchFinder_NeedMove`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L67) | `int MatchFinder_NeedMove ( CMatchFinder * p )` |
| [`archive\MatchFinder_Normalize3`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L103) | `void MatchFinder_Normalize3 ( UInt32 subValue , CLzRef * items , size_t numItems )` |
| [`archive\MatchFinder_ReadIfRequired`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L70) | `void MatchFinder_ReadIfRequired ( CMatchFinder * p )` |

#### `lzma_sdk/C/LzFindMt.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\MatchFinderMt_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L101) | `void MatchFinderMt_Construct ( CMatchFinderMt * p )` |
| [`archive\MatchFinderMt_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L104) | `SRes MatchFinderMt_Create ( CMatchFinderMt * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )` |
| [`archive\MatchFinderMt_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L106) | `void MatchFinderMt_CreateVTable ( CMatchFinderMt * p , IMatchFinder2 * vTable )` |
| [`archive\MatchFinderMt_Destruct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L102) | `void MatchFinderMt_Destruct ( CMatchFinderMt * p , ISzAllocPtr alloc )` |
| [`archive\MatchFinderMt_InitMt`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L109) | `SRes MatchFinderMt_InitMt ( CMatchFinderMt * p )` |
| [`archive\MatchFinderMt_ReleaseStream`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L110) | `void MatchFinderMt_ReleaseStream ( CMatchFinderMt * p )` |

#### `lzma_sdk/C/Lzma2Dec.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Lzma2Dec_Allocate`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L31) | `SRes Lzma2Dec_Allocate ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )` |
| [`archive\Lzma2Dec_AllocateProbs`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L30) | `SRes Lzma2Dec_AllocateProbs ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )` |
| [`archive\Lzma2Dec_DecodeToBuf`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L52) | `SRes Lzma2Dec_DecodeToBuf ( CLzma2Dec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )` |
| [`archive\Lzma2Dec_DecodeToDic`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L49) | `SRes Lzma2Dec_DecodeToDic ( CLzma2Dec * p , SizeT dicLimit , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )` |
| [`archive\Lzma2Dec_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L32) | `void Lzma2Dec_Init ( CLzma2Dec * p )` |
| [`archive\Lzma2Dec_Parse`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L79) | `ELzma2ParseStatus Lzma2Dec_Parse ( CLzma2Dec * p , SizeT outSize , const Byte * src , SizeT * srcLen , int checkFinishBlock )` |
| [`archive\Lzma2Decode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L116) | `SRes Lzma2Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , Byte prop , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )` |

#### `lzma_sdk/C/Lzma2DecMt.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Lzma2DecMtProps_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L25) | `void Lzma2DecMtProps_Init ( CLzma2DecMtProps * p )` |
| [`archive\Lzma2DecMt_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L45) | `CLzma2DecMtHandle Lzma2DecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )` |
| [`archive\Lzma2DecMt_Decode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L48) | `SRes Lzma2DecMt_Decode ( CLzma2DecMtHandle p , Byte prop , const CLzma2DecMtProps * props , ISeqOutStreamPtr outStream , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream , UInt64 * inProcessed , int * isMT , ICompressProgressPtr progress )` |
| [`archive\Lzma2DecMt_Destroy`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L46) | `void Lzma2DecMt_Destroy ( CLzma2DecMtHandle p )` |
| [`archive\Lzma2DecMt_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L68) | `SRes Lzma2DecMt_Init ( CLzma2DecMtHandle pp , Byte prop , const CLzma2DecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream )` |
| [`archive\Lzma2DecMt_Read`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L74) | `SRes Lzma2DecMt_Read ( CLzma2DecMtHandle pp , Byte * data , size_t * outSize , UInt64 * inStreamProcessed )` |

#### `lzma_sdk/C/Lzma2Enc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Lzma2EncProps_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L24) | `void Lzma2EncProps_Init ( CLzma2EncProps * p )` |
| [`archive\Lzma2EncProps_Normalize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L25) | `void Lzma2EncProps_Normalize ( CLzma2EncProps * p )` |
| [`archive\Lzma2Enc_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L44) | `CLzma2EncHandle Lzma2Enc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )` |
| [`archive\Lzma2Enc_Destroy`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L45) | `void Lzma2Enc_Destroy ( CLzma2EncHandle p )` |
| [`archive\Lzma2Enc_Encode2`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L49) | `SRes Lzma2Enc_Encode2 ( CLzma2EncHandle p , ISeqOutStreamPtr outStream , Byte * outBuf , size_t * outBufSize , ISeqInStreamPtr inStream , const Byte * inData , size_t inDataSize , ICompressProgressPtr progress )` |
| [`archive\Lzma2Enc_SetDataSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L47) | `void Lzma2Enc_SetDataSize ( CLzma2EncHandle p , UInt64 expectedDataSiize )` |
| [`archive\Lzma2Enc_SetProps`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L46) | `SRes Lzma2Enc_SetProps ( CLzma2EncHandle p , const CLzma2EncProps * props )` |
| [`archive\Lzma2Enc_WriteProperties`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L48) | `Byte Lzma2Enc_WriteProperties ( CLzma2EncHandle p )` |

#### `lzma_sdk/C/Lzma86.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Lzma86_Decode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L107) | In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ\_OK - OK SZ\_ERROR\_DATA - Data error SZ\_ERROR\_MEM - Memory allocation error SZ\_ERROR\_UNSUPPORTED - unsupported file SZ\_ERROR\_INPUT\_EOF - it needs more bytes in input buffer `SRes Lzma86_Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen )` |
| [`archive\Lzma86_Encode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L71) | `SRes Lzma86_Encode ( Byte * dest , size_t * destLen , const Byte * src , size_t srcLen , int level , UInt32 dictSize , int filterMode )` |
| [`archive\Lzma86_GetUnpackSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L87) | In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ\_OK - OK SZ\_ERROR\_INPUT\_EOF - Error in headers `SRes Lzma86_GetUnpackSize ( const Byte * src , SizeT srcLen , UInt64 * unpackSize )` |

#### `lzma_sdk/C/LzmaDec.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\LzmaDec_Allocate`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L143) | `SRes LzmaDec_Allocate ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )` |
| [`archive\LzmaDec_AllocateProbs`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L140) | `SRes LzmaDec_AllocateProbs ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )` |
| [`archive\LzmaDec_DecodeToBuf`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L205) | `SRes LzmaDec_DecodeToBuf ( CLzmaDec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )` |
| [`archive\LzmaDec_DecodeToDic`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L188) | `SRes LzmaDec_DecodeToDic ( CLzmaDec * p , SizeT dicLimit , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )` |
| [`archive\LzmaDec_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L144) | `void LzmaDec_Free ( CLzmaDec * p , ISzAllocPtr alloc )` |
| [`archive\LzmaDec_FreeProbs`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L141) | `void LzmaDec_FreeProbs ( CLzmaDec * p , ISzAllocPtr alloc )` |
| [`archive\LzmaDec_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L79) | `void LzmaDec_Init ( CLzmaDec * p )` |
| [`archive\LzmaDecode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L231) | `SRes LzmaDecode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , const Byte * propData , unsigned propSize , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )` |
| [`archive\LzmaProps_Decode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L43) | LzmaProps\_Decode - decodes properties `SRes LzmaProps_Decode ( CLzmaProps * p , const Byte * data , unsigned size )` |

#### `lzma_sdk/C/LzmaEnc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\LzmaEncProps_GetDictSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L43) | `UInt32 LzmaEncProps_GetDictSize ( const CLzmaEncProps * props2 )` |
| [`archive\LzmaEncProps_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L41) | `void LzmaEncProps_Init ( CLzmaEncProps * p )` |
| [`archive\LzmaEncProps_Normalize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L42) | `void LzmaEncProps_Normalize ( CLzmaEncProps * p )` |
| [`archive\LzmaEnc_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L63) | `CLzmaEncHandle LzmaEnc_Create ( ISzAllocPtr alloc )` |
| [`archive\LzmaEnc_Destroy`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L64) | `void LzmaEnc_Destroy ( CLzmaEncHandle p , ISzAllocPtr alloc , ISzAllocPtr allocBig )` |
| [`archive\LzmaEnc_Encode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L71) | `SRes LzmaEnc_Encode ( CLzmaEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )` |
| [`archive\LzmaEnc_IsWriteEndMark`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L69) | `unsigned LzmaEnc_IsWriteEndMark ( CLzmaEncHandle p )` |
| [`archive\LzmaEnc_MemEncode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L73) | `SRes LzmaEnc_MemEncode ( CLzmaEncHandle p , Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )` |
| [`archive\LzmaEnc_SetDataSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L67) | `void LzmaEnc_SetDataSize ( CLzmaEncHandle p , UInt64 expectedDataSiize )` |
| [`archive\LzmaEnc_SetProps`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L66) | `SRes LzmaEnc_SetProps ( CLzmaEncHandle p , const CLzmaEncProps * props )` |
| [`archive\LzmaEnc_WriteProperties`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L68) | `SRes LzmaEnc_WriteProperties ( CLzmaEncHandle p , Byte * properties , SizeT * size )` |
| [`archive\LzmaEncode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L79) | `SRes LzmaEncode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , const CLzmaEncProps * props , Byte * propsEncoded , SizeT * propsSize , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )` |

#### `lzma_sdk/C/LzmaLib.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\LzmaCompress`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L103) | `EXTERN_C_BEGIN Z7_STDAPI LzmaCompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , size_t srcLen , unsigned char * outProps , size_t * outPropsSize , int level , unsigned dictSize , int lc , int lp , int pb , int fb , int numThreads )` |
| [`archive\LzmaUncompress`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L133) | `Z7_STDAPI LzmaUncompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , SizeT * srcLen , const unsigned char * props , size_t propsSize )` |

#### `lzma_sdk/C/MtCoder.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\MtCoder_Code`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L136) | `SRes MtCoder_Code ( CMtCoder * p )` |
| [`archive\MtCoder_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L134) | `void MtCoder_Construct ( CMtCoder * p )` |
| [`archive\MtCoder_Destruct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L135) | `void MtCoder_Destruct ( CMtCoder * p )` |
| [`archive\MtProgressThunk_CreateVTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L38) | `void MtProgressThunk_CreateVTable ( CMtProgressThunk * p )` |

#### `lzma_sdk/C/MtDec.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\MtDecThread_FreeInBufs`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L56) | `void MtDecThread_FreeInBufs ( CMtDecThread * t )` |
| [`archive\MtDec_Code`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L192) | MtDec\_Code() returns: SZ\_OK - in most cases MY\_SRes\_HRESULT\_FROM\_WRes(WRes\_error) - in case of unexpected error in threading function `SRes MtDec_Code ( CMtDec * p )` |
| [`archive\MtDec_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L183) | `void MtDec_Construct ( CMtDec * p )` |
| [`archive\MtDec_Destruct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L184) | `void MtDec_Destruct ( CMtDec * p )` |
| [`archive\MtDec_GetCrossBuff`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L193) | `Byte * MtDec_GetCrossBuff ( CMtDec * p )` |
| [`archive\MtDec_PrepareRead`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L195) | `int MtDec_PrepareRead ( CMtDec * p )` |
| [`archive\MtDec_Read`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L196) | `const Byte * MtDec_Read ( CMtDec * p , size_t * inLim )` |
| [`archive\MtProgress_GetError`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L36) | `SRes MtProgress_GetError ( CMtProgress * p )` |
| [`archive\MtProgress_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L33) | `void MtProgress_Init ( CMtProgress * p , ICompressProgressPtr progress )` |
| [`archive\MtProgress_ProgressAdd`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L35) | `SRes MtProgress_ProgressAdd ( CMtProgress * p , UInt64 inSize , UInt64 outSize )` |
| [`archive\MtProgress_Progress_ST`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L34) | `SRes MtProgress_Progress_ST ( CMtProgress * p )` |
| [`archive\MtProgress_SetError`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L37) | `void MtProgress_SetError ( CMtProgress * p , SRes res )` |

#### `lzma_sdk/C/Ppmd7.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Ppmd7_Alloc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L107) | `BoolInt Ppmd7_Alloc ( CPpmd7 * p , UInt32 size , ISzAllocPtr alloc )` |
| [`archive\Ppmd7_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L106) | `void Ppmd7_Construct ( CPpmd7 * p )` |
| [`archive\Ppmd7_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L108) | `void Ppmd7_Free ( CPpmd7 * p , ISzAllocPtr alloc )` |
| [`archive\Ppmd7_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L109) | `void Ppmd7_Init ( CPpmd7 * p , unsigned maxOrder )` |
| [`archive\Ppmd7_MakeEscFreq`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L135) | `CPpmd_See * Ppmd7_MakeEscFreq ( CPpmd7 * p , unsigned numMasked , UInt32 * scale )` |
| [`archive\Ppmd7_Update1`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L119) | `void Ppmd7_Update1 ( CPpmd7 * p )` |
| [`archive\Ppmd7_Update1_0`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L120) | `void Ppmd7_Update1_0 ( CPpmd7 * p )` |
| [`archive\Ppmd7_Update2`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L121) | `void Ppmd7_Update2 ( CPpmd7 * p )` |
| [`archive\Ppmd7a_DecodeSymbol`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L163) | `int Ppmd7a_DecodeSymbol ( CPpmd7 * p )` |
| [`archive\Ppmd7a_RangeDec_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L161) | `BoolInt Ppmd7a_RangeDec_Init ( CPpmd7_RangeDec * p )` |
| [`archive\Ppmd7z_DecodeSymbol`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L168) | `int Ppmd7z_DecodeSymbol ( CPpmd7 * p )` |
| [`archive\Ppmd7z_EncodeSymbols`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L177) | `void Ppmd7z_EncodeSymbols ( CPpmd7 * p , const Byte * buf , const Byte * lim )` |
| [`archive\Ppmd7z_Flush_RangeEnc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L175) | `void Ppmd7z_Flush_RangeEnc ( CPpmd7 * p )` |
| [`archive\Ppmd7z_Init_RangeEnc`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L174) | `void Ppmd7z_Init_RangeEnc ( CPpmd7 * p )` |
| [`archive\Ppmd7z_RangeDec_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L166) | `BoolInt Ppmd7z_RangeDec_Init ( CPpmd7_RangeDec * p )` |

#### `lzma_sdk/C/Sha256.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Sha256Prepare`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82) | `void Sha256Prepare ( void )` |
| [`archive\Sha256_Final`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70) | `void Sha256_Final ( CSha256 * p , Byte * digest )` |
| [`archive\Sha256_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68) | `void Sha256_Init ( CSha256 * p )` |
| [`archive\Sha256_InitState`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67) | `void Sha256_InitState ( CSha256 * p )` |
| [`archive\Sha256_SetFunction`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65) | `BoolInt Sha256_SetFunction ( CSha256 * p , unsigned algo )` |
| [`archive\Sha256_Update`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69) | `void Sha256_Update ( CSha256 * p , const Byte * data , size_t size )` |

#### `lzma_sdk/C/Sort.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\HeapSort`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L11) | `EXTERN_C_BEGIN void Z7_FASTCALL HeapSort ( UInt32 * p , size_t size )` |

#### `lzma_sdk/C/SwapBytes.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\z7_SwapBytes2`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L11) | `EXTERN_C_BEGIN void z7_SwapBytes2 ( UInt16 * data , size_t numItems )` |
| [`archive\z7_SwapBytes4`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L12) | `void z7_SwapBytes4 ( UInt32 * data , size_t numItems )` |
| [`archive\z7_SwapBytesPrepare`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L13) | `void z7_SwapBytesPrepare ( void )` |

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
