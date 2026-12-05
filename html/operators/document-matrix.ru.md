# Файлы матриц

Файлы матриц — библиотека Matio.

[Все группы операторов](../operators.ru.md)

Группа: `document\matrix`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Matio | [Справка](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_matio.lm3) | Чтение и запись массивов MATLAB MAT с явными размерностями и типом элементов. |

## Содержание

- [Переменные и их описания](#purpose-variables)
- [Файлы и параметры](#purpose-files)

<a id="purpose-variables"></a>
## Переменные и их описания

Переменная MAT хранит тип, размерности и данные. Cell и struct имеют вложенные значения; операции чтения сведений позволяют узнать форму до загрузки содержимого.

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
## Файлы и параметры

MAT-файл открывают, читают или записывают переменные, затем закрывают. Преобразования индексов отдельно связывают многомерные координаты с линейным смещением.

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
### Пример: `document\matrix\Mat_CalcSingleSubscript`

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
| `rank` | `2` — Число измерений. |
| `dims` | Доступный для чтения нативный массив `int` `[2,3]`. |
| `subs` | Доступный для чтения нативный массив `int` `[2,3]` с многомерными индексами MATIO, нумеруемыми от 1. |

Условия примера:

- Сохранённая сигнатура включает `EXTERN` в тип и предоставляет `NativeValue`; требуется извлечение нативного `int`, а не трактовка оболочки как целого.

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx#L56) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx#L78)

[Все группы операторов](../operators.ru.md)
