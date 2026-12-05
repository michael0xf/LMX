# Файлы матриц

Файлы матриц — библиотека Matio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\matrix`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Matio | [Справка](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L82360) | Чтение и запись массивов MATLAB MAT с явными размерностями и типом элементов. |

## Содержание

- [Переменные и их описания](#purpose-variables)
- [Файлы и параметры](#purpose-files)

<a id="purpose-variables"></a>
## Переменные и их описания

Переменная MAT хранит тип, размерности и данные. Cell и struct имеют вложенные значения; операции чтения сведений позволяют узнать форму до загрузки содержимого.

| Аргументы | Назначение и использование |
| --- | --- |
| `matvar`, `mat`, `index`, `name`, `fields`, `field_name`, `field_index`, `fieldname` | MAT-файл, его переменная или выбранный cell/struct-элемент. Поле выбирают по имени/индексу, ячейку — по индексу. |
| `start`, `stride`, `edge`, `data`, `rank`, `dims`, `opt`, `compress` | Форма массива и выборка: start/stride/edge задают начало, шаг и число элементов по осям. Class_type/data_type описывают класс и представление значения, compress — режим записи. |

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
## Файлы и параметры

MAT-файл открывают, читают или записывают переменные, затем закрывают. Преобразования индексов отдельно связывают многомерные координаты с линейным смещением.

| Аргументы | Назначение и использование |
| --- | --- |
| `mat`, `index` | MAT-файл, его переменная или выбранный cell/struct-элемент. Поле выбирают по имени/индексу, ячейку — по индексу. |
| `rank`, `dims`, `class_type`, `data_type` | Форма массива и выборка: start/stride/edge задают начало, шаг и число элементов по осям. Class_type/data_type описывают класс и представление значения, compress — режим записи. |
| `rank`, `dims`, `index`, `matname`, `subs`, `mode`, `hdr_str`, `mat_file_ver` | Путь и режим файла, заголовок и версия MAT. Rank/dims/index/subs преобразуют линейную и многомерную индексацию; major/minor/release получают версию библиотеки. |
| `format`, `varargs`, `level`, `prog_name`, `helpstr`, `log_func`, `verb`, `s` | Формат и значения диагностического сообщения, уровень вывода и имя программы. Log_func задаёт пользовательский обработчик сообщений MATIO. |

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
### Пример: `document\matrix\Mat_CalcSingleSubscript`

Преобразование индексов [2,3] с нумерацией от 1 в массиве [2,3] в линейное смещение 5 с нумерацией от 0.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `rank` | `2` — Число измерений. |
| `dims` | Доступный для чтения нативный массив `int` `[2,3]`. |
| `subs` | Доступный для чтения нативный массив `int` `[2,3]` с многомерными индексами MATIO, нумеруемыми от 1. |

Условия примера:

- Сохранённая сигнатура включает `EXTERN` в тип и предоставляет `NativeValue`; требуется извлечение нативного `int`, а не трактовка оболочки как целого.

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx#L58) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lmx#L79)

[Все группы операторов](../operators.ru.md)
