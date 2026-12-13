# geospatial:shapelib — справка по методам

Закреплённая версия исходников: `1.6.3`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `DBFGetFieldCount`

В открытой таблице атрибутов DBF есть текстовое поле `NAME` и числовое поле `VALUE`. Узнаем число столбцов до чтения строк.

```lm2
ColumnCount:
    const: geo\shapelib\DBFHandle: dbf
    return: int
    run:
        return: geo\shapelib\DBFGetFieldCount(dbf)
```

Функция возвращает 2. Добавление записей в таблицу не меняет число полей.

[`DBFGetFieldCount`](#method-capi_cf7b23ed3f7790a9)

## Практические примеры

- [Запись таблицы атрибутов Shapefile](#scenario-more_science_attribute_table_roundtrip)

## Примеры вызовов

[`DBFGetRecordCount`](#worked-capi_f8c7fffdff3fb2f1) · [`SHPCheckBoundsOverlap`](#worked-capi_37a064636768b6f6) · [`SHPOpen`](#worked-capi_b18d30bf83dba872)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e62ed04d199d72a8"></a>
## `DBFAddField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `pszFieldName` | `const: @char` | Имя поля базы данных для создания либо поиска. † |
| `eType` | `DBFFieldType` | Логический тип поля DBF, выбирающий текстовое, числовое, календарное либо логическое хранение. † |
| `nWidth` | `int` | Ширина поля в байтах каждой записи DBF фиксированного размера. † |
| `nDecimals` | `int` | Объявленное число десятичных знаков дробной части числового поля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFAddField ( DBFHandle hDBF , const char * pszFieldName , DBFFieldType eType , int nWidth , int nDecimals )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
if (i < argc - 2 && strcmp(argv[i], "-s") == 0)
{
    const char *field = argv[i + 1];
    const int width = atoi(argv[i + 2]);
    const int decimals = 0;
    if (DBFAddField(hDBF, field, FTString, width, decimals) == -1)
    {
        printf("DBFAddField(%s,FTString,%d,0) failed.\n", field, width);
        DBFClose(hDBF);
        return 4;
    }
    i += 2;
}
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFAddField`](../geo.lm2#L4683):**

```lm2
geo\shapelib\DBFAddField(input_hDBF input_pszFieldName input_eType input_nWidth input_nDecimals)
```

**Реализация C:** [dbfopen.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-786)

Источник: [shapefil.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-505) · [Адаптер LMX: geo.lm2:4670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4670) · [dbfcreate.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfcreate.c&lang=ru#line-48)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:505 (shapelib: DBFAddField)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-505) · [Адаптер LMX: geo.lm2:4670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4670)


<a id="method-capi_6311a53e49a54560"></a>
## `DBFAddNativeFieldType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `pszFieldName` | `const: @char` | Имя поля базы данных для создания либо поиска. † |
| `chType` | `char` | Собственный однобуквенный код типа поля DBF. † |
| `nWidth` | `int` | Ширина поля в байтах каждой записи DBF фиксированного размера. † |
| `nDecimals` | `int` | Объявленное число десятичных знаков дробной части числового поля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFAddNativeFieldType ( DBFHandle hDBF , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFAddNativeFieldType`](../geo.lm2#L4701):**

```lm2
geo\shapelib\DBFAddNativeFieldType(input_hDBF input_pszFieldName input_chType input_nWidth input_nDecimals)
```

**Реализация C:** [dbfopen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-831)

Источник: [shapefil.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:4688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4688)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:508 (shapelib: DBFAddNativeFieldType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:4688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4688)


<a id="method-capi_f2143ce33fd2ba06"></a>
## `DBFAlterFieldDefn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `pszFieldName` | `const: @char` | Имя поля базы данных для создания либо поиска. † |
| `chType` | `char` | Собственный однобуквенный код типа поля DBF. † |
| `nWidth` | `int` | Ширина поля в байтах каждой записи DBF фиксированного размера. † |
| `nDecimals` | `int` | Объявленное число десятичных знаков дробной части числового поля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFAlterFieldDefn ( DBFHandle psDBF , int iField , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFAlterFieldDefn`](../geo.lm2#L4755):**

```lm2
geo\shapelib\DBFAlterFieldDefn(input_psDBF input_iField input_pszFieldName input_chType input_nWidth input_nDecimals)
```

**Реализация C:** [dbfopen.c:2191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2191)

Источник: [shapefil.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:4740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4740)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:516 (shapelib: DBFAlterFieldDefn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:4740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4740)


<a id="method-capi_118b2ecd01496d0c"></a>
## `DBFCloneEmpty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |
| `pszFilename` | `const: @char` | Путь файла атрибутов DBF для открытия либо создания. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCloneEmpty ( const DBFHandle psDBF , const char * pszFilename )
```

**Нативный результат:** `DBFHandle`.

**Форма вызова [`DBFCloneEmpty`](../geo.lm2#L4988):**

```lm2
geo\shapelib\DBFCloneEmpty(input_psDBF input_pszFilename)
```

**Реализация C:** [dbfopen.c:1747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1747)

Источник: [shapefil.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-566) · [Адаптер LMX: geo.lm2:4981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4981)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:566 (shapelib: DBFCloneEmpty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-566) · [Адаптер LMX: geo.lm2:4981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4981)


<a id="method-capi_69b74a21db160888"></a>
## `DBFClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |

```c
void SHPAPI_CALL DBFClose ( DBFHandle hDBF )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
// Do we have the correct number of arguments?
if (DBFGetFieldCount(hDBF) != argc - 2)
{
    printf("Got %d fields, but require %d\n", argc - 2,
           DBFGetFieldCount(hDBF));
    DBFClose(hDBF);
    return 3;
}

const int iRecord = DBFGetRecordCount(hDBF);

SHPDate date;
char boolean;
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFClose`](../geo.lm2#L4498):**

```lm2
geo\shapelib\DBFClose(input_hDBF)
```

**Реализация C:** [dbfopen.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-594)

Источник: [shapefil.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-569) · [Адаптер LMX: geo.lm2:4494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4494) · [dbfadd.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-41)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:569 (shapelib: DBFClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-569) · [Адаптер LMX: geo.lm2:4494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4494)


<a id="method-capi_43432f4ea6b843f3"></a>
## `DBFCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const: @char` | Путь файла атрибутов DBF для открытия либо создания. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreate ( const char * pszDBFFile )
```

**Нативный результат:** `DBFHandle`.

**Фрагмент исходного примера:**

```c
           "[-l field_name]]...\n");
    return 1;
}

// Create the database.
DBFHandle hDBF = DBFCreate(argv[1]);
if (hDBF == NULL)
{
    printf("DBFCreate(%s) failed.\n", argv[1]);
    return 2;
}

// Loop over the field definitions adding new fields.
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFCreate`](../geo.lm2#L4653):**

```lm2
geo\shapelib\DBFCreate(input_pszDBFFile)
```

**Реализация C:** [dbfopen.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-643)

Источник: [shapefil.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4648) · [dbfcreate.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfcreate.c&lang=ru#line-33)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:496 (shapelib: DBFCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4648)


<a id="method-capi_1f800c34a0e6a274"></a>
## `DBFCreateEx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const: @char` | Путь файла атрибутов DBF для открытия либо создания. † |
| `pszCodePage` | `const: @char` | Идентификатор кодовой страницы, задающий кодирование текста полей DBF. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreateEx ( const char * pszDBFFile , const char * pszCodePage )
```

**Нативный результат:** `DBFHandle`.

**Форма вызова [`DBFCreateEx`](../geo.lm2#L4644):**

```lm2
geo\shapelib\DBFCreateEx(input_pszDBFFile input_pszCodePage)
```

**Реализация C:** [dbfopen.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-654)

Источник: [shapefil.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:4637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4637)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:497 (shapelib: DBFCreateEx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:4637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4637)


<a id="method-capi_bbbc9d39eeb277e8"></a>
## `DBFCreateLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const: @char` | Путь файла атрибутов DBF для открытия либо создания. † |
| `pszCodePage` | `const: @char` | Идентификатор кодовой страницы, задающий кодирование текста полей DBF. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreateLL ( const char * pszDBFFile , const char * pszCodePage , const SAHooks * psHooks )
```

**Нативный результат:** `DBFHandle`.

**Форма вызова [`DBFCreateLL`](../geo.lm2#L5101):**

```lm2
geo\shapelib\DBFCreateLL(input_pszDBFFile input_pszCodePage input_psHooks)
```

**Реализация C:** [dbfopen.c:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-670)

Источник: [shapefil.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-499) · [Адаптер LMX: geo.lm2:5091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5091)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:499 (shapelib: DBFCreateLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-499) · [Адаптер LMX: geo.lm2:5091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5091)


<a id="method-capi_e112e7e5653669c7"></a>
## `DBFDeleteField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFDeleteField ( DBFHandle hDBF , int iField )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFDeleteField`](../geo.lm2#L4725):**

```lm2
geo\shapelib\DBFDeleteField(input_hDBF input_iField)
```

**Реализация C:** [dbfopen.c:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1917)

Источник: [shapefil.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-512) · [Адаптер LMX: geo.lm2:4718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4718)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:512 (shapelib: DBFDeleteField)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-512) · [Адаптер LMX: geo.lm2:4718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4718)


<a id="method-capi_9ad92e988e9cfd97"></a>
## `DBFGetCodePage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |

```c
const char SHPAPI_CALL1 ( * ) DBFGetCodePage ( const DBFHandle psDBF )
```

**Нативный результат:** `const char SHPAPI_CALL1 ( * )`.

**Форма вызова `DBFGetCodePage`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [dbfopen.c:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1904)

Источник: [shapefil.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-573) · [Описание LMX: geospatial_shapelib.lmx:58](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-58)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:573 (shapelib: DBFGetCodePage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-573) · [Описание LMX: geospatial_shapelib.lmx:58](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-58)


<a id="method-capi_cf7b23ed3f7790a9"></a>
## `DBFGetFieldCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFGetFieldCount ( const DBFHandle psDBF )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    printf("DBFOpen(%s,\"rb+\") failed.\n", argv[1]);
    return 2;
}

// Do we have the correct number of arguments?
if (DBFGetFieldCount(hDBF) != argc - 2)
{
    printf("Got %d fields, but require %d\n", argc - 2,
           DBFGetFieldCount(hDBF));
    DBFClose(hDBF);
    return 3;
}

```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFGetFieldCount`](../geo.lm2#L4615):**

```lm2
geo\shapelib\DBFGetFieldCount(input_psDBF)
```

**Реализация C:** [dbfopen.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1304)

Источник: [shapefil.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:4610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4610) · [dbfadd.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-37)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:503 (shapelib: DBFGetFieldCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:4610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4610)


<a id="method-capi_d524bfcb5be7ea8c"></a>
## `DBFGetFieldIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |
| `pszFieldName` | `const: @char` | Имя поля базы данных для создания либо поиска. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFGetFieldIndex ( const DBFHandle psDBF , const char * pszFieldName )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFGetFieldIndex`](../geo.lm2#L4977):**

```lm2
geo\shapelib\DBFGetFieldIndex(input_psDBF input_pszFieldName)
```

**Реализация C:** [dbfopen.c:1824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1824)

Источник: [shapefil.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-524) · [Адаптер LMX: geo.lm2:4970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4970)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:524 (shapelib: DBFGetFieldIndex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-524) · [Адаптер LMX: geo.lm2:4970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4970)


<a id="method-capi_dd4e9e59dd08320b"></a>
## `DBFGetFieldInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `pszFieldName` | `@char` | Буфер для имени выбранного поля. † |
| `pnWidth` | `@int` | Принимает фиксированную ширину выбранного поля в байтах. † |
| `pnDecimals` | `@int` | Принимает объявленное число десятичных знаков дробной части поля. † |

**Тип результата LMX:** `DBFFieldType`.

```c
DBFFieldType SHPAPI_CALL DBFGetFieldInfo ( const DBFHandle psDBF , int iField , char * pszFieldName , int * pnWidth , int * pnDecimals )
```

**Нативный результат:** `DBFFieldType`.

**Фрагмент исходного примера:**

```c
// Loop assigning the new field values.
for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
{
    if (strcmp(argv[i + 2], "") == 0)
        DBFWriteNULLAttribute(hDBF, iRecord, i);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
        DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
    {
        if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                        &date.day))
        {
            DBFWriteDateAttribute(hDBF, iRecord, i, &date);
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFGetFieldInfo`](../geo.lm2#L5043):**

```lm2
geo\shapelib\DBFGetFieldInfo(input_psDBF input_iField input_pszFieldName input_pnWidth input_pnDecimals)
```

**Реализация C:** [dbfopen.c:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1328)

Источник: [shapefil.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-520) · [Адаптер LMX: geo.lm2:5030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5030) · [dbfadd.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-55)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:520 (shapelib: DBFGetFieldInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-520) · [Адаптер LMX: geo.lm2:5030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5030)


<a id="method-capi_7dd94e292b6d6e8d"></a>
## `DBFGetNativeFieldType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

**Тип результата LMX:** `char`.

```c
char SHPAPI_CALL DBFGetNativeFieldType ( const DBFHandle hDBF , int iField )
```

**Нативный результат:** `char`.

**Фрагмент исходного примера:**

```c

if (bHeader)
{
    for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
    {
        const char chNativeType = DBFGetNativeFieldType(hDBF, i);
        const DBFFieldType eType =
            DBFGetFieldInfo(hDBF, i, szTitle, &nWidth, &nDecimals);

        const char *pszTypeName = NULL;
        if (eType == FTString)
            pszTypeName = "String";
        else if (eType == FTInteger)
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFGetNativeFieldType`](../geo.lm2#L5000):**

```lm2
geo\shapelib\DBFGetNativeFieldType(input_hDBF input_iField)
```

**Реализация C:** [dbfopen.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1808)

Источник: [shapefil.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-571) · [Адаптер LMX: geo.lm2:4993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4993) · [dbfdump.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-87)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:571 (shapelib: DBFGetNativeFieldType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-571) · [Адаптер LMX: geo.lm2:4993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4993)


<a id="method-capi_f8c7fffdff3fb2f1"></a>
## `DBFGetRecordCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFGetRecordCount ( const DBFHandle psDBF )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
           DBFGetFieldCount(hDBF));
    DBFClose(hDBF);
    return 3;
}

const int iRecord = DBFGetRecordCount(hDBF);

SHPDate date;
char boolean;

// Loop assigning the new field values.
for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
{
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFGetRecordCount`](../geo.lm2#L4620):**

```lm2
geo\shapelib\DBFGetRecordCount(input_psDBF)
```

<a id="worked-capi_f8c7fffdff3fb2f1"></a>
**Пример на LMX · `DBFGetRecordCount`**

Сравним результат `DBFGetRecordCount` с порогом 16, включая саму границу.

```lm2
int: measured := geo\shapelib\DBFGetRecordCount(psDBF)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [dbfopen.c:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1315)

Источник: [shapefil.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-504) · [Адаптер LMX: geo.lm2:4610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4610) · [dbfadd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-45)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:504 (shapelib: DBFGetRecordCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-504) · [Адаптер LMX: geo.lm2:4610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4610)


<a id="method-capi_1cd9ebcaca83029b"></a>
## `DBFIsAttributeNULL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFIsAttributeNULL ( const DBFHandle hDBF , int iShape , int iField )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
/*      Print the record according to the type and formatting           */
/*      information implicit in the DBF field description.              */
/* -------------------------------------------------------------------- */
if (!bRaw)
{
    if (DBFIsAttributeNULL(hDBF, iRecord, i))
    {
        if (eType == FTString)
            sprintf(szFormat, "%%-%ds", nWidth);
        else
            sprintf(szFormat, "%%%ds", nWidth);

        printf(szFormat, "(NULL)");
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFIsAttributeNULL`](../geo.lm2#L5025):**

```lm2
geo\shapelib\DBFIsAttributeNULL(input_hDBF input_iShape input_iField)
```

**Реализация C:** [dbfopen.c:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1286)

Источник: [shapefil.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-537) · [Адаптер LMX: geo.lm2:5016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5016) · [dbfdump.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-160)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:537 (shapelib: DBFIsAttributeNULL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-537) · [Адаптер LMX: geo.lm2:5016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5016)


<a id="method-capi_19f0b0ac9cd76dc8"></a>
## `DBFIsRecordDeleted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFIsRecordDeleted ( const DBFHandle psDBF , int iShape )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
        }

        fflush(stdout);
    }

    if (DBFIsRecordDeleted(hDBF, iRecord))
        printf("(DELETED)");

    printf("\n");
}

DBFClose(hDBF);
free(panWidth);
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFIsRecordDeleted`](../geo.lm2#L5011):**

```lm2
geo\shapelib\DBFIsRecordDeleted(input_psDBF input_iShape)
```

**Реализация C:** [dbfopen.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1845)

Источник: [shapefil.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-562) · [Адаптер LMX: geo.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5004) · [dbfdump.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-230)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:562 (shapelib: DBFIsRecordDeleted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-562) · [Адаптер LMX: geo.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5004)


<a id="method-capi_2ed6d5cb1774045e"></a>
## `DBFMarkRecordDeleted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `bIsDeleted` | `int` | Ненулевое значение устанавливает отметку удаления записи, ноль снимает её. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFMarkRecordDeleted ( DBFHandle psDBF , int iShape , int bIsDeleted )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFMarkRecordDeleted`](../geo.lm2#L4829):**

```lm2
geo\shapelib\DBFMarkRecordDeleted(input_psDBF input_iShape input_bIsDeleted)
```

**Реализация C:** [dbfopen.c:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1869)

Источник: [shapefil.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-563) · [Адаптер LMX: geo.lm2:4820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4820)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:563 (shapelib: DBFMarkRecordDeleted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-563) · [Адаптер LMX: geo.lm2:4820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4820)


<a id="method-capi_5bac70c4629dca64"></a>
## `DBFOpen`

Обычно следует использовать только символы 254. Мы терпим 255 исторически.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const: @char` | Путь файла атрибутов DBF для открытия либо создания. † |
| `pszAccess` | `const: @char` | Режим файлового доступа для чтения либо изменения набора данных. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFOpen ( const char * pszDBFFile , const char * pszAccess )
```

**Нативный результат:** `DBFHandle`.

**Фрагмент исходного примера:**

```c
{
    printf("dbfadd xbase_file field_values\n");
    return EXIT_FAILURE;
}

DBFHandle hDBF = DBFOpen(argv[1], "r+b");
if (hDBF == NULL)
{
    printf("DBFOpen(%s,\"rb+\") failed.\n", argv[1]);
    return 2;
}

// Do we have the correct number of arguments?
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFOpen`](../geo.lm2#L4633):**

```lm2
geo\shapelib\DBFOpen(input_pszDBFFile input_pszAccess)
```

**Реализация C:** [dbfopen.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-304)

Источник: [shapefil.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-488) · [Адаптер LMX: geo.lm2:4625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4625) · [shapefil.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:4625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4625) · [dbfadd.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-29)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:491 (shapelib: DBFOpen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:4625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4625)


<a id="method-capi_ed7a8a5e03b1f371"></a>
## `DBFOpenLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const: @char` | Путь файла атрибутов DBF для открытия либо создания. † |
| `pszAccess` | `const: @char` | Режим файлового доступа для чтения либо изменения набора данных. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFOpenLL ( const char * pszDBFFile , const char * pszAccess , const SAHooks * psHooks )
```

**Нативный результат:** `DBFHandle`.

**Форма вызова [`DBFOpenLL`](../geo.lm2#L5087):**

```lm2
geo\shapelib\DBFOpenLL(input_pszDBFFile input_pszAccess input_psHooks)
```

**Реализация C:** [dbfopen.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-337)

Источник: [shapefil.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:5077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5077)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:493 (shapelib: DBFOpenLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:5077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5077)


<a id="method-capi_bfa5338d8e437c00"></a>
## `DBFReadDateAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

**Тип результата LMX:** `SHPDate`.

```c
SHPDate SHPAPI_CALL DBFReadDateAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Нативный результат:** `SHPDate`.

**Форма вызова [`DBFReadDateAttribute`](../geo.lm2#L4783):**

```lm2
geo\shapelib\DBFReadDateAttribute(input_hDBF input_iShape input_iField)
```

**Реализация C:** [dbfopen.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1195)

Источник: [shapefil.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-535) · [Адаптер LMX: geo.lm2:4774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4774)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:535 (shapelib: DBFReadDateAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-535) · [Адаптер LMX: geo.lm2:4774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4774)


<a id="method-capi_3510e59544563123"></a>
## `DBFReadDoubleAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

**Тип результата LMX:** `double`.

```c
double SHPAPI_CALL DBFReadDoubleAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Нативный результат:** `double`.

**Фрагмент исходного примера:**

```c
    break;

case FTDouble:
    sprintf(szFormat, "%%%d.%dlf", nWidth, nDecimals);
    printf(szFormat,
           DBFReadDoubleAttribute(hDBF, iRecord, i));
    break;

case FTLogical:
    sprintf(szFormat, "%%-%ds", nWidth);
    printf(szFormat,
           DBFReadLogicalAttribute(hDBF, iRecord, i));
    break;
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFReadDoubleAttribute`](../geo.lm2#L4796):**

```lm2
geo\shapelib\DBFReadDoubleAttribute(input_hDBF input_iShape input_iField)
```

**Реализация C:** [dbfopen.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1151)

Источник: [shapefil.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-529) · [Адаптер LMX: geo.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4787) · [dbfdump.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-189)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:529 (shapelib: DBFReadDoubleAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-529) · [Адаптер LMX: geo.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4787)


<a id="method-capi_716cc2a20e8c852a"></a>
## `DBFReadIntegerAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFReadIntegerAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    break;

case FTInteger:
    sprintf(szFormat, "%%%dd", nWidth);
    printf(szFormat,
           DBFReadIntegerAttribute(hDBF, iRecord, i));
    break;

case FTDouble:
    sprintf(szFormat, "%%%d.%dlf", nWidth, nDecimals);
    printf(szFormat,
           DBFReadDoubleAttribute(hDBF, iRecord, i));
    break;
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFReadIntegerAttribute`](../geo.lm2#L4809):**

```lm2
geo\shapelib\DBFReadIntegerAttribute(input_hDBF input_iShape input_iField)
```

**Реализация C:** [dbfopen.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1133)

Источник: [shapefil.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-527) · [Адаптер LMX: geo.lm2:4800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4800) · [dbfdump.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-183)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:527 (shapelib: DBFReadIntegerAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-527) · [Адаптер LMX: geo.lm2:4800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4800)


<a id="method-capi_e6eb346035c2fa30"></a>
## `DBFReadLogicalAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

```c
const char SHPAPI_CALL1 ( * ) DBFReadLogicalAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Нативный результат:** `const char SHPAPI_CALL1 ( * )`.

**Форма вызова `DBFReadLogicalAttribute`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Фрагмент исходного примера:**

```c
                break;

            case FTLogical:
                sprintf(szFormat, "%%-%ds", nWidth);
                printf(szFormat,
                       DBFReadLogicalAttribute(hDBF, iRecord, i));
                break;

            default:
                break;
        }
    }
}
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Реализация C:** [dbfopen.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1183)

Источник: [shapefil.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-534) · [Описание LMX: geospatial_shapelib.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-72) · [dbfdump.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-195)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:534 (shapelib: DBFReadLogicalAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-534) · [Описание LMX: geospatial_shapelib.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-72)


<a id="method-capi_bbb4707e8936138d"></a>
## `DBFReadStringAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

```c
const char SHPAPI_CALL1 ( * ) DBFReadStringAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Нативный результат:** `const char SHPAPI_CALL1 ( * )`.

**Форма вызова `DBFReadStringAttribute`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Фрагмент исходного примера:**

```c
{
    case FTString:
    case FTDate:
        sprintf(szFormat, "%%-%ds", nWidth);
        printf(szFormat,
               DBFReadStringAttribute(hDBF, iRecord, i));
        break;

    case FTInteger:
        sprintf(szFormat, "%%%dd", nWidth);
        printf(szFormat,
               DBFReadIntegerAttribute(hDBF, iRecord, i));
        break;
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Реализация C:** [dbfopen.c:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1170)

Источник: [shapefil.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-532) · [Описание LMX: geospatial_shapelib.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-73) · [dbfdump.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-177)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:532 (shapelib: DBFReadStringAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-532) · [Описание LMX: geospatial_shapelib.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-73)


<a id="method-capi_a6f5a02774453f3e"></a>
## `DBFReadTuple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `hEntity` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |

```c
const char SHPAPI_CALL1 ( * ) DBFReadTuple ( DBFHandle psDBF , int hEntity )
```

**Нативный результат:** `const char SHPAPI_CALL1 ( * )`.

**Форма вызова `DBFReadTuple`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [dbfopen.c:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1729)

Источник: [shapefil.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-558) · [Описание LMX: geospatial_shapelib.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-74)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:558 (shapelib: DBFReadTuple)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-558) · [Описание LMX: geospatial_shapelib.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-74)


<a id="method-capi_0abc0284029bac60"></a>
## `DBFReorderFields`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `panMap` | `const: @int` | Массив новых позиций с прежним индексом поля, помещаемого в каждую позицию. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFReorderFields ( DBFHandle psDBF , const int * panMap )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFReorderFields`](../geo.lm2#L4713):**

```lm2
geo\shapelib\DBFReorderFields(input_psDBF input_panMap)
```

**Реализация C:** [dbfopen.c:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2045)

Источник: [shapefil.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:4706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4706)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:514 (shapelib: DBFReorderFields)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:4706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4706)


<a id="method-capi_1f93d707183c4eb5"></a>
## `DBFSetLastModifiedDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `nYYSince1900` | `int` | Год изменения, хранимый как число лет после 1900 года. † |
| `nMM` | `int` | Номер месяца изменения от 1 до 12. † |
| `nDD` | `int` | День месяца изменения. † |

```c
void SHPAPI_CALL DBFSetLastModifiedDate ( DBFHandle psDBF , int nYYSince1900 , int nMM , int nDD )
```

**Нативный результат:** `void`.

**Форма вызова [`DBFSetLastModifiedDate`](../geo.lm2#L4923):**

```lm2
geo\shapelib\DBFSetLastModifiedDate(input_psDBF input_nYYSince1900 input_nMM input_nDD)
```

**Реализация C:** [dbfopen.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-290)

Источник: [shapefil.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-575) · [Адаптер LMX: geo.lm2:4913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4913)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:575 (shapelib: DBFSetLastModifiedDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-575) · [Адаптер LMX: geo.lm2:4913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4913)


<a id="method-capi_623f678b414e0653"></a>
## `DBFSetWriteEndOfFileChar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `bWriteFlag` | `int` | Ненулевое значение запрашивает запись маркера конца файла DBF. † |

```c
void SHPAPI_CALL DBFSetWriteEndOfFileChar ( DBFHandle psDBF , int bWriteFlag )
```

**Нативный результат:** `void`.

**Форма вызова [`DBFSetWriteEndOfFileChar`](../geo.lm2#L4735):**

```lm2
geo\shapelib\DBFSetWriteEndOfFileChar(input_psDBF input_bWriteFlag)
```

**Реализация C:** [dbfopen.c:2464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2464)

Источник: [shapefil.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-578) · [Адаптер LMX: geo.lm2:4729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4729)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:578 (shapelib: DBFSetWriteEndOfFileChar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-578) · [Адаптер LMX: geo.lm2:4729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4729)


<a id="method-capi_3c5a2d8e9b7ed53a"></a>
## `DBFUpdateHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |

```c
void SHPAPI_CALL DBFUpdateHeader ( DBFHandle hDBF )
```

**Нативный результат:** `void`.

**Форма вызова [`DBFUpdateHeader`](../geo.lm2#L4503):**

```lm2
geo\shapelib\DBFUpdateHeader(input_hDBF)
```

**Реализация C:** [dbfopen.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-256)

Источник: [shapefil.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-570) · [Адаптер LMX: geo.lm2:4494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4494)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:570 (shapelib: DBFUpdateHeader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-570) · [Адаптер LMX: geo.lm2:4494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4494)


<a id="method-capi_5972e37d939055b3"></a>
## `DBFWriteAttributeDirectly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `hEntity` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `pValue` | `const: @` | Заранее форматированные байты поля для прямого копирования в запись фиксированного размера. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteAttributeDirectly ( DBFHandle psDBF , int hEntity , int iField , const void * pValue )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFWriteAttributeDirectly`](../geo.lm2#L4877):**

```lm2
geo\shapelib\DBFWriteAttributeDirectly(input_psDBF input_hEntity input_iField input_pValue)
```

**Реализация C:** [dbfopen.c:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1516)

Источник: [shapefil.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-556) · [Адаптер LMX: geo.lm2:4866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4866)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:556 (shapelib: DBFWriteAttributeDirectly)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-556) · [Адаптер LMX: geo.lm2:4866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4866)


<a id="method-capi_b580c8c6eb4a9194"></a>
## `DBFWriteDateAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `dateFieldValue` | `const: @SHPDate` | Компоненты даты для кодирования в выбранное поле DBF. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteDateAttribute ( DBFHandle hDBF , int iShape , int iField , const SHPDate * dateFieldValue )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
{
    if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                    &date.day))
    {
        DBFWriteDateAttribute(hDBF, iRecord, i, &date);
    }
}
else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTLogical)
{
    if (1 == sscanf(argv[i + 2], "%c", &boolean))
    {
        DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFWriteDateAttribute`](../geo.lm2#L4939):**

```lm2
geo\shapelib\DBFWriteDateAttribute(input_hDBF input_iShape input_iField input_dateFieldValue)
```

**Реализация C:** [dbfopen.c:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1653)

Источник: [shapefil.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-553) · [Адаптер LMX: geo.lm2:4928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4928) · [dbfadd.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-62)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:553 (shapelib: DBFWriteDateAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-553) · [Адаптер LMX: geo.lm2:4928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4928)


<a id="method-capi_e5c0acacfee7701e"></a>
## `DBFWriteDoubleAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `dFieldValue` | `double` | Вещественное числовое значение выбранного поля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteDoubleAttribute ( DBFHandle hDBF , int iShape , int iField , double dFieldValue )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
                DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
            }
        }
        else

            DBFWriteDoubleAttribute(hDBF, iRecord, i, atof(argv[i + 2]));
    }

    DBFClose(hDBF);

    return 0;
}
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFWriteDoubleAttribute`](../geo.lm2#L4893):**

```lm2
geo\shapelib\DBFWriteDoubleAttribute(input_hDBF input_iShape input_iField input_dFieldValue)
```

**Реализация C:** [dbfopen.c:1586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1586)

Источник: [shapefil.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-542) · [Адаптер LMX: geo.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4882) · [dbfadd.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-74)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:542 (shapelib: DBFWriteDoubleAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-542) · [Адаптер LMX: geo.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4882)

<a id="scenario-more_science_attribute_table_roundtrip"></a>
**Запись таблицы атрибутов Shapefile**

Создадим DBF-таблицу атрибутов с числовым полем HEIGHT и запишем значение 31.25. Закроем таблицу и заново откроем её для чтения.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/geospatial_shapelib.lm2"

AttributeTableRoundtrip:
    return: int
    run:
        geo\shapelib\DBFHandle: table := geo\DBFCreate("attributes.dbf")
        Standard\assert(table != 0)
        Standard\assert(geo\DBFAddField(table "HEIGHT" ShapelibNative\doubleField() 10 2) = 0)
        Standard\assert(geo\DBFWriteDoubleAttribute(table 0 0 31.25))
        geo\DBFClose(table)
        table := geo\DBFOpen("attributes.dbf" "rb")
        Standard\assert(table != 0)
        Standard\assert(geo\DBFGetRecordCount(table) = 1 && geo\DBFGetFieldCount(table) = 1)
        Standard\assert(geo\DBFReadDoubleAttribute(table 0 0) = 31.25)
        geo\DBFClose(table)
        Standard\assert(Standard\remove("attributes.dbf") = 0)
        Standard\puts("DBF: one record; HEIGHT = 31.25")
        return: 0
```

В таблице одна запись и одно поле, считанное значение равно 31.25. После закрытия удалим временный файл .dbf.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_attribute_table_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_attribute_table_roundtrip.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_9293fdbbd018212a"></a>
## `DBFWriteIntegerAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `nFieldValue` | `int` | Целое значение выбранного поля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteIntegerAttribute ( DBFHandle hDBF , int iShape , int iField , int nFieldValue )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFWriteIntegerAttribute`](../geo.lm2#L4909):**

```lm2
geo\shapelib\DBFWriteIntegerAttribute(input_hDBF input_iShape input_iField input_nFieldValue)
```

**Реализация C:** [dbfopen.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1599)

Источник: [shapefil.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-540) · [Адаптер LMX: geo.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4898)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:540 (shapelib: DBFWriteIntegerAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-540) · [Адаптер LMX: geo.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4898)


<a id="method-capi_a1fb3a21a8baaaf0"></a>
## `DBFWriteLogicalAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `lFieldValue` | `const: char` | Символ логического значения DBF для записи в выбранное поле. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteLogicalAttribute ( DBFHandle hDBF , int iShape , int iField , const char lFieldValue )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    }
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTLogical)
    {
        if (1 == sscanf(argv[i + 2], "%c", &boolean))
        {
            DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
        }
    }
    else

        DBFWriteDoubleAttribute(hDBF, iRecord, i, atof(argv[i + 2]));
}

```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFWriteLogicalAttribute`](../geo.lm2#L4845):**

```lm2
geo\shapelib\DBFWriteLogicalAttribute(input_hDBF input_iShape input_iField input_lFieldValue)
```

**Реализация C:** [dbfopen.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1639)

Источник: [shapefil.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-550) · [Адаптер LMX: geo.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4834) · [dbfadd.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-69)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:550 (shapelib: DBFWriteLogicalAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-550) · [Адаптер LMX: geo.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4834)


<a id="method-capi_e04316de78b858f3"></a>
## `DBFWriteNULLAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteNULLAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

// Loop assigning the new field values.
for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
{
    if (strcmp(argv[i + 2], "") == 0)
        DBFWriteNULLAttribute(hDBF, iRecord, i);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
        DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
    {
        if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                        &date.day))
        {
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFWriteNULLAttribute`](../geo.lm2#L4816):**

```lm2
geo\shapelib\DBFWriteNULLAttribute(input_hDBF input_iShape input_iField)
```

**Реализация C:** [dbfopen.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1628)

Источник: [shapefil.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-547) · [Адаптер LMX: geo.lm2:4800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4800) · [dbfadd.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-54)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:547 (shapelib: DBFWriteNULLAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-547) · [Адаптер LMX: geo.lm2:4800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4800)


<a id="method-capi_3a6e4069fc0c46fe"></a>
## `DBFWriteStringAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `pszFieldValue` | `const: @char` | Текстовое значение для записи в выбранное поле базы данных. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteStringAttribute ( DBFHandle hDBF , int iShape , int iField , const char * pszFieldValue )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
{
    if (strcmp(argv[i + 2], "") == 0)
        DBFWriteNULLAttribute(hDBF, iRecord, i);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
        DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
    {
        if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                        &date.day))
        {
            DBFWriteDateAttribute(hDBF, iRecord, i, &date);
        }
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`DBFWriteStringAttribute`](../geo.lm2#L4861):**

```lm2
geo\shapelib\DBFWriteStringAttribute(input_hDBF input_iShape input_iField input_pszFieldValue)
```

**Реализация C:** [dbfopen.c:1614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1614)

Источник: [shapefil.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-544) · [Адаптер LMX: geo.lm2:4850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4850) · [dbfadd.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-56)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:544 (shapelib: DBFWriteStringAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-544) · [Адаптер LMX: geo.lm2:4850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4850)


<a id="method-capi_5b96a251d6b58187"></a>
## `DBFWriteTuple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `hEntity` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `pRawTuple` | `const: @` | Полные исходные байты записи DBF фиксированного размера для записи. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteTuple ( DBFHandle psDBF , int hEntity , const void * pRawTuple )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFWriteTuple`](../geo.lm2#L4769):**

```lm2
geo\shapelib\DBFWriteTuple(input_psDBF input_hEntity input_pRawTuple)
```

**Реализация C:** [dbfopen.c:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1677)

Источник: [shapefil.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-559) · [Адаптер LMX: geo.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4760)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:559 (shapelib: DBFWriteTuple)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-559) · [Адаптер LMX: geo.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4760)


<a id="method-capi_47bba231084448d8"></a>
## `SASetupDefaultHooks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psHooks` | `@SAHooks` | Таблица обработчиков, инициализируемая стандартными файловыми операциями либо их вариантом с путями UTF-8. † |

```c
void SHPAPI_CALL SASetupDefaultHooks ( SAHooks * psHooks )
```

**Нативный результат:** `void`.

**Форма вызова [`SASetupDefaultHooks`](../geo.lm2#L5264):**

```lm2
geo\shapelib\SASetupDefaultHooks(input_psHooks)
```

**Реализация C:** [safileio.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=ru#line-91)

Источник: [shapefil.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5260)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:154 (shapelib: SASetupDefaultHooks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5260)


<a id="method-capi_f8a996e87e68f258"></a>
## `SASetupUtf8Hooks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psHooks` | `@SAHooks` | Таблица обработчиков, инициализируемая стандартными файловыми операциями либо их вариантом с путями UTF-8. † |

```c
void SHPAPI_CALL SASetupUtf8Hooks ( SAHooks * psHooks )
```

**Нативный результат:** `void`.

**Форма вызова [`SASetupUtf8Hooks`](../geo.lm2#L5269):**

```lm2
geo\shapelib\SASetupUtf8Hooks(input_psHooks)
```

**Реализация C:** [safileio.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=ru#line-172)

Источник: [shapefil.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-156) · [Адаптер LMX: geo.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5260)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:156 (shapelib: SASetupUtf8Hooks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-156) · [Адаптер LMX: geo.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5260)


<a id="method-capi_4c3a95578d51f3cf"></a>
## `SBNCloseDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSBN` | `SBNSearchHandle` | Дескриптор открытого дискового пространственного индекса SBN для поиска возможных фигур. † |

```c
void SHPAPI_CALL SBNCloseDiskTree ( SBNSearchHandle hSBN )
```

**Нативный результат:** `void`.

**Форма вызова [`SBNCloseDiskTree`](../geo.lm2#L4532):**

```lm2
geo\shapelib\SBNCloseDiskTree(input_hSBN)
```

**Реализация C:** [sbnsearch.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-498)

Источник: [shapefil.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-405) · [Адаптер LMX: geo.lm2:4528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4528)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:405 (shapelib: SBNCloseDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-405) · [Адаптер LMX: geo.lm2:4528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4528)


<a id="method-capi_04ea363aa761df7f"></a>
## `SBNOpenDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszSBNFilename` | `const: @char` | Путь файла пространственного индекса SBN. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `SBNSearchHandle`.

```c
SBNSearchHandle SHPAPI_CALL SBNOpenDiskTree ( const char * pszSBNFilename , const SAHooks * psHooks )
```

**Нативный результат:** `SBNSearchHandle`.

**Форма вызова [`SBNOpenDiskTree`](../geo.lm2#L5198):**

```lm2
geo\shapelib\SBNOpenDiskTree(input_pszSBNFilename input_psHooks)
```

**Реализация C:** [sbnsearch.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-123)

Источник: [shapefil.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-402) · [Адаптер LMX: geo.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5190)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:402 (shapelib: SBNOpenDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-402) · [Адаптер LMX: geo.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5190)


<a id="method-capi_f530265a350a0308"></a>
## `SBNSearchDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSBN` | `const: SBNSearchHandle` | Дескриптор открытого дискового пространственного индекса SBN для поиска возможных фигур. † |
| `padfBoundsMin` | `const: @double` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `const: @double` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `pnShapeCount` | `@int` | Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом. † |

```c
int SHPAPI_CALL1 ( * ) SBNSearchDiskTree ( const SBNSearchHandle hSBN , const double * padfBoundsMin , const double * padfBoundsMax , int * pnShapeCount )
```

**Нативный результат:** `int SHPAPI_CALL1 ( * )`.

**Форма вызова `SBNSearchDiskTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [sbnsearch.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-858)

Источник: [shapefil.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-408) · [Описание LMX: geospatial_shapelib.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-100)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:408 (shapelib: SBNSearchDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-408) · [Описание LMX: geospatial_shapelib.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-100)


<a id="method-capi_791a9652eb0b7669"></a>
## `SBNSearchDiskTreeInteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSBN` | `const: SBNSearchHandle` | Дескриптор открытого дискового пространственного индекса SBN для поиска возможных фигур. † |
| `bMinX` | `int` | Квантованная минимальная горизонтальная координата поискового прямоугольника. † |
| `bMinY` | `int` | Квантованная минимальная вертикальная координата поискового прямоугольника. † |
| `bMaxX` | `int` | Квантованная максимальная горизонтальная координата поискового прямоугольника. † |
| `bMaxY` | `int` | Квантованная максимальная вертикальная координата поискового прямоугольника. † |
| `pnShapeCount` | `@int` | Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом. † |

```c
int SHPAPI_CALL1 ( * ) SBNSearchDiskTreeInteger ( const SBNSearchHandle hSBN , int bMinX , int bMinY , int bMaxX , int bMaxY , int * pnShapeCount )
```

**Нативный результат:** `int SHPAPI_CALL1 ( * )`.

**Форма вызова `SBNSearchDiskTreeInteger`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [sbnsearch.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-957)

Источник: [shapefil.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-413) · [Описание LMX: geospatial_shapelib.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-101)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:413 (shapelib: SBNSearchDiskTreeInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-413) · [Описание LMX: geospatial_shapelib.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-101)


<a id="method-capi_fbd910666f5636af"></a>
## `SBNSearchFreeIds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `panShapeId` | `@int` | Выделенный массив идентификаторов результата пространственного поиска для освобождения. † |

```c
void SHPAPI_CALL SBNSearchFreeIds ( int * panShapeId )
```

**Нативный результат:** `void`.

**Форма вызова [`SBNSearchFreeIds`](../geo.lm2#L5306):**

```lm2
geo\shapelib\SBNSearchFreeIds(input_panShapeId)
```

**Реализация C:** [sbnsearch.c:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-1015)

Источник: [shapefil.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-417) · [Адаптер LMX: geo.lm2:5302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5302)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:417 (shapelib: SBNSearchFreeIds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-417) · [Адаптер LMX: geo.lm2:5302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5302)


<a id="method-capi_37a064636768b6f6"></a>
## `SHPCheckBoundsOverlap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @double` | Вектор минимальных координат одного из двух сравниваемых ограничивающих прямоугольников. † |
| `arg2` | `const: @double` | Вектор максимальных координат одного из двух сравниваемых ограничивающих прямоугольников. † |
| `arg3` | `const: @double` | Вектор минимальных координат одного из двух сравниваемых ограничивающих прямоугольников. † |
| `arg4` | `const: @double` | Вектор максимальных координат одного из двух сравниваемых ограничивающих прямоугольников. † |
| `arg5` | `int` | Число координатных измерений, используемых ограничивающими прямоугольниками. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPCheckBoundsOverlap ( const double * , const double * , const double * , const double * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPCheckBoundsOverlap`](../geo.lm2#L5216):**

```lm2
geo\shapelib\SHPCheckBoundsOverlap(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

<a id="worked-capi_37a064636768b6f6"></a>
**Пример на LMX · `SHPCheckBoundsOverlap`**

Сверим ответ `SHPCheckBoundsOverlap` с контрольным значением `expected` того же типа.

```lm2
int: observed := geo\shapelib\SHPCheckBoundsOverlap(inputDoublePtr1 inputDoublePtr2 inputDoublePtr3 inputDoublePtr4 inputInt5)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [shptree.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-240)

Источник: [shapefil.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-374) · [Адаптер LMX: geo.lm2:5203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5203) · [shptree.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-240)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:374 (shapelib: SHPCheckBoundsOverlap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-374) · [Адаптер LMX: geo.lm2:5203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5203)


<a id="method-capi_68ee366bec06b40a"></a>
## `SHPClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `SHPHandle` | Открытый набор геометрических данных Shapefile. † |

```c
void SHPAPI_CALL SHPClose ( SHPHandle hSHP )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
/* -------------------------------------------------------------------- */
SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

if (hSHPOut == NULL)
{
    SHPClose(hSHP);
    printf("Unable to create:%s\n", argv[2]);
    exit(1);
}

/* -------------------------------------------------------------------- */
/*  Skim over the list of shapes, printing all the vertices.            */
/* -------------------------------------------------------------------- */
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`SHPClose`](../geo.lm2#L4561):**

```lm2
geo\shapelib\SHPClose(input_hSHP)
```

**Реализация C:** [shpopen.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-896)

Источник: [shapefil.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-316) · [Адаптер LMX: geo.lm2:4557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4557) · [shprewind.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-56)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:316 (shapelib: SHPClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-316) · [Адаптер LMX: geo.lm2:4557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4557)


<a id="method-capi_8f4de9ef3c1ecd4a"></a>
## `SHPCloseDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDiskTree` | `SHPTreeDiskHandle` | Дескриптор открытого дискового пространственного индекса QIX. † |

```c
void SHPAPI_CALL SHPCloseDiskTree ( SHPTreeDiskHandle hDiskTree )
```

**Нативный результат:** `void`.

**Форма вызова [`SHPCloseDiskTree`](../geo.lm2#L4605):**

```lm2
geo\shapelib\SHPCloseDiskTree(input_hDiskTree)
```

**Реализация C:** [shptree.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-704)

Источник: [shapefil.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-386) · [Адаптер LMX: geo.lm2:4601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4601)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:386 (shapelib: SHPCloseDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-386) · [Адаптер LMX: geo.lm2:4601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4601)


<a id="method-capi_b2ed158928c6df30"></a>
## `SHPComputeExtents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psObject` | `@SHPObject` | Геометрический объект Shapefile с вершинами и границами частей. † |

```c
void SHPAPI_CALL SHPComputeExtents ( SHPObject * psObject )
```

**Нативный результат:** `void`.

**Форма вызова [`SHPComputeExtents`](../geo.lm2#L5278):**

```lm2
geo\shapelib\SHPComputeExtents(input_psObject)
```

**Реализация C:** [shpopen.c:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1203)

Источник: [shapefil.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-304) · [Адаптер LMX: geo.lm2:5274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5274)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:304 (shapelib: SHPComputeExtents)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-304) · [Адаптер LMX: geo.lm2:5274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5274)


<a id="method-capi_11a4e0339e3e6710"></a>
## `SHPCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const: @char` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `nShapeType` | `int` | Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPCreate ( const char * pszShapeFile , int nShapeType )
```

**Нативный результат:** `SHPHandle`.

**Фрагмент исходного примера:**

```c
SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

/* -------------------------------------------------------------------- */
/*      Create output shapefile.                                        */
/* -------------------------------------------------------------------- */
SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

if (hSHPOut == NULL)
{
    SHPClose(hSHP);
    printf("Unable to create:%s\n", argv[2]);
    exit(1);
}
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`SHPCreate`](../geo.lm2#L5158):**

```lm2
geo\shapelib\SHPCreate(input_pszShapeFile input_nShapeType)
```

**Реализация C:** [shpopen.c:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-992)

Источник: [shapefil.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:5151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5151) · [shprewind.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-52)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:292 (shapelib: SHPCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:5151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5151)


<a id="method-capi_7eeca180b22e557a"></a>
## `SHPCreateLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const: @char` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `nShapeType` | `int` | Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPCreateLL ( const char * pszShapeFile , int nShapeType , const SAHooks * psHooks )
```

**Нативный результат:** `SHPHandle`.

**Форма вызова [`SHPCreateLL`](../geo.lm2#L5173):**

```lm2
geo\shapelib\SHPCreateLL(input_pszShapeFile input_nShapeType input_psHooks)
```

**Реализация C:** [shpopen.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1008)

Источник: [shapefil.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:5163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5163)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:293 (shapelib: SHPCreateLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:5163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5163)


<a id="method-capi_b3659026b8636f48"></a>
## `SHPCreateObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nSHPType` | `int` | Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность. † |
| `nShapeId` | `int` | Идентификатор записи фигуры, сохраняемый в создаваемом геометрическом объекте. † |
| `nParts` | `int` | Число составных частей либо колец геометрии. † |
| `panPartStart` | `const: @int` | Начальный индекс каждой части геометрии в массиве вершин. † |
| `panPartType` | `const: @int` | Код типа каждой части геометрии, в особенности составных поверхностей. † |
| `nVertices` | `int` | Полное число вершин в переданных массивах координат. † |
| `padfX` | `const: @double` | Массив горизонтальных координат X, по одной на вершину. † |
| `padfY` | `const: @double` | Массив вертикальных координат Y, по одной на вершину. † |
| `padfZ` | `const: @double` | Необязательный массив высотных координат Z, по одной на вершину. † |
| `padfM` | `const: @double` | Необязательный массив измеряемых значений для каждой вершины. † |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPCreateObject ( int nSHPType , int nShapeId , int nParts , const int * panPartStart , const int * panPartType , int nVertices , const double * padfX , const double * padfY , const double * padfZ , const double * padfM )
```

**Нативный результат:** `SHPObject SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPCreateObject`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Фрагмент исходного примера:**

```c

/* -------------------------------------------------------------------- */
/*      Write the new entity to the shape file.                         */
/* -------------------------------------------------------------------- */
SHPObject *psObject =
    SHPCreateObject(nShapeType, -1, nParts, panParts, NULL, nVertices,
                    padfX, padfY, padfZ, padfM);
SHPWriteObject(hSHP, -1, psObject);
SHPDestroyObject(psObject);

SHPClose(hSHP);

free(panParts);
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Реализация C:** [shpopen.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1238)

Источник: [shapefil.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-306) · [Описание LMX: geospatial_shapelib.lmx:112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-112) · [shpadd.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpadd.c&lang=ru#line-132)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:306 (shapelib: SHPCreateObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-306) · [Описание LMX: geospatial_shapelib.lmx:112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-112)


<a id="method-capi_0566945f89c56218"></a>
## `SHPCreateSimpleObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nSHPType` | `int` | Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность. † |
| `nVertices` | `int` | Полное число вершин в переданных массивах координат. † |
| `padfX` | `const: @double` | Массив горизонтальных координат X, по одной на вершину. † |
| `padfY` | `const: @double` | Массив вертикальных координат Y, по одной на вершину. † |
| `padfZ` | `const: @double` | Необязательный массив высотных координат Z, по одной на вершину. † |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPCreateSimpleObject ( int nSHPType , int nVertices , const double * padfX , const double * padfY , const double * padfZ )
```

**Нативный результат:** `SHPObject SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPCreateSimpleObject`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shpopen.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1376)

Источник: [shapefil.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-311) · [Описание LMX: geospatial_shapelib.lmx:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-113)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:311 (shapelib: SHPCreateSimpleObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-311) · [Описание LMX: geospatial_shapelib.lmx:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-113)


<a id="method-capi_31ecc794d54302bf"></a>
## `SHPCreateTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `nDimension` | `int` | Число координатных измерений, используемых ограничивающими прямоугольниками. † |
| `nMaxDepth` | `int` | Максимальная глубина разбиения дерева пространственного поиска. † |
| `padfBoundsMin` | `const: @double` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `const: @double` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |

```c
SHPTree SHPAPI_CALL1 ( * ) SHPCreateTree ( SHPHandle hSHP , int nDimension , int nMaxDepth , const double * padfBoundsMin , const double * padfBoundsMax )
```

**Нативный результат:** `SHPTree SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPCreateTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shptree.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-80)

Источник: [shapefil.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-361) · [Описание LMX: geospatial_shapelib.lmx:114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-114)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:361 (shapelib: SHPCreateTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-361) · [Описание LMX: geospatial_shapelib.lmx:114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-114)


<a id="method-capi_7a08f69b99bbac8d"></a>
## `SHPDestroyObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psObject` | `@SHPObject` | Геометрический объект Shapefile с вершинами и границами частей. † |

```c
void SHPAPI_CALL SHPDestroyObject ( SHPObject * psObject )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
{
    SHPObject *psShape = SHPReadObject(hSHP, i);
    if (SHPRewindObject(hSHP, psShape))
        nInvalidCount++;
    SHPWriteObject(hSHPOut, -1, psShape);
    SHPDestroyObject(psShape);
}

SHPClose(hSHP);
SHPClose(hSHPOut);

printf("%d objects rewound.\n", nInvalidCount);

```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`SHPDestroyObject`](../geo.lm2#L5283):**

```lm2
geo\shapelib\SHPDestroyObject(input_psObject)
```

**Реализация C:** [shpopen.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2859)

Источник: [shapefil.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:5274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5274) · [shprewind.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-72)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:303 (shapelib: SHPDestroyObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:5274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5274)


<a id="method-capi_5b182e810949179a"></a>
## `SHPDestroyTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `@SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |

```c
void SHPAPI_CALL SHPDestroyTree ( SHPTree * hTree )
```

**Нативный результат:** `void`.

**Форма вызова [`SHPDestroyTree`](../geo.lm2#L5292):**

```lm2
geo\shapelib\SHPDestroyTree(input_hTree)
```

**Реализация C:** [shptree.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-227)

Источник: [shapefil.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-363) · [Адаптер LMX: geo.lm2:5288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5288)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:363 (shapelib: SHPDestroyTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-363) · [Адаптер LMX: geo.lm2:5288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5288)


<a id="method-capi_9b7c26a8f172ed1b"></a>
## `SHPGetInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `const: SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `pnEntities` | `@int` | Принимает число геометрических записей набора данных. † |
| `pnShapeType` | `@int` | Принимает код типа геометрии набора данных. † |
| `padfMinBound` | `@double` | Принимает минимальные границы набора данных по X, Y, Z и M. † |
| `padfMaxBound` | `@double` | Принимает максимальные границы набора данных по X, Y, Z и M. † |

```c
void SHPAPI_CALL SHPGetInfo ( const SHPHandle hSHP , int * pnEntities , int * pnShapeType , double * padfMinBound , double * padfMaxBound )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c

int nShapeType;
int nEntities;
double adfMinBound[4];
double adfMaxBound[4];
SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

/* -------------------------------------------------------------------- */
/*      Create output shapefile.                                        */
/* -------------------------------------------------------------------- */
SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

if (hSHPOut == NULL)
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`SHPGetInfo`](../geo.lm2#L5072):**

```lm2
geo\shapelib\SHPGetInfo(input_hSHP input_pnEntities input_pnShapeType input_padfMinBound input_padfMaxBound)
```

**Реализация C:** [shpopen.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-963)

Источник: [shapefil.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-295) · [Адаптер LMX: geo.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5060) · [shprewind.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-47)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:295 (shapelib: SHPGetInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-295) · [Адаптер LMX: geo.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5060)


<a id="method-capi_b18d30bf83dba872"></a>
## `SHPOpen`

будет NULL, так как нет необходимости держать файл SHX открытым.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const: @char` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `pszAccess` | `const: @char` | Режим файлового доступа для чтения либо изменения набора данных. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpen ( const char * pszShapeFile , const char * pszAccess )
```

**Нативный результат:** `SHPHandle`.

**Фрагмент исходного примера:**

```c
}

/* -------------------------------------------------------------------- */
/*      Open the passed shapefile.                                      */
/* -------------------------------------------------------------------- */
SHPHandle hSHP = SHPOpen(argv[1], "rb");

if (hSHP == NULL)
{
    printf("Unable to open:%s\n", argv[1]);
    exit(1);
}

```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`SHPOpen`](../geo.lm2#L4665):**

```lm2
geo\shapelib\SHPOpen(input_pszShapeFile input_pszAccess)
```

<a id="worked-capi_b18d30bf83dba872"></a>
**Пример на LMX · `SHPOpen`**

Соберём входные данные для `SHPOpen` в одном описании метода.

```lm2
ReadSHPOpen:
    const: @char: pszShapeFile
    const: @char: pszAccess
    return: geo\shapelib\SHPHandle
    run:
        return: geo\shapelib\SHPOpen(pszShapeFile pszAccess)
```

При вызове `run` получим значение типа `SHPHandle`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [shpopen.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-225)

Источник: [shapefil.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-272) · [Адаптер LMX: geo.lm2:4657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4657) · [shapefil.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-273) · [Адаптер LMX: geo.lm2:4657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4657) · [shprewind.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-35)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:273 (shapelib: SHPOpen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-273) · [Адаптер LMX: geo.lm2:4657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4657)


<a id="method-capi_8a06921562df298b"></a>
## `SHPOpenDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszQIXFilename` | `const: @char` | Путь файла пространственного индекса QIX. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `SHPTreeDiskHandle`.

```c
SHPTreeDiskHandle SHPAPI_CALL SHPOpenDiskTree ( const char * pszQIXFilename , const SAHooks * psHooks )
```

**Нативный результат:** `SHPTreeDiskHandle`.

**Форма вызова [`SHPOpenDiskTree`](../geo.lm2#L5186):**

```lm2
geo\shapelib\SHPOpenDiskTree(input_pszQIXFilename input_psHooks)
```

**Реализация C:** [shptree.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-674)

Источник: [shapefil.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-383) · [Адаптер LMX: geo.lm2:5178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5178)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:383 (shapelib: SHPOpenDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-383) · [Адаптер LMX: geo.lm2:5178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5178)


<a id="method-capi_8937de5c81c6209b"></a>
## `SHPOpenLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const: @char` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `pszAccess` | `const: @char` | Режим файлового доступа для чтения либо изменения набора данных. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpenLL ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Нативный результат:** `SHPHandle`.

**Форма вызова [`SHPOpenLL`](../geo.lm2#L5115):**

```lm2
geo\shapelib\SHPOpenLL(input_pszShapeFile input_pszAccess input_psHooks)
```

**Реализация C:** [shpopen.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-259)

Источник: [shapefil.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-275) · [Адаптер LMX: geo.lm2:5105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5105)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:275 (shapelib: SHPOpenLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-275) · [Адаптер LMX: geo.lm2:5105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5105)


<a id="method-capi_8c58646909f7a763"></a>
## `SHPOpenLLEx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const: @char` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `pszAccess` | `const: @char` | Режим файлового доступа для чтения либо изменения набора данных. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |
| `bRestoreSHX` | `int` | Ненулевое значение разрешает восстановление отсутствующего либо повреждённого индекса SHX по геометрическим записям. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpenLLEx ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks , int bRestoreSHX )
```

**Нативный результат:** `SHPHandle`.

**Форма вызова [`SHPOpenLLEx`](../geo.lm2#L5146):**

```lm2
geo\shapelib\SHPOpenLLEx(input_pszShapeFile input_pszAccess input_psHooks input_bRestoreSHX)
```

**Реализация C:** [shpopen.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-630)

Источник: [shapefil.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-278) · [Адаптер LMX: geo.lm2:5134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5134)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:278 (shapelib: SHPOpenLLEx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-278) · [Адаптер LMX: geo.lm2:5134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5134)


<a id="method-capi_991d29616347106a"></a>
## `SHPPartTypeName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nPartType` | `int` | Код типа части составной поверхности, имя которого запрашивается. † |

```c
const char SHPAPI_CALL1 ( * ) SHPPartTypeName ( int nPartType )
```

**Нативный результат:** `const char SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPPartTypeName`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Фрагмент исходного примера:**

```c
for (int j = 0, iPart = 1; j < psShape->nVertices; j++)
{
    const char *pszPartType = "";

    if (j == 0 && psShape->nParts > 0)
        pszPartType = SHPPartTypeName(psShape->panPartType[0]);

    const char *pszPlus;
    if (iPart < psShape->nParts && psShape->panPartStart[iPart] == j)
    {
        pszPartType = SHPPartTypeName(psShape->panPartType[iPart]);
        iPart++;
        pszPlus = "+";
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Реализация C:** [shpopen.c:2828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2828)

Источник: [shapefil.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-320) · [Описание LMX: geospatial_shapelib.lmx:122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-122) · [shpdump.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpdump.c&lang=ru#line-134)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:320 (shapelib: SHPPartTypeName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-320) · [Описание LMX: geospatial_shapelib.lmx:122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-122)


<a id="method-capi_2fe98898c5771bee"></a>
## `SHPReadObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `const: SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `iShape` | `int` | Индекс читаемой геометрической записи, начиная с нуля. † |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPReadObject ( const SHPHandle hSHP , int iShape )
```

**Нативный результат:** `SHPObject SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPReadObject`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Фрагмент исходного примера:**

```c
/* -------------------------------------------------------------------- */
int nInvalidCount = 0;

for (int i = 0; i < nEntities; i++)
{
    SHPObject *psShape = SHPReadObject(hSHP, i);
    if (SHPRewindObject(hSHP, psShape))
        nInvalidCount++;
    SHPWriteObject(hSHPOut, -1, psShape);
    SHPDestroyObject(psShape);
}

SHPClose(hSHP);
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Реализация C:** [shpopen.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1963)

Источник: [shapefil.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-299) · [Описание LMX: geospatial_shapelib.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-123) · [shprewind.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-68)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:299 (shapelib: SHPReadObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-299) · [Описание LMX: geospatial_shapelib.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-123)


<a id="method-capi_55725f896c611139"></a>
## `SHPRestoreSHX`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const: @char` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `pszAccess` | `const: @char` | Режим файлового доступа для чтения либо изменения набора данных. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPRestoreSHX ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPRestoreSHX`](../geo.lm2#L5129):**

```lm2
geo\shapelib\SHPRestoreSHX(input_pszShapeFile input_pszAccess input_psHooks)
```

**Реализация C:** [shpopen.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-653)

Источник: [shapefil.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-282) · [Адаптер LMX: geo.lm2:5119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5119)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:282 (shapelib: SHPRestoreSHX)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-282) · [Адаптер LMX: geo.lm2:5119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5119)


<a id="method-capi_25914c3275f012fe"></a>
## `SHPRewindObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `const: SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `psObject` | `@SHPObject` | Геометрический объект Shapefile с вершинами и границами частей. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPRewindObject ( const SHPHandle hSHP , SHPObject * psObject )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
int nInvalidCount = 0;

for (int i = 0; i < nEntities; i++)
{
    SHPObject *psShape = SHPReadObject(hSHP, i);
    if (SHPRewindObject(hSHP, psShape))
        nInvalidCount++;
    SHPWriteObject(hSHPOut, -1, psShape);
    SHPDestroyObject(psShape);
}

SHPClose(hSHP);
SHPClose(hSHPOut);
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`SHPRewindObject`](../geo.lm2#L5055):**

```lm2
geo\shapelib\SHPRewindObject(input_hSHP input_psObject)
```

**Реализация C:** [shpopen.c:2999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2999)

Источник: [shapefil.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-314) · [Адаптер LMX: geo.lm2:5048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5048) · [shprewind.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-69)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:314 (shapelib: SHPRewindObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-314) · [Адаптер LMX: geo.lm2:5048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5048)


<a id="method-capi_f0a5bf44ffab8850"></a>
## `SHPSearchDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `padfBoundsMin` | `@double` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `@double` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `pnShapeCount` | `@int` | Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом. † |

```c
int SHPAPI_CALL1 ( * ) SHPSearchDiskTree ( FILE * fp , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )
```

**Нативный результат:** `int SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPSearchDiskTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shptree.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-889)

Источник: [shapefil.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-378) · [Описание LMX: geospatial_shapelib.lmx:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-126)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:378 (shapelib: SHPSearchDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-378) · [Описание LMX: geospatial_shapelib.lmx:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-126)


<a id="method-capi_1e152f7c09b5ebbe"></a>
## `SHPSearchDiskTreeEx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDiskTree` | `const: SHPTreeDiskHandle` | Дескриптор открытого дискового пространственного индекса QIX. † |
| `padfBoundsMin` | `@double` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `@double` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `pnShapeCount` | `@int` | Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом. † |

```c
int SHPAPI_CALL1 ( * ) SHPSearchDiskTreeEx ( const SHPTreeDiskHandle hDiskTree , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )
```

**Нативный результат:** `int SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPSearchDiskTreeEx`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shptree.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-911)

Источник: [shapefil.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-389) · [Описание LMX: geospatial_shapelib.lmx:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-127)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:389 (shapelib: SHPSearchDiskTreeEx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-389) · [Описание LMX: geospatial_shapelib.lmx:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-127)


<a id="method-capi_a0282fee59cb9890"></a>
## `SHPSetFastModeReadObject`

type. Запрещено освобождать под рукой любой из member-pointer structure SHPObject.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `bFastMode` | `int` | Ненулевое значение включает повторное использование внутреннего геометрического объекта при чтении. † |

```c
void SHPAPI_CALL SHPSetFastModeReadObject ( SHPHandle hSHP , int bFastMode )
```

**Нативный результат:** `void`.

**Форма вызова [`SHPSetFastModeReadObject`](../geo.lm2#L4951):**

```lm2
geo\shapelib\SHPSetFastModeReadObject(input_hSHP input_bFastMode)
```

**Реализация C:** [shpopen.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-942)

Источник: [shpopen.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-941) · [shapefil.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-289) · [Адаптер LMX: geo.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4944) · [shapefil.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-290) · [Адаптер LMX: geo.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4944)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:290 (shapelib: SHPSetFastModeReadObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-290) · [Адаптер LMX: geo.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4944)


<a id="method-capi_5f7510919ab37825"></a>
## `SHPTreeAddShapeId`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `@SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |
| `psObject` | `@SHPObject` | Геометрический объект Shapefile с вершинами и границами частей. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPTreeAddShapeId ( SHPTree * hTree , SHPObject * psObject )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPTreeAddShapeId`](../geo.lm2#L5255):**

```lm2
geo\shapelib\SHPTreeAddShapeId(input_hTree input_psObject)
```

**Реализация C:** [shptree.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-488)

Источник: [shapefil.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-367) · [Адаптер LMX: geo.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5248)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:367 (shapelib: SHPTreeAddShapeId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-367) · [Адаптер LMX: geo.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5248)


<a id="method-capi_d3c56df7173035f8"></a>
## `SHPTreeFindLikelyShapes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `const: @SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |
| `padfBoundsMin` | `@double` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `@double` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `arg4` | `@int` | Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом. † |

```c
int SHPAPI_CALL1 ( * ) SHPTreeFindLikelyShapes ( const SHPTree * hTree , double * padfBoundsMin , double * padfBoundsMax , int * )
```

**Нативный результат:** `int SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPTreeFindLikelyShapes`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shptree.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-570)

Источник: [shapefil.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-372) · [Описание LMX: geospatial_shapelib.lmx:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-130) · [shptree.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-570)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:372 (shapelib: SHPTreeFindLikelyShapes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-372) · [Описание LMX: geospatial_shapelib.lmx:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-130)


<a id="method-capi_85395151d9e10ae6"></a>
## `SHPTreeTrimExtraNodes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `@SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |

```c
void SHPAPI_CALL SHPTreeTrimExtraNodes ( SHPTree * hTree )
```

**Нативный результат:** `void`.

**Форма вызова [`SHPTreeTrimExtraNodes`](../geo.lm2#L5297):**

```lm2
geo\shapelib\SHPTreeTrimExtraNodes(input_hTree)
```

**Реализация C:** [shptree.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-659)

Источник: [shapefil.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-369) · [Адаптер LMX: geo.lm2:5288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5288)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:369 (shapelib: SHPTreeTrimExtraNodes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-369) · [Адаптер LMX: geo.lm2:5288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5288)


<a id="method-capi_613f2e10d654faa4"></a>
## `SHPTypeName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nSHPType` | `int` | Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность. † |

```c
const char SHPAPI_CALL1 ( * ) SHPTypeName ( int nSHPType )
```

**Нативный результат:** `const char SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPTypeName`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Фрагмент исходного примера:**

```c
int nShapeType;
double adfMinBound[4];
double adfMaxBound[4];
SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

printf("Shapefile Type: %s   # of Shapes: %d\n\n", SHPTypeName(nShapeType),
       nEntities);

printf("File Bounds: (%.*g,%.*g,%.*g,%.*g)\n"
       "         to  (%.*g,%.*g,%.*g,%.*g)\n",
       nPrecision, adfMinBound[0], nPrecision, adfMinBound[1], nPrecision,
       adfMinBound[2], nPrecision, adfMinBound[3], nPrecision,
       adfMaxBound[0], nPrecision, adfMaxBound[1], nPrecision,
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Реализация C:** [shpopen.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2773)

Источник: [shapefil.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-319) · [Описание LMX: geospatial_shapelib.lmx:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-132) · [shpdump.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpdump.c&lang=ru#line-76)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:319 (shapelib: SHPTypeName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-319) · [Описание LMX: geospatial_shapelib.lmx:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-132)


<a id="method-capi_6f7d8482a9651d68"></a>
## `SHPWriteHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `SHPHandle` | Открытый набор геометрических данных Shapefile. † |

```c
void SHPAPI_CALL SHPWriteHeader ( SHPHandle hSHP )
```

**Нативный результат:** `void`.

**Форма вызова [`SHPWriteHeader`](../geo.lm2#L4566):**

```lm2
geo\shapelib\SHPWriteHeader(input_hSHP)
```

**Реализация C:** [shpopen.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-62)

Источник: [shapefil.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-317) · [Адаптер LMX: geo.lm2:4557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4557)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:317 (shapelib: SHPWriteHeader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-317) · [Адаптер LMX: geo.lm2:4557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4557)


<a id="method-capi_230f57fb958e9660"></a>
## `SHPWriteObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `iShape` | `int` | Индекс заменяемой геометрической записи либо -1 для добавления новой. † |
| `psObject` | `const: @SHPObject` | Геометрический объект Shapefile с вершинами и границами частей. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPWriteObject ( SHPHandle hSHP , int iShape , const SHPObject * psObject )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
for (int i = 0; i < nEntities; i++)
{
    SHPObject *psShape = SHPReadObject(hSHP, i);
    if (SHPRewindObject(hSHP, psShape))
        nInvalidCount++;
    SHPWriteObject(hSHPOut, -1, psShape);
    SHPDestroyObject(psShape);
}

SHPClose(hSHP);
SHPClose(hSHPOut);

printf("%d objects rewound.\n", nInvalidCount);
```

Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

**Форма вызова [`SHPWriteObject`](../geo.lm2#L4965):**

```lm2
geo\shapelib\SHPWriteObject(input_hSHP input_iShape input_psObject)
```

**Реализация C:** [shpopen.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1390)

Источник: [shapefil.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-300) · [Адаптер LMX: geo.lm2:4956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4956) · [shprewind.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-71)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:300 (shapelib: SHPWriteObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-300) · [Адаптер LMX: geo.lm2:4956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4956)


<a id="method-capi_4f9b22497cf685ed"></a>
## `SHPWriteTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `@SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |
| `pszFilename` | `const: @char` | Целевой путь сериализованного пространственного дерева. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPWriteTree ( SHPTree * hTree , const char * pszFilename )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPWriteTree`](../geo.lm2#L5228):**

```lm2
geo\shapelib\SHPWriteTree(input_hTree input_pszFilename)
```

**Реализация C:** [shptree.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-1042)

Источник: [shapefil.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-365) · [Адаптер LMX: geo.lm2:5221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5221)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:365 (shapelib: SHPWriteTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-365) · [Адаптер LMX: geo.lm2:5221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5221)


<a id="method-capi_82676b43bf6f6f65"></a>
## `SHPWriteTreeLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `@SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |
| `pszFilename` | `const: @char` | Целевой путь сериализованного пространственного дерева. † |
| `psHooks` | `const: @SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPWriteTreeLL ( SHPTree * hTree , const char * pszFilename , const SAHooks * psHooks )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPWriteTreeLL`](../geo.lm2#L5243):**

```lm2
geo\shapelib\SHPWriteTreeLL(input_hTree input_pszFilename input_psHooks)
```

**Реализация C:** [shptree.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-1055)

Источник: [shapefil.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-393) · [Адаптер LMX: geo.lm2:5233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5233)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:393 (shapelib: SHPWriteTreeLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-393) · [Адаптер LMX: geo.lm2:5233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5233)
