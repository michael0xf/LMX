# Matrix files

Matrix files — the Matio library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `matvar`, `mat`, `index`, `name`, `fields`, `field_name`, `field_index`, `fieldname` | A MAT file, variable or selected cell/struct element. Select a field by name/index and a cell by index. |
| `start`, `stride`, `edge`, `data`, `rank`, `dims`, `opt`, `compress` | Array shape and selection: start/stride/edge specifies per-axis origin, stride and element count. Class_type/data_type describes value class/representation; compress selects write compression. |

- [`document\matrix\Mat_VarAddStructField`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L927)
- [`document\matrix\Mat_VarCalloc`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L940)
- [`document\matrix\Mat_VarCreate`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L951)
- [`document\matrix\Mat_VarCreateStruct`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L969)
- [`document\matrix\Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L985)
- [`document\matrix\Mat_VarDelete`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1000)
- [`document\matrix\Mat_VarDuplicate`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1013)
- [`document\matrix\Mat_VarFree`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1026)
- [`document\matrix\Mat_VarGetCell`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1038)
- [`document\matrix\Mat_VarGetCells`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1051)
- [`document\matrix\Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1066)
- [`document\matrix\Mat_VarGetClassName`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1081)
- [`document\matrix\Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1093)
- [`document\matrix\Mat_VarGetSize`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1105)
- [`document\matrix\Mat_VarGetStructField`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1117)
- [`document\matrix\Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1132)
- [`document\matrix\Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1146)
- [`document\matrix\Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1160)
- [`document\matrix\Mat_VarGetStructs`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1172)
- [`document\matrix\Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1188)
- [`document\matrix\Mat_VarPrint`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1204)
- [`document\matrix\Mat_VarRead`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1217)
- [`document\matrix\Mat_VarReadData`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1230)
- [`document\matrix\Mat_VarReadDataAll`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1247)
- [`document\matrix\Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1260)
- [`document\matrix\Mat_VarReadInfo`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1277)
- [`document\matrix\Mat_VarReadNext`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1290)
- [`document\matrix\Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1302)
- [`document\matrix\Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1314)
- [`document\matrix\Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1328)
- [`document\matrix\Mat_VarSetCell`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1342)
- [`document\matrix\Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1356)
- [`document\matrix\Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1371)
- [`document\matrix\Mat_VarWrite`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1386)
- [`document\matrix\Mat_VarWriteAppend`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1400)
- [`document\matrix\Mat_VarWriteData`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1415)
- [`document\matrix\Mat_VarWriteInfo`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1432)

<a id="purpose-files"></a>
## Files and options

Open a MAT file, read or write variables, then close it. Index conversion separately maps multidimensional coordinates to linear offsets.

| Arguments | Meaning and use |
| --- | --- |
| `mat`, `index` | A MAT file, variable or selected cell/struct element. Select a field by name/index and a cell by index. |
| `rank`, `dims`, `class_type`, `data_type` | Array shape and selection: start/stride/edge specifies per-axis origin, stride and element count. Class_type/data_type describes value class/representation; compress selects write compression. |
| `rank`, `dims`, `index`, `matname`, `subs`, `mode`, `hdr_str`, `mat_file_ver` | File path/mode, header and MAT version. Rank/dims/index/subs converts linear and multidimensional indices; major/minor/release receives the library version. |
| `format`, `varargs`, `level`, `prog_name`, `helpstr`, `log_func`, `verb`, `s` | A diagnostic-message format and values, output level and program name. Log_func supplies a custom MATIO message handler. |

- [`document\matrix\Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L594)
- [`document\matrix\Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L608)
- [`document\matrix\Mat_CalcSubscripts`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L623)
- [`document\matrix\Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L637)
- [`document\matrix\Mat_Close`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L651)
- [`document\matrix\Mat_CreateVer`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L663)
- [`document\matrix\Mat_Critical`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L677)
- [`document\matrix\Mat_DebugMessage`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L690)
- [`document\matrix\Mat_Error`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L704)
- [`document\matrix\Mat_GetDir`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L717)
- [`document\matrix\Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L730)
- [`document\matrix\Mat_GetFilename`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L742)
- [`document\matrix\Mat_GetHeader`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L754)
- [`document\matrix\Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L766)
- [`document\matrix\Mat_GetVersion`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L780)
- [`document\matrix\Mat_Help`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L792)
- [`document\matrix\Mat_LogClose`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L804)
- [`document\matrix\Mat_LogInit`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L815)
- [`document\matrix\Mat_LogInitFunc`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L827)
- [`document\matrix\Mat_Message`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L840)
- [`document\matrix\Mat_Open`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L853)
- [`document\matrix\Mat_Rewind`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L866)
- [`document\matrix\Mat_SetDebug`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L878)
- [`document\matrix\Mat_SetVerbose`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L890)
- [`document\matrix\Mat_SizeOf`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L903)
- [`document\matrix\Mat_SizeOfClass`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L915)
- [`document\matrix\Mat_VerbMessage`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1445)
- [`document\matrix\Mat_Warning`](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3#L1459)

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
