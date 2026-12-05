# Файлы матриц

[Все группы операторов](../operators.ru.md)

Группа: `document\matrix`.

<a id="library-knowledge-extra-matio"></a>
## matio

Чтение и запись массивов MATLAB MAT с явными размерностями и типом элементов.

[Справка библиотеки](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3) · [Каталог операций](../../docs/core_catalog/catalog/knowledge_extra_matio.lmx)

### Пример

Преобразование индексов [2,3] с нумерацией от 1 в массиве [2,3] в линейное смещение 5 с нумерацией от 0.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_knowledge_extra_matio\capi_4b7870784a51d670(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `rank` | `2` — Number of dimensions. |
| `dims` | Readable native int array \[2,3\]. |
| `subs` | Readable native int array \[2,3\], using MATIO one-based multidimensional subscripts. |

Условия примера:

- The retained signature carries EXTERN in its type and exposes NativeValue; admit a native int projection instead of treating the wrapper as an integer.

В проверке примера ожидается: `5`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\matrix\Mat_CalcSingleSubscript`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L343) | `EXTERN int Mat_CalcSingleSubscript ( int rank , const int * dims , const int * subs )` |
| [`document\matrix\Mat_CalcSingleSubscript2`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L344) | `EXTERN int Mat_CalcSingleSubscript2 ( int rank , const size_t * dims , const size_t * subs , size_t * index )` |
| [`document\matrix\Mat_CalcSubscripts`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L346) | `EXTERN int * Mat_CalcSubscripts ( int rank , const int * dims , int index )` |
| [`document\matrix\Mat_CalcSubscripts2`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L347) | `EXTERN size_t * Mat_CalcSubscripts2 ( int rank , const size_t * dims , size_t index )` |
| [`document\matrix\Mat_Close`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L276) | `EXTERN int Mat_Close ( mat_t * mat )` |
| [`document\matrix\Mat_CreateVer`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L275) | `EXTERN mat_t * Mat_CreateVer ( const char * matname , const char * hdr_str , enum mat_ft mat_file_ver )` |
| [`document\matrix\Mat_Critical`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L257) | `EXTERN void Mat_Critical ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1` |
| [`document\matrix\Mat_DebugMessage`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L266) | `EXTERN int Mat_DebugMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2` |
| [`document\matrix\Mat_Error`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L258) | `EXTERN MATIO_NORETURN void Mat_Error ( const char * format , ... ) MATIO_NORETURNATTR MATIO_FORMATATTR_PRINTF1` |
| [`document\matrix\Mat_GetDir`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L282) | `EXTERN char * const * Mat_GetDir ( mat_t * mat , size_t * n )` |
| [`document\matrix\Mat_GetFileAccessMode`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L278) | `EXTERN enum mat_acc Mat_GetFileAccessMode ( const mat_t * mat )` |
| [`document\matrix\Mat_GetFilename`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L279) | `EXTERN const char * Mat_GetFilename ( const mat_t * mat )` |
| [`document\matrix\Mat_GetHeader`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L280) | `EXTERN const char * Mat_GetHeader ( const mat_t * mat )` |
| [`document\matrix\Mat_GetLibraryVersion`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L252) | `EXTERN void Mat_GetLibraryVersion ( int * major , int * minor , int * release )` |
| [`document\matrix\Mat_GetVersion`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L281) | `EXTERN enum mat_ft Mat_GetVersion ( const mat_t * mat )` |
| [`document\matrix\Mat_Help`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L260) | `EXTERN MATIO_NORETURN void Mat_Help ( const char * helpstr [ ] )` |
| [`document\matrix\Mat_LogClose`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L262) | `EXTERN int Mat_LogClose ( void )` |
| [`document\matrix\Mat_LogInit`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L261) | `EXTERN int Mat_LogInit ( const char * prog_name )` |
| [`document\matrix\Mat_LogInitFunc`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L263) | `EXTERN int Mat_LogInitFunc ( const char * prog_name , void ( * log_func ) ( int log_level , const char * message ) )` |
| [`document\matrix\Mat_Message`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L265) | `EXTERN int Mat_Message ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1` |
| [`document\matrix\Mat_Open`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L277) | `EXTERN mat_t * Mat_Open ( const char * matname , int mode )` |
| [`document\matrix\Mat_Rewind`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L283) | `EXTERN int Mat_Rewind ( mat_t * mat )` |
| [`document\matrix\Mat_SetDebug`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L256) | `EXTERN int Mat_SetDebug ( int d )` |
| [`document\matrix\Mat_SetVerbose`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L255) | `EXTERN int Mat_SetVerbose ( int verb , int s )` |
| [`document\matrix\Mat_SizeOf`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L269) | `EXTERN size_t Mat_SizeOf ( enum matio_types data_type )` |
| [`document\matrix\Mat_SizeOfClass`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L270) | `EXTERN size_t Mat_SizeOfClass ( int class_type )` |
| [`document\matrix\Mat_VarAddStructField`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L304) | `EXTERN int Mat_VarAddStructField ( matvar_t * matvar , const char * fieldname )` |
| [`document\matrix\Mat_VarCalloc`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L286) | `EXTERN matvar_t * Mat_VarCalloc ( void )` |
| [`document\matrix\Mat_VarCreate`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L287) | `EXTERN matvar_t * Mat_VarCreate ( const char * name , enum matio_classes class_type , enum matio_types data_type , int rank , const size_t * dims , const void * data , int opt )` |
| [`document\matrix\Mat_VarCreateStruct`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L290) | `EXTERN MATIO_DEPRECATED matvar_t * Mat_VarCreateStruct ( const char * name , int rank , const size_t * dims , const char * const * fields , unsigned nfields )` |
| [`document\matrix\Mat_VarCreateStruct2`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L293) | `EXTERN matvar_t * Mat_VarCreateStruct2 ( const char * name , int rank , const size_t * dims , const char * const * fields )` |
| [`document\matrix\Mat_VarDelete`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L295) | `EXTERN int Mat_VarDelete ( mat_t * mat , const char * name )` |
| [`document\matrix\Mat_VarDuplicate`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L296) | `EXTERN matvar_t * Mat_VarDuplicate ( const matvar_t * in , int opt )` |
| [`document\matrix\Mat_VarFree`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L297) | `EXTERN void Mat_VarFree ( matvar_t * matvar )` |
| [`document\matrix\Mat_VarGetCell`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L298) | `EXTERN matvar_t * Mat_VarGetCell ( const matvar_t * matvar , int index )` |
| [`document\matrix\Mat_VarGetCells`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L299) | `EXTERN matvar_t * * Mat_VarGetCells ( const matvar_t * matvar , const int * start , const int * stride , const int * edge )` |
| [`document\matrix\Mat_VarGetCellsLinear`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L301) | `EXTERN matvar_t * * Mat_VarGetCellsLinear ( const matvar_t * matvar , int start , int stride , int edge )` |
| [`document\matrix\Mat_VarGetClassName`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L317) | `EXTERN const char * Mat_VarGetClassName ( const matvar_t * matvar )` |
| [`document\matrix\Mat_VarGetNumberOfFields`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L303) | `EXTERN unsigned Mat_VarGetNumberOfFields ( const matvar_t * matvar )` |
| [`document\matrix\Mat_VarGetSize`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L302) | `EXTERN size_t Mat_VarGetSize ( const matvar_t * matvar )` |
| [`document\matrix\Mat_VarGetStructField`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L310) | `EXTERN matvar_t * Mat_VarGetStructField ( const matvar_t * matvar , void * name_or_index , int opt , int index )` |
| [`document\matrix\Mat_VarGetStructFieldByIndex`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L306) | `EXTERN matvar_t * Mat_VarGetStructFieldByIndex ( const matvar_t * matvar , size_t field_index , size_t index )` |
| [`document\matrix\Mat_VarGetStructFieldByName`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L308) | `EXTERN matvar_t * Mat_VarGetStructFieldByName ( const matvar_t * matvar , const char * field_name , size_t index )` |
| [`document\matrix\Mat_VarGetStructFieldnames`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L305) | `EXTERN char * const * Mat_VarGetStructFieldnames ( const matvar_t * matvar )` |
| [`document\matrix\Mat_VarGetStructs`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L312) | `EXTERN matvar_t * Mat_VarGetStructs ( const matvar_t * matvar , const int * start , const int * stride , const int * edge , int copy_fields )` |
| [`document\matrix\Mat_VarGetStructsLinear`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L314) | `EXTERN matvar_t * Mat_VarGetStructsLinear ( const matvar_t * matvar , int start , int stride , int edge , int copy_fields )` |
| [`document\matrix\Mat_VarPrint`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L316) | `EXTERN void Mat_VarPrint ( const matvar_t * matvar , int printdata )` |
| [`document\matrix\Mat_VarRead`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L318) | `EXTERN matvar_t * Mat_VarRead ( mat_t * mat , const char * name )` |
| [`document\matrix\Mat_VarReadData`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L319) | `EXTERN int Mat_VarReadData ( mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )` |
| [`document\matrix\Mat_VarReadDataAll`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L321) | `EXTERN int Mat_VarReadDataAll ( mat_t * mat , matvar_t * matvar )` |
| [`document\matrix\Mat_VarReadDataLinear`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L322) | `EXTERN int Mat_VarReadDataLinear ( mat_t * mat , matvar_t * matvar , void * data , int start , int stride , int edge )` |
| [`document\matrix\Mat_VarReadInfo`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L324) | `EXTERN matvar_t * Mat_VarReadInfo ( mat_t * mat , const char * name )` |
| [`document\matrix\Mat_VarReadNext`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L325) | `EXTERN matvar_t * Mat_VarReadNext ( mat_t * mat )` |
| [`document\matrix\Mat_VarReadNextInfo`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L327) | `EXTERN matvar_t * Mat_VarReadNextInfo ( mat_t * mat )` |
| [`document\matrix\Mat_VarReadNextInfoPredicate`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L328) | `EXTERN matvar_t * Mat_VarReadNextInfoPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )` |
| [`document\matrix\Mat_VarReadNextPredicate`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L326) | `EXTERN matvar_t * Mat_VarReadNextPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )` |
| [`document\matrix\Mat_VarSetCell`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L330) | `EXTERN matvar_t * Mat_VarSetCell ( matvar_t * matvar , int index , matvar_t * cell )` |
| [`document\matrix\Mat_VarSetStructFieldByIndex`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L331) | `EXTERN matvar_t * Mat_VarSetStructFieldByIndex ( matvar_t * matvar , size_t field_index , size_t index , matvar_t * field )` |
| [`document\matrix\Mat_VarSetStructFieldByName`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L333) | `EXTERN matvar_t * Mat_VarSetStructFieldByName ( matvar_t * matvar , const char * field_name , size_t index , matvar_t * field )` |
| [`document\matrix\Mat_VarWrite`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L335) | `EXTERN int Mat_VarWrite ( mat_t * mat , matvar_t * matvar , enum matio_compression compress )` |
| [`document\matrix\Mat_VarWriteAppend`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L336) | `EXTERN int Mat_VarWriteAppend ( mat_t * mat , matvar_t * matvar , enum matio_compression compress , int dim )` |
| [`document\matrix\Mat_VarWriteData`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L339) | `EXTERN int Mat_VarWriteData ( const mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )` |
| [`document\matrix\Mat_VarWriteInfo`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L338) | `EXTERN int Mat_VarWriteInfo ( const mat_t * mat , matvar_t * matvar )` |
| [`document\matrix\Mat_VerbMessage`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L267) | `EXTERN int Mat_VerbMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2` |
| [`document\matrix\Mat_Warning`](../../third_party/lmx_c99_compact/vendor/matio/src/matio.h#L268) | `EXTERN void Mat_Warning ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1` |

[Все группы операторов](../operators.ru.md)
