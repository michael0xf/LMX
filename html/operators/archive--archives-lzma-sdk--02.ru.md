# LZMA SDK — lzma_sdk/C/Threads.h … lzma_sdk/C/XzEnc.h

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

<a id="library-archives-lzma-sdk"></a>
## LZMA SDK

Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. Объекты кодека используют выбранные вызывающим аллокаторы и явную инициализацию.

[Справка библиотеки](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) · [Каталог операций](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `lzma_sdk/C/Threads.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\AutoResetEvent_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L173) | `WRes AutoResetEvent_Create ( CAutoResetEvent * p , int signaled )` |
| [`archive\AutoResetEvent_CreateNotSignaled`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L174) | `WRes AutoResetEvent_CreateNotSignaled ( CAutoResetEvent * p )` |
| [`archive\AutoResetEvent_OptCreate_And_Reset`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L256) | `WRes AutoResetEvent_OptCreate_And_Reset ( CAutoResetEvent * p )` |
| [`archive\CriticalSection_Delete`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L247) | `void CriticalSection_Delete ( CCriticalSection * cs )` |
| [`archive\CriticalSection_Enter`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L248) | `void CriticalSection_Enter ( CCriticalSection * cs )` |
| [`archive\CriticalSection_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L187) | `WRes CriticalSection_Init ( CCriticalSection * p )` |
| [`archive\CriticalSection_Leave`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L249) | `void CriticalSection_Leave ( CCriticalSection * cs )` |
| [`archive\Event_Close`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L218) | `WRes Event_Close ( CEvent * p )` |
| [`archive\Event_Reset`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L170) | `WRes Event_Reset ( CEvent * p )` |
| [`archive\Event_Set`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L169) | `WRes Event_Set ( CEvent * p )` |
| [`archive\Event_Wait`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L217) | `WRes Event_Wait ( CEvent * p )` |
| [`archive\HandlePtr_Close`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L41) | `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes HandlePtr_Close ( HANDLE * h )` |
| [`archive\Handle_WaitObject`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L42) | `WRes Handle_WaitObject ( HANDLE h )` |
| [`archive\InterlockedDecrement`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L252) | `LONG InterlockedDecrement ( LONG volatile * addend )` |
| [`archive\InterlockedIncrement`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L251) | `LONG InterlockedIncrement ( LONG volatile * addend )` |
| [`archive\ManualResetEvent_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L171) | `WRes ManualResetEvent_Create ( CManualResetEvent * p , int signaled )` |
| [`archive\ManualResetEvent_CreateNotSignaled`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L172) | `WRes ManualResetEvent_CreateNotSignaled ( CManualResetEvent * p )` |
| [`archive\Semaphore_Close`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L238) | `WRes Semaphore_Close ( CSemaphore * p )` |
| [`archive\Semaphore_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L181) | `WRes Semaphore_Create ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )` |
| [`archive\Semaphore_OptCreateInit`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L182) | `WRes Semaphore_OptCreateInit ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )` |
| [`archive\Semaphore_Release1`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L184) | `WRes Semaphore_Release1 ( CSemaphore * p )` |
| [`archive\Semaphore_ReleaseN`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L183) | `WRes Semaphore_ReleaseN ( CSemaphore * p , UInt32 num )` |
| [`archive\Semaphore_Wait`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L237) | `WRes Semaphore_Wait ( CSemaphore * p )` |
| [`archive\ThreadNextGroup_GetNext`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L157) | `unsigned ThreadNextGroup_GetNext ( CThreadNextGroup * p )` |
| [`archive\ThreadNextGroup_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L156) | `void ThreadNextGroup_Init ( CThreadNextGroup * p , unsigned numGroups , unsigned startGroup )` |
| [`archive\Thread_Close`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L83) | `WRes Thread_Close ( CThread * p )` |
| [`archive\Thread_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L138) | `WRes Thread_Create ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param )` |
| [`archive\Thread_Create_With_Affinity`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L139) | `WRes Thread_Create_With_Affinity ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , CAffinityMask affinity )` |
| [`archive\Thread_Create_With_CpuSet`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L147) | `WRes Thread_Create_With_CpuSet ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , const CCpuSet * cpuSet )` |
| [`archive\Thread_Create_With_Group`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L143) | `WRes Thread_Create_With_Group ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , unsigned group , CAffinityMask affinityMask )` |
| [`archive\Thread_Wait_Close`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L140) | `WRes Thread_Wait_Close ( CThread * p )` |

#### `lzma_sdk/C/Xz.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\XzBlock_Parse`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L58) | `SRes XzBlock_Parse ( CXzBlock * p , const Byte * header )` |
| [`archive\XzBlock_ReadHeader`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L59) | `SRes XzBlock_ReadHeader ( CXzBlock * p , ISeqInStreamPtr inStream , BoolInt * isIndex , UInt32 * headerSizeRes )` |
| [`archive\XzCheck_Final`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L97) | `int XzCheck_Final ( CXzCheck * p , Byte * digest )` |
| [`archive\XzCheck_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L95) | `void XzCheck_Init ( CXzCheck * p , unsigned mode )` |
| [`archive\XzCheck_Update`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L96) | `void XzCheck_Update ( CXzCheck * p , const void * data , size_t size )` |
| [`archive\XzDecMtProps_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L457) | `void XzDecMtProps_Init ( CXzDecMtProps * p )` |
| [`archive\XzDecMt_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L468) | `CXzDecMtHandle XzDecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )` |
| [`archive\XzDecMt_Decode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L527) | `SRes XzDecMt_Decode ( CXzDecMtHandle p , const CXzDecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , CXzStatInfo * stat , int * isMT , ICompressProgressPtr progress )` |
| [`archive\XzDecMt_Destroy`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L469) | `void XzDecMt_Destroy ( CXzDecMtHandle p )` |
| [`archive\XzFlags_GetCheckSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L104) | `unsigned XzFlags_GetCheckSize ( CXzStreamFlags f )` |
| [`archive\XzStatInfo_Clear`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L502) | `void XzStatInfo_Clear ( CXzStatInfo * p )` |
| [`archive\XzUnpacker_Code`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L365) | `SRes XzUnpacker_Code ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , int srcFinished , ECoderFinishMode finishMode , ECoderStatus * status )` |
| [`archive\XzUnpacker_CodeFull`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L369) | `SRes XzUnpacker_CodeFull ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ECoderFinishMode finishMode , ECoderStatus * status )` |
| [`archive\XzUnpacker_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L282) | `void XzUnpacker_Construct ( CXzUnpacker * p , ISzAllocPtr alloc )` |
| [`archive\XzUnpacker_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L285) | `void XzUnpacker_Free ( CXzUnpacker * p )` |
| [`archive\XzUnpacker_GetExtraSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L392) | XzUnpacker\_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ\_STATE\_STREAM\_HEADER) state or in (XZ\_STATE\_STREAM\_PADDING) state. `UInt64 XzUnpacker_GetExtraSize ( const CXzUnpacker * p )` |
| [`archive\XzUnpacker_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L283) | `void XzUnpacker_Init ( CXzUnpacker * p )` |
| [`archive\XzUnpacker_IsBlockFinished`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L408) | `BoolInt XzUnpacker_IsBlockFinished ( const CXzUnpacker * p )` |
| [`archive\XzUnpacker_IsStreamWasFinished`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L378) | `BoolInt XzUnpacker_IsStreamWasFinished ( const CXzUnpacker * p )` |
| [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L407) | `void XzUnpacker_PrepareToRandomBlockDecoding ( CXzUnpacker * p )` |
| [`archive\XzUnpacker_SetOutBuf`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L284) | `void XzUnpacker_SetOutBuf ( CXzUnpacker * p , Byte * outBuf , size_t outBufSize )` |
| [`archive\Xz_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L125) | `void Xz_Construct ( CXzStream * p )` |
| [`archive\Xz_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L126) | `void Xz_Free ( CXzStream * p , ISzAllocPtr alloc )` |
| [`archive\Xz_GetPackSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L131) | `UInt64 Xz_GetPackSize ( const CXzStream * p )` |
| [`archive\Xz_GetUnpackSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L130) | `UInt64 Xz_GetUnpackSize ( const CXzStream * p )` |
| [`archive\Xz_ParseHeader`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L106) | `SRes Xz_ParseHeader ( CXzStreamFlags * p , const Byte * buf )` |
| [`archive\Xz_ReadHeader`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L107) | `SRes Xz_ReadHeader ( CXzStreamFlags * p , ISeqInStreamPtr inStream )` |
| [`archive\Xz_ReadVarInt`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L24) | `EXTERN_C_BEGIN unsigned Xz_ReadVarInt ( const Byte * p , size_t maxSize , UInt64 * value )` |
| [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L198) | `SRes Xz_StateCoder_Bc_SetFromMethod_Func ( IStateCoder * p , UInt64 id , Xz_Func_BcFilterStateBase_Filter func , ISzAllocPtr alloc )` |
| [`archive\Xz_WriteVarInt`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L25) | `unsigned Xz_WriteVarInt ( Byte * buf , UInt64 v )` |
| [`archive\Xzs_Construct`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L141) | `void Xzs_Construct ( CXzs * p )` |
| [`archive\Xzs_Free`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L142) | `void Xzs_Free ( CXzs * p , ISzAllocPtr alloc )` |
| [`archive\Xzs_GetNumBlocks`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L149) | `UInt64 Xzs_GetNumBlocks ( const CXzs * p )` |
| [`archive\Xzs_GetUnpackSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L150) | `UInt64 Xzs_GetUnpackSize ( const CXzs * p )` |
| [`archive\Xzs_ReadBackward`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L147) | Xzs\_ReadBackward() must be called for empty CXzs object. `SRes Xzs_ReadBackward ( CXzs * p , ILookInStreamPtr inStream , Int64 * startOffset , ICompressProgressPtr progress , ISzAllocPtr alloc )` |

#### `lzma_sdk/C/XzCrc64.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\Crc64GenerateTable`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15) | `EXTERN_C_BEGIN void Z7_FASTCALL Crc64GenerateTable ( void )` |
| [`archive\Crc64Update`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21) | `UInt64 Z7_FASTCALL Crc64Update ( UInt64 crc , const void * data , size_t size )` |

#### `lzma_sdk/C/XzEnc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\XzEnc_Create`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L49) | `CXzEncHandle XzEnc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )` |
| [`archive\XzEnc_Destroy`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L50) | `void XzEnc_Destroy ( CXzEncHandle p )` |
| [`archive\XzEnc_Encode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L53) | `SRes XzEnc_Encode ( CXzEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress )` |
| [`archive\XzEnc_SetDataSize`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L52) | `void XzEnc_SetDataSize ( CXzEncHandle p , UInt64 expectedDataSiize )` |
| [`archive\XzEnc_SetProps`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L51) | `SRes XzEnc_SetProps ( CXzEncHandle p , const CXzProps * props )` |
| [`archive\XzFilterProps_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L26) | `void XzFilterProps_Init ( CXzFilterProps * p )` |
| [`archive\XzProps_Init`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L43) | `void XzProps_Init ( CXzProps * p )` |
| [`archive\Xz_Encode`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L55) | `SRes Xz_Encode ( ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , const CXzProps * props , ICompressProgressPtr progress )` |
| [`archive\Xz_EncodeEmpty`](../../third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L58) | `SRes Xz_EncodeEmpty ( ISeqOutStreamPtr outStream )` |

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
