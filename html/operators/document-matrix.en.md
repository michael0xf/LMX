# Matrix files

Matrix files — the Matio library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\matrix`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Matio | [Help](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L82360) | Read and write MATLAB MAT arrays with explicit dimension and element-type information. |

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

- [`document\matrix\Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L83743)
- [`document\matrix\Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L83744)
- [`document\matrix\Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L83745)
- [`document\matrix\Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L83746)
- [`document\matrix\Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L83747)
- [`document\matrix\Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L83748)
- [`document\matrix\Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L83749)
- [`document\matrix\Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L83750)
- [`document\matrix\Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L83751)
- [`document\matrix\Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L83752)
- [`document\matrix\Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L83753)
- [`document\matrix\Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L83754)
- [`document\matrix\Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L83755)
- [`document\matrix\Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L83756)
- [`document\matrix\Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L83757)
- [`document\matrix\Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L83758)
- [`document\matrix\Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L83759)
- [`document\matrix\Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L83760)
- [`document\matrix\Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L83761)
- [`document\matrix\Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L83762)
- [`document\matrix\Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L83763)
- [`document\matrix\Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L83764)
- [`document\matrix\Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L83765)
- [`document\matrix\Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L83766)
- [`document\matrix\Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L83767)
- [`document\matrix\Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L83768)
- [`document\matrix\Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L83769)
- [`document\matrix\Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L83770)
- [`document\matrix\Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L83771)
- [`document\matrix\Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L83772)
- [`document\matrix\Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L83773)
- [`document\matrix\Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L83774)
- [`document\matrix\Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L83775)
- [`document\matrix\Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L83776)
- [`document\matrix\Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L83777)
- [`document\matrix\Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L83778)
- [`document\matrix\Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L83779)

<a id="purpose-files"></a>
## Files and options

Open a MAT file, read or write variables, then close it. Index conversion separately maps multidimensional coordinates to linear offsets.

| Arguments | Meaning and use |
| --- | --- |
| `mat`, `index` | A MAT file, variable or selected cell/struct element. Select a field by name/index and a cell by index. |
| `rank`, `dims`, `class_type`, `data_type` | Array shape and selection: start/stride/edge specifies per-axis origin, stride and element count. Class_type/data_type describes value class/representation; compress selects write compression. |
| `rank`, `dims`, `index`, `matname`, `subs`, `mode`, `hdr_str`, `mat_file_ver` | File path/mode, header and MAT version. Rank/dims/index/subs converts linear and multidimensional indices; major/minor/release receives the library version. |
| `format`, `varargs`, `level`, `prog_name`, `helpstr`, `log_func`, `verb`, `s` | A diagnostic-message format and values, output level and program name. Log_func supplies a custom MATIO message handler. |

- [`document\matrix\Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L83717)
- [`document\matrix\Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L83718)
- [`document\matrix\Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L83719)
- [`document\matrix\Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L83720)
- [`document\matrix\Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L83721)
- [`document\matrix\Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L83722)
- [`document\matrix\Mat_Critical`](../../docs/core_catalog/bindings/document.lm2#L83723)
- [`document\matrix\Mat_DebugMessage`](../../docs/core_catalog/bindings/document.lm2#L83724)
- [`document\matrix\Mat_Error`](../../docs/core_catalog/bindings/document.lm2#L83725)
- [`document\matrix\Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L83726)
- [`document\matrix\Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L83727)
- [`document\matrix\Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L83728)
- [`document\matrix\Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L83729)
- [`document\matrix\Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L83730)
- [`document\matrix\Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L83731)
- [`document\matrix\Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L83732)
- [`document\matrix\Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L83733)
- [`document\matrix\Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L83734)
- [`document\matrix\Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L83735)
- [`document\matrix\Mat_Message`](../../docs/core_catalog/bindings/document.lm2#L83736)
- [`document\matrix\Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L83737)
- [`document\matrix\Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L83738)
- [`document\matrix\Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L83739)
- [`document\matrix\Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L83740)
- [`document\matrix\Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L83741)
- [`document\matrix\Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L83742)
- [`document\matrix\Mat_VerbMessage`](../../docs/core_catalog/bindings/document.lm2#L83780)
- [`document\matrix\Mat_Warning`](../../docs/core_catalog/bindings/document.lm2#L83781)

<a id="example-capi_4b7870784a51d670"></a>
### Example: `document\matrix\Mat_CalcSingleSubscript`

Convert one-based subscripts [2,3] in dimensions [2,3] to zero-based linear offset 5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\matrix\matio\prepared\Mat_CalcSingleSubscript(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx#L58) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx#L79)

[All operator groups](../operators.en.md)
