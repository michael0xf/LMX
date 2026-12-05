# Matrix files

Matrix files — the Matio library.

[All operator groups](../operators.en.md)

Group: `document\matrix`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Matio | [Help](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3) | Read and write MATLAB MAT arrays with explicit dimension and element-type information. |

## Contents

- [Variables and their descriptions](#purpose-variables)
- [Files and options](#purpose-files)

<a id="purpose-variables"></a>
## Variables and their descriptions

A MAT variable stores type, dimensions and data. Cells and structs contain nested values; metadata reads can inspect shape before loading contents.

- `document\matrix\Mat_VarAddStructField`
- `document\matrix\Mat_VarCalloc`
- `document\matrix\Mat_VarCreate`
- `document\matrix\Mat_VarCreateStruct`
- `document\matrix\Mat_VarCreateStruct2`
- `document\matrix\Mat_VarDelete`
- `document\matrix\Mat_VarDuplicate`
- `document\matrix\Mat_VarFree`
- `document\matrix\Mat_VarGetCell`
- `document\matrix\Mat_VarGetCells`
- `document\matrix\Mat_VarGetCellsLinear`
- `document\matrix\Mat_VarGetClassName`
- `document\matrix\Mat_VarGetNumberOfFields`
- `document\matrix\Mat_VarGetSize`
- `document\matrix\Mat_VarGetStructField`
- `document\matrix\Mat_VarGetStructFieldByIndex`
- `document\matrix\Mat_VarGetStructFieldByName`
- `document\matrix\Mat_VarGetStructFieldnames`
- `document\matrix\Mat_VarGetStructs`
- `document\matrix\Mat_VarGetStructsLinear`
- `document\matrix\Mat_VarPrint`
- `document\matrix\Mat_VarRead`
- `document\matrix\Mat_VarReadData`
- `document\matrix\Mat_VarReadDataAll`
- `document\matrix\Mat_VarReadDataLinear`
- `document\matrix\Mat_VarReadInfo`
- `document\matrix\Mat_VarReadNext`
- `document\matrix\Mat_VarReadNextInfo`
- `document\matrix\Mat_VarReadNextInfoPredicate`
- `document\matrix\Mat_VarReadNextPredicate`
- `document\matrix\Mat_VarSetCell`
- `document\matrix\Mat_VarSetStructFieldByIndex`
- `document\matrix\Mat_VarSetStructFieldByName`
- `document\matrix\Mat_VarWrite`
- `document\matrix\Mat_VarWriteAppend`
- `document\matrix\Mat_VarWriteData`
- `document\matrix\Mat_VarWriteInfo`

<a id="purpose-files"></a>
## Files and options

Open a MAT file, read or write variables, then close it. Index conversion separately maps multidimensional coordinates to linear offsets.

- `document\matrix\Mat_CalcSingleSubscript`
- `document\matrix\Mat_CalcSingleSubscript2`
- `document\matrix\Mat_CalcSubscripts`
- `document\matrix\Mat_CalcSubscripts2`
- `document\matrix\Mat_Close`
- `document\matrix\Mat_CreateVer`
- `document\matrix\Mat_Critical`
- `document\matrix\Mat_DebugMessage`
- `document\matrix\Mat_Error`
- `document\matrix\Mat_GetDir`
- `document\matrix\Mat_GetFileAccessMode`
- `document\matrix\Mat_GetFilename`
- `document\matrix\Mat_GetHeader`
- `document\matrix\Mat_GetLibraryVersion`
- `document\matrix\Mat_GetVersion`
- `document\matrix\Mat_Help`
- `document\matrix\Mat_LogClose`
- `document\matrix\Mat_LogInit`
- `document\matrix\Mat_LogInitFunc`
- `document\matrix\Mat_Message`
- `document\matrix\Mat_Open`
- `document\matrix\Mat_Rewind`
- `document\matrix\Mat_SetDebug`
- `document\matrix\Mat_SetVerbose`
- `document\matrix\Mat_SizeOf`
- `document\matrix\Mat_SizeOfClass`
- `document\matrix\Mat_VerbMessage`
- `document\matrix\Mat_Warning`

<a id="example-capi_4b7870784a51d670"></a>
### Example: `document\matrix\Mat_CalcSingleSubscript`

Convert one-based subscripts [2,3] in dimensions [2,3] to zero-based linear offset 5.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `rank` | `2` — Number of dimensions. |
| `dims` | Readable native int array [2,3]. |
| `subs` | Readable native int array [2,3], using MATIO one-based multidimensional subscripts. |

Conditions of this example:

- The retained signature carries EXTERN in its type and exposes NativeValue; admit a native int projection instead of treating the wrapper as an integer.

The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx#L56) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx#L78)

[All operator groups](../operators.en.md)
