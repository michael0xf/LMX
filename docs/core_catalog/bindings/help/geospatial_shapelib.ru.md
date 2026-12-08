# geospatial:shapelib — справка по методам

Закреплённая версия исходников: `1.6.3`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_e62ed04d199d72a8"></a>
## `DBFAddField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `pszFieldName` | `const_char_ptr` | Имя поля базы данных для создания либо поиска. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFAddField`](../geo.lm2#L4741):**

```lm2
geo\shapelib\DBFAddField(input_hDBF input_pszFieldName input_eType input_nWidth input_nDecimals)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-786)

Источник: [shapefil.h:505](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505) · [dbfcreate.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L48)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFAddField](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505)


<a id="method-capi_6311a53e49a54560"></a>
## `DBFAddNativeFieldType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `pszFieldName` | `const_char_ptr` | Имя поля базы данных для создания либо поиска. † |
| `chType` | `char` | Собственный однобуквенный код типа поля DBF. † |
| `nWidth` | `int` | Ширина поля в байтах каждой записи DBF фиксированного размера. † |
| `nDecimals` | `int` | Объявленное число десятичных знаков дробной части числового поля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFAddNativeFieldType ( DBFHandle hDBF , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFAddNativeFieldType`](../geo.lm2#L4759):**

```lm2
geo\shapelib\DBFAddNativeFieldType(input_hDBF input_pszFieldName input_chType input_nWidth input_nDecimals)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-831)

Источник: [shapefil.h:508](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFAddNativeFieldType](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)


<a id="method-capi_f2143ce33fd2ba06"></a>
## `DBFAlterFieldDefn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `pszFieldName` | `const_char_ptr` | Имя поля базы данных для создания либо поиска. † |
| `chType` | `char` | Собственный однобуквенный код типа поля DBF. † |
| `nWidth` | `int` | Ширина поля в байтах каждой записи DBF фиксированного размера. † |
| `nDecimals` | `int` | Объявленное число десятичных знаков дробной части числового поля. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFAlterFieldDefn ( DBFHandle psDBF , int iField , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFAlterFieldDefn`](../geo.lm2#L4813):**

```lm2
geo\shapelib\DBFAlterFieldDefn(input_psDBF input_iField input_pszFieldName input_chType input_nWidth input_nDecimals)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:2191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2191)

Источник: [shapefil.h:516](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFAlterFieldDefn](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)


<a id="method-capi_118b2ecd01496d0c"></a>
## `DBFCloneEmpty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |
| `pszFilename` | `const_char_ptr` | Путь файла атрибутов DBF для открытия либо создания. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCloneEmpty ( const DBFHandle psDBF , const char * pszFilename )
```

**Нативный результат:** `DBFHandle`.

**Форма вызова [`DBFCloneEmpty`](../geo.lm2#L5046):**

```lm2
geo\shapelib\DBFCloneEmpty(input_psDBF input_pszFilename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1747)

Источник: [shapefil.h:566](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFCloneEmpty](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFClose`](../geo.lm2#L4476):**

```lm2
geo\shapelib\DBFClose(input_hDBF)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-594)

Источник: [shapefil.h:569](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569) · [dbfadd.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L41)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFClose](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569)


<a id="method-capi_43432f4ea6b843f3"></a>
## `DBFCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Путь файла атрибутов DBF для открытия либо создания. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFCreate`](../geo.lm2#L4711):**

```lm2
geo\shapelib\DBFCreate(input_pszDBFFile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-643)

Источник: [shapefil.h:496](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496) · [dbfcreate.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L33)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFCreate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496)


<a id="method-capi_1f800c34a0e6a274"></a>
## `DBFCreateEx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Путь файла атрибутов DBF для открытия либо создания. † |
| `pszCodePage` | `const_char_ptr` | Идентификатор кодовой страницы, задающий кодирование текста полей DBF. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreateEx ( const char * pszDBFFile , const char * pszCodePage )
```

**Нативный результат:** `DBFHandle`.

**Форма вызова [`DBFCreateEx`](../geo.lm2#L4702):**

```lm2
geo\shapelib\DBFCreateEx(input_pszDBFFile input_pszCodePage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-654)

Источник: [shapefil.h:497](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFCreateEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)


<a id="method-capi_bbbc9d39eeb277e8"></a>
## `DBFCreateLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Путь файла атрибутов DBF для открытия либо создания. † |
| `pszCodePage` | `const_char_ptr` | Идентификатор кодовой страницы, задающий кодирование текста полей DBF. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreateLL ( const char * pszDBFFile , const char * pszCodePage , const SAHooks * psHooks )
```

**Нативный результат:** `DBFHandle`.

**Форма вызова [`DBFCreateLL`](../geo.lm2#L5157):**

```lm2
geo\shapelib\DBFCreateLL(input_pszDBFFile input_pszCodePage input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-670)

Источник: [shapefil.h:499](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFCreateLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)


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

**Форма вызова [`DBFDeleteField`](../geo.lm2#L4783):**

```lm2
geo\shapelib\DBFDeleteField(input_hDBF input_iField)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1917)

Источник: [shapefil.h:512](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFDeleteField](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)


<a id="method-capi_9ad92e988e9cfd97"></a>
## `DBFGetCodePage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |

```c
const char SHPAPI_CALL1 ( * ) DBFGetCodePage ( const DBFHandle psDBF )
```

**Нативный результат:** `const char SHPAPI_CALL1 ( * )`.

**Форма вызова `DBFGetCodePage`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [dbfopen.c:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1904)

Источник: [shapefil.h:573](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetCodePage](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)


<a id="method-capi_cf7b23ed3f7790a9"></a>
## `DBFGetFieldCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFGetFieldCount`](../geo.lm2#L4603):**

```lm2
geo\shapelib\DBFGetFieldCount(input_psDBF)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1304)

Источник: [shapefil.h:503](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503) · [dbfadd.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L37)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetFieldCount](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503)


<a id="method-capi_d524bfcb5be7ea8c"></a>
## `DBFGetFieldIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |
| `pszFieldName` | `const_char_ptr` | Имя поля базы данных для создания либо поиска. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFGetFieldIndex ( const DBFHandle psDBF , const char * pszFieldName )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFGetFieldIndex`](../geo.lm2#L5035):**

```lm2
geo\shapelib\DBFGetFieldIndex(input_psDBF input_pszFieldName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1824)

Источник: [shapefil.h:524](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetFieldIndex](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)


<a id="method-capi_dd4e9e59dd08320b"></a>
## `DBFGetFieldInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFGetFieldInfo`](../geo.lm2#L5101):**

```lm2
geo\shapelib\DBFGetFieldInfo(input_psDBF input_iField input_pszFieldName input_pnWidth input_pnDecimals)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1328)

Источник: [shapefil.h:520](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520) · [dbfadd.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L55)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetFieldInfo](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520)


<a id="method-capi_7dd94e292b6d6e8d"></a>
## `DBFGetNativeFieldType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFGetNativeFieldType`](../geo.lm2#L5058):**

```lm2
geo\shapelib\DBFGetNativeFieldType(input_hDBF input_iField)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1808)

Источник: [shapefil.h:571](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571) · [dbfdump.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L87)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetNativeFieldType](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571)


<a id="method-capi_f8c7fffdff3fb2f1"></a>
## `DBFGetRecordCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFGetRecordCount`](../geo.lm2#L4608):**

```lm2
geo\shapelib\DBFGetRecordCount(input_psDBF)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1315)

Источник: [shapefil.h:504](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504) · [dbfadd.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L45)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetRecordCount](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504)


<a id="method-capi_1cd9ebcaca83029b"></a>
## `DBFIsAttributeNULL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFIsAttributeNULL`](../geo.lm2#L5083):**

```lm2
geo\shapelib\DBFIsAttributeNULL(input_hDBF input_iShape input_iField)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1286)

Источник: [shapefil.h:537](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537) · [dbfdump.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L160)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFIsAttributeNULL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537)


<a id="method-capi_19f0b0ac9cd76dc8"></a>
## `DBFIsRecordDeleted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Открытая таблица атрибутов DBF. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFIsRecordDeleted`](../geo.lm2#L5069):**

```lm2
geo\shapelib\DBFIsRecordDeleted(input_psDBF input_iShape)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1845)

Источник: [shapefil.h:562](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562) · [dbfdump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L230)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFIsRecordDeleted](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562)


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

**Форма вызова [`DBFMarkRecordDeleted`](../geo.lm2#L4887):**

```lm2
geo\shapelib\DBFMarkRecordDeleted(input_psDBF input_iShape input_bIsDeleted)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1869)

Источник: [shapefil.h:563](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFMarkRecordDeleted](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)


<a id="method-capi_5bac70c4629dca64"></a>
## `DBFOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Путь файла атрибутов DBF для открытия либо создания. † |
| `pszAccess` | `const_char_ptr` | Режим файлового доступа для чтения либо изменения набора данных. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFOpen ( const char * pszDBFFile , const char * pszAccess )
```

Обычно следует использовать только символы 254. Мы терпим 255 исторически.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFOpen`](../geo.lm2#L4691):**

```lm2
geo\shapelib\DBFOpen(input_pszDBFFile input_pszAccess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-304)

Источник: [shapefil.h:488](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L488) · [shapefil.h:491](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491) · [dbfadd.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L29)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFOpen](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491)


<a id="method-capi_ed7a8a5e03b1f371"></a>
## `DBFOpenLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Путь файла атрибутов DBF для открытия либо создания. † |
| `pszAccess` | `const_char_ptr` | Режим файлового доступа для чтения либо изменения набора данных. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFOpenLL ( const char * pszDBFFile , const char * pszAccess , const SAHooks * psHooks )
```

**Нативный результат:** `DBFHandle`.

**Форма вызова [`DBFOpenLL`](../geo.lm2#L5144):**

```lm2
geo\shapelib\DBFOpenLL(input_pszDBFFile input_pszAccess input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-337)

Источник: [shapefil.h:493](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFOpenLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)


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

**Форма вызова [`DBFReadDateAttribute`](../geo.lm2#L4841):**

```lm2
geo\shapelib\DBFReadDateAttribute(input_hDBF input_iShape input_iField)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1195)

Источник: [shapefil.h:535](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadDateAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFReadDoubleAttribute`](../geo.lm2#L4854):**

```lm2
geo\shapelib\DBFReadDoubleAttribute(input_hDBF input_iShape input_iField)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1151)

Источник: [shapefil.h:529](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529) · [dbfdump.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L189)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadDoubleAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFReadIntegerAttribute`](../geo.lm2#L4867):**

```lm2
geo\shapelib\DBFReadIntegerAttribute(input_hDBF input_iShape input_iField)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1133)

Источник: [shapefil.h:527](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527) · [dbfdump.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L183)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadIntegerAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Реализация C:** [dbfopen.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1183)

Источник: [shapefil.h:534](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534) · [dbfdump.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L195)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadLogicalAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Реализация C:** [dbfopen.c:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1170)

Источник: [shapefil.h:532](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532) · [dbfdump.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L177)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadStringAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532)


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

Источник: [shapefil.h:558](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadTuple](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)


<a id="method-capi_0abc0284029bac60"></a>
## `DBFReorderFields`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `panMap` | `const_int_ptr` | Массив новых позиций с прежним индексом поля, помещаемого в каждую позицию. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFReorderFields ( DBFHandle psDBF , const int * panMap )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFReorderFields`](../geo.lm2#L4771):**

```lm2
geo\shapelib\DBFReorderFields(input_psDBF input_panMap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2045)

Источник: [shapefil.h:514](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReorderFields](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)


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

**Форма вызова [`DBFSetLastModifiedDate`](../geo.lm2#L4981):**

```lm2
geo\shapelib\DBFSetLastModifiedDate(input_psDBF input_nYYSince1900 input_nMM input_nDD)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-290)

Источник: [shapefil.h:575](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFSetLastModifiedDate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)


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

**Форма вызова [`DBFSetWriteEndOfFileChar`](../geo.lm2#L4793):**

```lm2
geo\shapelib\DBFSetWriteEndOfFileChar(input_psDBF input_bWriteFlag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:2464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2464)

Источник: [shapefil.h:578](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFSetWriteEndOfFileChar](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)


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

**Форма вызова [`DBFUpdateHeader`](../geo.lm2#L4481):**

```lm2
geo\shapelib\DBFUpdateHeader(input_hDBF)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-256)

Источник: [shapefil.h:570](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFUpdateHeader](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)


<a id="method-capi_5972e37d939055b3"></a>
## `DBFWriteAttributeDirectly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `hEntity` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `pValue` | `const_void_ptr` | Заранее форматированные байты поля для прямого копирования в запись фиксированного размера. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteAttributeDirectly ( DBFHandle psDBF , int hEntity , int iField , const void * pValue )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFWriteAttributeDirectly`](../geo.lm2#L4935):**

```lm2
geo\shapelib\DBFWriteAttributeDirectly(input_psDBF input_hEntity input_iField input_pValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1516)

Источник: [shapefil.h:556](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteAttributeDirectly](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)


<a id="method-capi_b580c8c6eb4a9194"></a>
## `DBFWriteDateAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `dateFieldValue` | `@const_SHPDate` | Компоненты даты для кодирования в выбранное поле DBF. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFWriteDateAttribute`](../geo.lm2#L4997):**

```lm2
geo\shapelib\DBFWriteDateAttribute(input_hDBF input_iShape input_iField input_dateFieldValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1653)

Источник: [shapefil.h:553](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553) · [dbfadd.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L62)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteDateAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFWriteDoubleAttribute`](../geo.lm2#L4951):**

```lm2
geo\shapelib\DBFWriteDoubleAttribute(input_hDBF input_iShape input_iField input_dFieldValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1586)

Источник: [shapefil.h:542](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542) · [dbfadd.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L74)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteDoubleAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542)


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

**Форма вызова [`DBFWriteIntegerAttribute`](../geo.lm2#L4967):**

```lm2
geo\shapelib\DBFWriteIntegerAttribute(input_hDBF input_iShape input_iField input_nFieldValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1599)

Источник: [shapefil.h:540](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteIntegerAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)


<a id="method-capi_a1fb3a21a8baaaf0"></a>
## `DBFWriteLogicalAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `lFieldValue` | `const_char` | Символ логического значения DBF для записи в выбранное поле. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFWriteLogicalAttribute`](../geo.lm2#L4903):**

```lm2
geo\shapelib\DBFWriteLogicalAttribute(input_hDBF input_iShape input_iField input_lFieldValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1639)

Источник: [shapefil.h:550](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550) · [dbfadd.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L69)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteLogicalAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFWriteNULLAttribute`](../geo.lm2#L4874):**

```lm2
geo\shapelib\DBFWriteNULLAttribute(input_hDBF input_iShape input_iField)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1628)

Источник: [shapefil.h:547](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547) · [dbfadd.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L54)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteNULLAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547)


<a id="method-capi_3a6e4069fc0c46fe"></a>
## `DBFWriteStringAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `iShape` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `iField` | `int` | Индекс столбца базы данных, начиная с нуля. † |
| `pszFieldValue` | `const_char_ptr` | Текстовое значение для записи в выбранное поле базы данных. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`DBFWriteStringAttribute`](../geo.lm2#L4919):**

```lm2
geo\shapelib\DBFWriteStringAttribute(input_hDBF input_iShape input_iField input_pszFieldValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1614)

Источник: [shapefil.h:544](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544) · [dbfadd.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L56)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteStringAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544)


<a id="method-capi_5b96a251d6b58187"></a>
## `DBFWriteTuple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psDBF` | `DBFHandle` | Открытая таблица атрибутов DBF. † |
| `hEntity` | `int` | Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля. † |
| `pRawTuple` | `const_void_ptr` | Полные исходные байты записи DBF фиксированного размера для записи. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL DBFWriteTuple ( DBFHandle psDBF , int hEntity , const void * pRawTuple )
```

**Нативный результат:** `int`.

**Форма вызова [`DBFWriteTuple`](../geo.lm2#L4827):**

```lm2
geo\shapelib\DBFWriteTuple(input_psDBF input_hEntity input_pRawTuple)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dbfopen.c:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1677)

Источник: [shapefil.h:559](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteTuple](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)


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

**Форма вызова [`SASetupDefaultHooks`](../geo.lm2#L5313):**

```lm2
geo\shapelib\SASetupDefaultHooks(input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [safileio.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=ru#line-91)

Источник: [shapefil.h:154](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SASetupDefaultHooks](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)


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

**Форма вызова [`SASetupUtf8Hooks`](../geo.lm2#L5318):**

```lm2
geo\shapelib\SASetupUtf8Hooks(input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [safileio.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=ru#line-172)

Источник: [shapefil.h:156](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SASetupUtf8Hooks](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)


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

**Форма вызова [`SBNCloseDiskTree`](../geo.lm2#L4510):**

```lm2
geo\shapelib\SBNCloseDiskTree(input_hSBN)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sbnsearch.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-498)

Источник: [shapefil.h:405](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNCloseDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)


<a id="method-capi_04ea363aa761df7f"></a>
## `SBNOpenDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszSBNFilename` | `const_char_ptr` | Путь файла пространственного индекса SBN. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `SBNSearchHandle`.

```c
SBNSearchHandle SHPAPI_CALL SBNOpenDiskTree ( const char * pszSBNFilename , const SAHooks * psHooks )
```

**Нативный результат:** `SBNSearchHandle`.

**Форма вызова [`SBNOpenDiskTree`](../geo.lm2#L5248):**

```lm2
geo\shapelib\SBNOpenDiskTree(input_pszSBNFilename input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sbnsearch.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-123)

Источник: [shapefil.h:402](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNOpenDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)


<a id="method-capi_f530265a350a0308"></a>
## `SBNSearchDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSBN` | `const_SBNSearchHandle` | Дескриптор открытого дискового пространственного индекса SBN для поиска возможных фигур. † |
| `padfBoundsMin` | `const_double_ptr` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `const_double_ptr` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `pnShapeCount` | `@int` | Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом. † |

```c
int SHPAPI_CALL1 ( * ) SBNSearchDiskTree ( const SBNSearchHandle hSBN , const double * padfBoundsMin , const double * padfBoundsMax , int * pnShapeCount )
```

**Нативный результат:** `int SHPAPI_CALL1 ( * )`.

**Форма вызова `SBNSearchDiskTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [sbnsearch.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-858)

Источник: [shapefil.h:408](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNSearchDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)


<a id="method-capi_791a9652eb0b7669"></a>
## `SBNSearchDiskTreeInteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSBN` | `const_SBNSearchHandle` | Дескриптор открытого дискового пространственного индекса SBN для поиска возможных фигур. † |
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

Источник: [shapefil.h:413](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNSearchDiskTreeInteger](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)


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

**Форма вызова [`SBNSearchFreeIds`](../geo.lm2#L5355):**

```lm2
geo\shapelib\SBNSearchFreeIds(input_panShapeId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sbnsearch.c:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-1015)

Источник: [shapefil.h:417](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNSearchFreeIds](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)


<a id="method-capi_37a064636768b6f6"></a>
## `SHPCheckBoundsOverlap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_double_ptr` | Вектор минимальных координат одного из двух сравниваемых ограничивающих прямоугольников. † |
| `arg2` | `const_double_ptr` | Вектор максимальных координат одного из двух сравниваемых ограничивающих прямоугольников. † |
| `arg3` | `const_double_ptr` | Вектор минимальных координат одного из двух сравниваемых ограничивающих прямоугольников. † |
| `arg4` | `const_double_ptr` | Вектор максимальных координат одного из двух сравниваемых ограничивающих прямоугольников. † |
| `arg5` | `int` | Число координатных измерений, используемых ограничивающими прямоугольниками. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPCheckBoundsOverlap ( const double * , const double * , const double * , const double * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPCheckBoundsOverlap`](../geo.lm2#L5266):**

```lm2
geo\shapelib\SHPCheckBoundsOverlap(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shptree.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-240)

Источник: [shapefil.h:374](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374) · [shptree.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/shapelib/shptree.c#L240)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCheckBoundsOverlap](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`SHPClose`](../geo.lm2#L4539):**

```lm2
geo\shapelib\SHPClose(input_hSHP)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-896)

Источник: [shapefil.h:316](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316) · [shprewind.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L56)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPClose](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316)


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

**Форма вызова [`SHPCloseDiskTree`](../geo.lm2#L4583):**

```lm2
geo\shapelib\SHPCloseDiskTree(input_hDiskTree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shptree.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-704)

Источник: [shapefil.h:386](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCloseDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)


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

**Форма вызова [`SHPComputeExtents`](../geo.lm2#L5327):**

```lm2
geo\shapelib\SHPComputeExtents(input_psObject)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1203)

Источник: [shapefil.h:304](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPComputeExtents](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)


<a id="method-capi_11a4e0339e3e6710"></a>
## `SHPCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Базовый путь файловой системы к геометрическому набору shapefile. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`SHPCreate`](../geo.lm2#L5211):**

```lm2
geo\shapelib\SHPCreate(input_pszShapeFile input_nShapeType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-992)

Источник: [shapefil.h:292](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292) · [shprewind.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L52)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292)


<a id="method-capi_7eeca180b22e557a"></a>
## `SHPCreateLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `nShapeType` | `int` | Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPCreateLL ( const char * pszShapeFile , int nShapeType , const SAHooks * psHooks )
```

**Нативный результат:** `SHPHandle`.

**Форма вызова [`SHPCreateLL`](../geo.lm2#L5225):**

```lm2
geo\shapelib\SHPCreateLL(input_pszShapeFile input_nShapeType input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1008)

Источник: [shapefil.h:293](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreateLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)


<a id="method-capi_b3659026b8636f48"></a>
## `SHPCreateObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nSHPType` | `int` | Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность. † |
| `nShapeId` | `int` | Идентификатор записи фигуры, сохраняемый в создаваемом геометрическом объекте. † |
| `nParts` | `int` | Число составных частей либо колец геометрии. † |
| `panPartStart` | `const_int_ptr` | Начальный индекс каждой части геометрии в массиве вершин. † |
| `panPartType` | `const_int_ptr` | Код типа каждой части геометрии, в особенности составных поверхностей. † |
| `nVertices` | `int` | Полное число вершин в переданных массивах координат. † |
| `padfX` | `const_double_ptr` | Массив горизонтальных координат X, по одной на вершину. † |
| `padfY` | `const_double_ptr` | Массив вертикальных координат Y, по одной на вершину. † |
| `padfZ` | `const_double_ptr` | Необязательный массив высотных координат Z, по одной на вершину. † |
| `padfM` | `const_double_ptr` | Необязательный массив измеряемых значений для каждой вершины. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Реализация C:** [shpopen.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1238)

Источник: [shapefil.h:306](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306) · [shpadd.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpadd.c#L132)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreateObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306)


<a id="method-capi_0566945f89c56218"></a>
## `SHPCreateSimpleObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nSHPType` | `int` | Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность. † |
| `nVertices` | `int` | Полное число вершин в переданных массивах координат. † |
| `padfX` | `const_double_ptr` | Массив горизонтальных координат X, по одной на вершину. † |
| `padfY` | `const_double_ptr` | Массив вертикальных координат Y, по одной на вершину. † |
| `padfZ` | `const_double_ptr` | Необязательный массив высотных координат Z, по одной на вершину. † |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPCreateSimpleObject ( int nSHPType , int nVertices , const double * padfX , const double * padfY , const double * padfZ )
```

**Нативный результат:** `SHPObject SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPCreateSimpleObject`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shpopen.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1376)

Источник: [shapefil.h:311](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreateSimpleObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)


<a id="method-capi_31ecc794d54302bf"></a>
## `SHPCreateTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `nDimension` | `int` | Число координатных измерений, используемых ограничивающими прямоугольниками. † |
| `nMaxDepth` | `int` | Максимальная глубина разбиения дерева пространственного поиска. † |
| `padfBoundsMin` | `const_double_ptr` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `const_double_ptr` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |

```c
SHPTree SHPAPI_CALL1 ( * ) SHPCreateTree ( SHPHandle hSHP , int nDimension , int nMaxDepth , const double * padfBoundsMin , const double * padfBoundsMax )
```

**Нативный результат:** `SHPTree SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPCreateTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shptree.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-80)

Источник: [shapefil.h:361](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreateTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`SHPDestroyObject`](../geo.lm2#L5332):**

```lm2
geo\shapelib\SHPDestroyObject(input_psObject)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2859)

Источник: [shapefil.h:303](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303) · [shprewind.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L72)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPDestroyObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303)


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

**Форма вызова [`SHPDestroyTree`](../geo.lm2#L5341):**

```lm2
geo\shapelib\SHPDestroyTree(input_hTree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shptree.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-227)

Источник: [shapefil.h:363](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPDestroyTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)


<a id="method-capi_9b7c26a8f172ed1b"></a>
## `SHPGetInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `const_SHPHandle` | Открытый набор геометрических данных Shapefile. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`SHPGetInfo`](../geo.lm2#L5130):**

```lm2
geo\shapelib\SHPGetInfo(input_hSHP input_pnEntities input_pnShapeType input_padfMinBound input_padfMaxBound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-963)

Источник: [shapefil.h:295](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295) · [shprewind.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L47)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPGetInfo](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295)


<a id="method-capi_b18d30bf83dba872"></a>
## `SHPOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `pszAccess` | `const_char_ptr` | Режим файлового доступа для чтения либо изменения набора данных. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpen ( const char * pszShapeFile , const char * pszAccess )
```

будет NULL, так как нет необходимости держать файл SHX открытым.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`SHPOpen`](../geo.lm2#L4723):**

```lm2
geo\shapelib\SHPOpen(input_pszShapeFile input_pszAccess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-225)

Источник: [shapefil.h:272](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L272) · [shapefil.h:273](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273) · [shprewind.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L35)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPOpen](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273)


<a id="method-capi_8a06921562df298b"></a>
## `SHPOpenDiskTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszQIXFilename` | `const_char_ptr` | Путь файла пространственного индекса QIX. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `SHPTreeDiskHandle`.

```c
SHPTreeDiskHandle SHPAPI_CALL SHPOpenDiskTree ( const char * pszQIXFilename , const SAHooks * psHooks )
```

**Нативный результат:** `SHPTreeDiskHandle`.

**Форма вызова [`SHPOpenDiskTree`](../geo.lm2#L5237):**

```lm2
geo\shapelib\SHPOpenDiskTree(input_pszQIXFilename input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shptree.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-674)

Источник: [shapefil.h:383](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPOpenDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)


<a id="method-capi_8937de5c81c6209b"></a>
## `SHPOpenLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `pszAccess` | `const_char_ptr` | Режим файлового доступа для чтения либо изменения набора данных. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpenLL ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Нативный результат:** `SHPHandle`.

**Форма вызова [`SHPOpenLL`](../geo.lm2#L5170):**

```lm2
geo\shapelib\SHPOpenLL(input_pszShapeFile input_pszAccess input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-259)

Источник: [shapefil.h:275](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPOpenLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)


<a id="method-capi_8c58646909f7a763"></a>
## `SHPOpenLLEx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `pszAccess` | `const_char_ptr` | Режим файлового доступа для чтения либо изменения набора данных. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |
| `bRestoreSHX` | `int` | Ненулевое значение разрешает восстановление отсутствующего либо повреждённого индекса SHX по геометрическим записям. † |

**Тип результата LMX:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpenLLEx ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks , int bRestoreSHX )
```

**Нативный результат:** `SHPHandle`.

**Форма вызова [`SHPOpenLLEx`](../geo.lm2#L5199):**

```lm2
geo\shapelib\SHPOpenLLEx(input_pszShapeFile input_pszAccess input_psHooks input_bRestoreSHX)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-630)

Источник: [shapefil.h:278](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPOpenLLEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Реализация C:** [shpopen.c:2828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2828)

Источник: [shapefil.h:320](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320) · [shpdump.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L134)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPPartTypeName](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320)


<a id="method-capi_2fe98898c5771bee"></a>
## `SHPReadObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `const_SHPHandle` | Открытый набор геометрических данных Shapefile. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Реализация C:** [shpopen.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1963)

Источник: [shapefil.h:299](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299) · [shprewind.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L68)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPReadObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299)


<a id="method-capi_55725f896c611139"></a>
## `SHPRestoreSHX`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Базовый путь файловой системы к геометрическому набору shapefile. † |
| `pszAccess` | `const_char_ptr` | Режим файлового доступа для чтения либо изменения набора данных. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPRestoreSHX ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPRestoreSHX`](../geo.lm2#L5183):**

```lm2
geo\shapelib\SHPRestoreSHX(input_pszShapeFile input_pszAccess input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-653)

Источник: [shapefil.h:282](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPRestoreSHX](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)


<a id="method-capi_25914c3275f012fe"></a>
## `SHPRewindObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `const_SHPHandle` | Открытый набор геометрических данных Shapefile. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`SHPRewindObject`](../geo.lm2#L5113):**

```lm2
geo\shapelib\SHPRewindObject(input_hSHP input_psObject)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:2999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2999)

Источник: [shapefil.h:314](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314) · [shprewind.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L69)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPRewindObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314)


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

Источник: [shapefil.h:378](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPSearchDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)


<a id="method-capi_1e152f7c09b5ebbe"></a>
## `SHPSearchDiskTreeEx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hDiskTree` | `const_SHPTreeDiskHandle` | Дескриптор открытого дискового пространственного индекса QIX. † |
| `padfBoundsMin` | `@double` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `@double` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `pnShapeCount` | `@int` | Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом. † |

```c
int SHPAPI_CALL1 ( * ) SHPSearchDiskTreeEx ( const SHPTreeDiskHandle hDiskTree , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )
```

**Нативный результат:** `int SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPSearchDiskTreeEx`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shptree.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-911)

Источник: [shapefil.h:389](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPSearchDiskTreeEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)


<a id="method-capi_a0282fee59cb9890"></a>
## `SHPSetFastModeReadObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `bFastMode` | `int` | Ненулевое значение включает повторное использование внутреннего геометрического объекта при чтении. † |

```c
void SHPAPI_CALL SHPSetFastModeReadObject ( SHPHandle hSHP , int bFastMode )
```

type. Запрещено освобождать под рукой любой из member-pointer structure SHPObject.

**Нативный результат:** `void`.

**Форма вызова [`SHPSetFastModeReadObject`](../geo.lm2#L5009):**

```lm2
geo\shapelib\SHPSetFastModeReadObject(input_hSHP input_bFastMode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-942)

Источник: [shpopen.c:941](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shpopen.c#L941) · [shapefil.h:289](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L289) · [shapefil.h:290](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L290)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPSetFastModeReadObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L290)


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

**Форма вызова [`SHPTreeAddShapeId`](../geo.lm2#L5304):**

```lm2
geo\shapelib\SHPTreeAddShapeId(input_hTree input_psObject)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shptree.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-488)

Источник: [shapefil.h:367](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPTreeAddShapeId](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)


<a id="method-capi_d3c56df7173035f8"></a>
## `SHPTreeFindLikelyShapes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `@const_SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |
| `padfBoundsMin` | `@double` | Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `padfBoundsMax` | `@double` | Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение. † |
| `arg4` | `@int` | Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом. † |

```c
int SHPAPI_CALL1 ( * ) SHPTreeFindLikelyShapes ( const SHPTree * hTree , double * padfBoundsMin , double * padfBoundsMax , int * )
```

**Нативный результат:** `int SHPAPI_CALL1 ( * )`.

**Форма вызова `SHPTreeFindLikelyShapes`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

**Реализация C:** [shptree.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-570)

Источник: [shapefil.h:372](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372) · [shptree.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/shapelib/shptree.c#L570)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPTreeFindLikelyShapes](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372)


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

**Форма вызова [`SHPTreeTrimExtraNodes`](../geo.lm2#L5346):**

```lm2
geo\shapelib\SHPTreeTrimExtraNodes(input_hTree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shptree.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-659)

Источник: [shapefil.h:369](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPTreeTrimExtraNodes](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Реализация C:** [shpopen.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2773)

Источник: [shapefil.h:319](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319) · [shpdump.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L76)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPTypeName](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319)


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

**Форма вызова [`SHPWriteHeader`](../geo.lm2#L4544):**

```lm2
geo\shapelib\SHPWriteHeader(input_hSHP)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-62)

Источник: [shapefil.h:317](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPWriteHeader](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)


<a id="method-capi_230f57fb958e9660"></a>
## `SHPWriteObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hSHP` | `SHPHandle` | Открытый набор геометрических данных Shapefile. † |
| `iShape` | `int` | Индекс заменяемой геометрической записи либо -1 для добавления новой. † |
| `psObject` | `@const_SHPObject` | Геометрический объект Shapefile с вершинами и границами частей. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Имена и поля или координаты задаются аргументами; тестовые файлы SHP/DBF не включены.

**Форма вызова [`SHPWriteObject`](../geo.lm2#L5023):**

```lm2
geo\shapelib\SHPWriteObject(input_hSHP input_iShape input_psObject)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shpopen.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1390)

Источник: [shapefil.h:300](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300) · [shprewind.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L71)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPWriteObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300)


<a id="method-capi_4f9b22497cf685ed"></a>
## `SHPWriteTree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `@SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |
| `pszFilename` | `const_char_ptr` | Целевой путь сериализованного пространственного дерева. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPWriteTree ( SHPTree * hTree , const char * pszFilename )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPWriteTree`](../geo.lm2#L5278):**

```lm2
geo\shapelib\SHPWriteTree(input_hTree input_pszFilename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shptree.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-1042)

Источник: [shapefil.h:365](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPWriteTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)


<a id="method-capi_82676b43bf6f6f65"></a>
## `SHPWriteTreeLL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hTree` | `@SHPTree` | Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур. † |
| `pszFilename` | `const_char_ptr` | Целевой путь сериализованного пространственного дерева. † |
| `psHooks` | `@const_SAHooks` | Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных. † |

**Тип результата LMX:** `int`.

```c
int SHPAPI_CALL SHPWriteTreeLL ( SHPTree * hTree , const char * pszFilename , const SAHooks * psHooks )
```

**Нативный результат:** `int`.

**Форма вызова [`SHPWriteTreeLL`](../geo.lm2#L5292):**

```lm2
geo\shapelib\SHPWriteTreeLL(input_hTree input_pszFilename input_psHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shptree.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-1055)

Источник: [shapefil.h:393](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPWriteTreeLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)
