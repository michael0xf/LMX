# archives:zstd — справка по методам

Закреплённая версия исходников: `v1.6.0`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `ZSTD_versionNumber`

Проверим, доступна ли версия Zstandard 1.6.0 или новее. Номер складывается из старшей части, умноженной на 10 000, средней, умноженной на 100, и номера исправления.

```lm2
HasZstd16:
    return: int
    run:
        uint: version := archive\zstd\versionNumber()
        return: version >= 10600
```

Версии 1.6.0 соответствует 10600. Числовое сравнение учитывает все три части номера.

[`ZSTD_versionNumber`](#method-capi_4ff949c990ba23b6)

## Практические примеры

- [Прочитать размер данных из кадра Zstandard](#scenario-zstd-frame-size)
- [Использовать один контекст для разных сообщений](#scenario-zstd-reuse-context)

## Примеры вызовов

[`ZDICT_getDictHeaderSize`](#worked-capi_6db03808d7ca41c3) · [`ZSTD_DStreamInSize`](#worked-capi_4d8d9157edf28331) · [`ZSTD_findFrameCompressedSize`](#worked-capi_aa79a7c76921c349) · [`ZSTD_frameHeaderSize`](#worked-capi_d0600b77263e088d)

[`ZSTD_sizeof_CDict`](#worked-capi_8fe3f13389cb8466)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_cef05ddcb09d3baa"></a>
## `ZDICT_addEntropyTablesFromBuffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `@` | Данные словаря кодека Zstandard. † |
| `dictContentSize` | `size_t` | Длина исходного необработанного содержимого словаря в байтах до добавления энтропийных таблиц. † |
| `dictBufferCapacity` | `size_t` | Доступная вместимость буфера `dictBuffer`. † |
| `samplesBuffer` | `const: @` | Объединённые обучающие образцы для построения содержимого словаря или энтропийных таблиц. † |
| `samplesSizes` | `const: @size_t` | Массив длин отдельных обучающих образцов в байтах в порядке samplesBuffer. † |
| `nbSamples` | `uint` | Количество образцов для обучения словаря сжатия. † |

```c
ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) ZDICTLIB_STATIC_API size_t ZDICT_addEntropyTablesFromBuffer ( void * dictBuffer , size_t dictContentSize , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

**Нативный результат:** `ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) size_t`.

**Форма вызова `ZDICT_addEntropyTablesFromBuffer`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:53853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53853)

Источник: [zdict.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-474) · [Описание LMX: archives_zstd.lmx:57](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-57)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:474 (zstd: ZDICT_addEntropyTablesFromBuffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-474) · [Описание LMX: archives_zstd.lmx:57](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-57)


<a id="method-capi_b18c051e098d0327"></a>
## `ZDICT_finalizeDictionary`

Учитывая пользовательский контент в качестве основы для словаря и набор образцов, доработайте словарь, добавив заголовки и статистику в соответствии с format словаря zstd.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dstDictBuffer` | `@` | Буфер для готового словаря Zstandard с заголовком и энтропийными таблицами. † |
| `maxDictSize` | `size_t` | Максимальное число байтов словаря, помещающихся в dstDictBuffer. † |
| `dictContent` | `const: @` | Необработанное содержимое словаря для объединения с обученными энтропийными таблицами. † |
| `dictContentSize` | `size_t` | Длина или размер данных, на которые ссылается `dictContent`. † |
| `samplesBuffer` | `const: @` | Объединённые обучающие образцы для построения содержимого словаря или энтропийных таблиц. † |
| `samplesSizes` | `const: @size_t` | Массив длин отдельных обучающих образцов в байтах в порядке samplesBuffer. † |
| `nbSamples` | `uint` | Количество образцов для обучения словаря сжатия. † |
| `parameters` | `ZDICT_params_t` | Настройки завершения словаря: уровень сжатия, уровень сообщений и необязательный идентификатор словаря. † |

**Тип результата LMX:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_finalizeDictionary ( void * dstDictBuffer , size_t maxDictSize , const void * dictContent , size_t dictContentSize , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_params_t parameters )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZDICT_finalizeDictionary`](../archive.lm2#L16014):**

```lm2
archive\zstd\ZDICT_finalizeDictionary(input_dstDictBuffer input_maxDictSize input_dictContent input_dictContentSize input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выборки должны храниться объединенными в плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Выборки используются для построения статистики, поэтому они должны быть репрезентативными для того, что вы будете сжимать с помощью этого словаря.

Уровень сжатия можно установить в `parameters`. Вам следует передать уровень сжатия, который вы планируете использовать в производстве. Статистика для каждого уровня сжатия различается, поэтому настройка словаря для уровня сжатия может существенно помочь.

Вы можете установить явный словарь ID в `parameters` или позволить нам выбрать для вас случайный словарь ID, но мы не можем гарантировать отсутствие коллизий.

dstDictBuffer и dictContent могут перекрываться, и содержимое будет добавлено в конец заголовка. Если заголовок + содержимое не помещается в maxDictSize, начало содержимого обрезается, чтобы освободить место, поскольку предполагается, что наиболее прибыльный контент находится в конце словаря, поскольку на него дешевле всего ссылаться.

`maxDictSize` должно быть >= max(dictContentSize, ZDICT_DICTSIZE_MIN).

</details>

**Реализация C:** [zstd.c:53586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53586)

Источник: [zdict.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-227) · [Адаптер LMX: archive.lm2:15990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15990) · [zdict.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-262) · [Адаптер LMX: archive.lm2:15990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15990)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:262 (zstd: ZDICT_finalizeDictionary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-262) · [Адаптер LMX: archive.lm2:15990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15990)


<a id="method-capi_6db03808d7ca41c3"></a>
## `ZDICT_getDictHeaderSize`

Возвращает размер заголовка словаря; при ошибке возвращает error code ZSTD.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |

**Тип результата LMX:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_getDictHeaderSize ( const void * dictBuffer , size_t dictSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZDICT_getDictHeaderSize`](../archive.lm2#L14483):**

```lm2
archive\zstd\ZDICT_getDictHeaderSize(input_dictBuffer input_dictSize)
```

<a id="worked-capi_6db03808d7ca41c3"></a>
**Пример на LMX · `ZDICT_getDictHeaderSize`**

В словаре Zstandard заголовок предшествует содержимому. Вычислим размер данных после заголовка.

```lm2
size_t: headerBytes := archive\zstd\ZDICT_getDictHeaderSize(dictionary dictionaryBytes)
uint: failed := archive\zstd\ZDICT_isError(headerBytes)
if: failed = 0
    size_t: contentBytes := dictionaryBytes - headerBytes
```

Вычитаем длину заголовка только после проверки. Например, при размере словаря 4096 байт и заголовке в 128 байт останется 3968 байт.

**Реализация C:** [zstd.c:52833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52833)

Источник: [zdict.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-270) · [Адаптер LMX: archive.lm2:14475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14475)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:270 (zstd: ZDICT_getDictHeaderSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-270) · [Адаптер LMX: archive.lm2:14475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14475)


<a id="method-capi_04d3c199196dab74"></a>
## `ZDICT_getDictID`

< извлекает dictID; @return ноль, если ошибка (неправильный словарь)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |

**Тип результата LMX:** `uint`.

```c
ZDICTLIB_API unsigned ZDICT_getDictID ( const void * dictBuffer , size_t dictSize )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`ZDICT_getDictID`](../archive.lm2#L14495):**

```lm2
archive\zstd\ZDICT_getDictID(input_dictBuffer input_dictSize)
```

**Реализация C:** [zstd.c:52826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52826)

Источник: [zdict.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:14487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14487)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:269 (zstd: ZDICT_getDictID)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:14487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14487)


<a id="method-capi_9a6a17c6da99e008"></a>
## `ZDICT_getErrorName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `errorCode` | `size_t` | Результат операции библиотеки, который может кодировать ошибку вместо успешного размера. † |

**Тип результата LMX:** `const: @char`.

```c
ZDICTLIB_API const char * ZDICT_getErrorName ( size_t errorCode )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ZDICT_getErrorName`](../archive.lm2#L16542):**

```lm2
archive\zstd\ZDICT_getErrorName(input_errorCode)
```

**Реализация C:** [zstd.c:52824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52824)

Источник: [zdict.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:16537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16537)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:272 (zstd: ZDICT_getErrorName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:16537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16537)


<a id="method-capi_b3a9cb40516483b6"></a>
## `ZDICT_isError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `errorCode` | `size_t` | Результат операции библиотеки, который может кодировать ошибку вместо успешного размера. † |

**Тип результата LMX:** `uint`.

```c
ZDICTLIB_API unsigned ZDICT_isError ( size_t errorCode )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`ZDICT_isError`](../archive.lm2#L16551):**

```lm2
archive\zstd\ZDICT_isError(input_errorCode)
```

**Реализация C:** [zstd.c:52822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52822)

Источник: [zdict.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-271) · [Адаптер LMX: archive.lm2:16546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16546)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:271 (zstd: ZDICT_isError)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-271) · [Адаптер LMX: archive.lm2:16546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16546)


<a id="method-capi_94bd8f06bee54e81"></a>
## `ZDICT_optimizeTrainFromBuffer_cover`

Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `@` | Данные словаря кодека Zstandard. † |
| `dictBufferCapacity` | `size_t` | Доступная вместимость буфера `dictBuffer`. † |
| `samplesBuffer` | `const: @` | Объединённые обучающие образцы для построения содержимого словаря или энтропийных таблиц. † |
| `samplesSizes` | `const: @size_t` | Массив длин отдельных обучающих образцов в байтах в порядке samplesBuffer. † |
| `nbSamples` | `uint` | Количество образцов для обучения словаря сжатия. † |
| `parameters` | `@ZDICT_cover_params_t` | Параметры поиска обучения на входе; принимает параметры выбранного лучшего словаря. † |

**Тип результата LMX:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t * parameters )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZDICT_optimizeTrainFromBuffer_cover`](../archive.lm2#L15889):**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Все parameter d, k, шаги являются необязательными.
Если d не равно нулю, мы не проверяем несколько значений d, в противном случае мы проверяем d = {6, 8}.
если шаги равны нулю, по умолчанию используется значение по умолчанию.
Если k не равно нулю, мы не проверяем несколько значений k, в противном случае мы проверяем значения шагов в [50, 2000].

</details>

**Реализация C:** [zstd.c:49839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-49839)

Источник: [zdict.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-357) · [Адаптер LMX: archive.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15869) · [zdict.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-374) · [Адаптер LMX: archive.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15869)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:374 (zstd: ZDICT_optimizeTrainFromBuffer_cover)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-374) · [Адаптер LMX: archive.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15869)


<a id="method-capi_a95b7bf003875787"></a>
## `ZDICT_optimizeTrainFromBuffer_fastCover`

Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter (в частности, комбинации k и d) и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`. Все parameter d, k, шаги, f и ускорение являются необязательными.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `@` | Данные словаря кодека Zstandard. † |
| `dictBufferCapacity` | `size_t` | Доступная вместимость буфера `dictBuffer`. † |
| `samplesBuffer` | `const: @` | Объединённые обучающие образцы для построения содержимого словаря или энтропийных таблиц. † |
| `samplesSizes` | `const: @size_t` | Массив длин отдельных обучающих образцов в байтах в порядке samplesBuffer. † |
| `nbSamples` | `uint` | Количество образцов для обучения словаря сжатия. † |
| `parameters` | `@ZDICT_fastCover_params_t` | Параметры поиска обучения на входе; принимает параметры выбранного лучшего словаря. † |

**Тип результата LMX:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t * parameters )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZDICT_optimizeTrainFromBuffer_fastCover`](../archive.lm2#L15915):**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter (в частности, комбинации k и d) и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`. Все parameter d, k, шаги, f и ускорение являются необязательными.

Если d не равно нулю, мы не проверяем несколько значений d, в противном случае мы проверяем d = {6, 8}. если шаги равны нулю, по умолчанию используется значение по умолчанию. Если k не равно нулю, мы не проверяем несколько значений k, в противном случае мы проверяем значения шагов в [50, 2000]. . Если f равно нулю, используется значение по умолчанию 20.

Если ускорение равно нулю, используется значение по умолчанию 1.

</details>

**Реализация C:** [zstd.c:52573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52573)

Источник: [zdict.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-400) · [Адаптер LMX: archive.lm2:15894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15894) · [zdict.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-418) · [Адаптер LMX: archive.lm2:15894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15894)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:418 (zstd: ZDICT_optimizeTrainFromBuffer_fastCover)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-418) · [Адаптер LMX: archive.lm2:15894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15894)


<a id="method-capi_6b3f975322b406cf"></a>
## `ZDICT_trainFromBuffer`

Обучите словарь из array образцов. Перенаправление на однопоточный ZDICT_optimizeTrainFromBuffer_fastCover() с d=8, Steps=4, f=20 и Accel=1. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Полученный словарь будет сохранен в `dictBuffer`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `@` | Данные словаря кодека Zstandard. † |
| `dictBufferCapacity` | `size_t` | Доступная вместимость буфера `dictBuffer`. † |
| `samplesBuffer` | `const: @` | Объединённые обучающие образцы для построения содержимого словаря или энтропийных таблиц. † |
| `samplesSizes` | `const: @size_t` | Массив длин отдельных обучающих образцов в байтах в порядке samplesBuffer. † |
| `nbSamples` | `uint` | Количество образцов для обучения словаря сжатия. † |

**Тип результата LMX:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_trainFromBuffer ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZDICT_trainFromBuffer`](../archive.lm2#L15788):**

```lm2
archive\zstd\ZDICT_trainFromBuffer(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples)
```

**Реализация C:** [zstd.c:53835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53835)

Источник: [zdict.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-190) · [Адаптер LMX: archive.lm2:15770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15770) · [zdict.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-210) · [Адаптер LMX: archive.lm2:15770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15770)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:210 (zstd: ZDICT_trainFromBuffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-210) · [Адаптер LMX: archive.lm2:15770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15770)


<a id="method-capi_ea0c70926df0a9f3"></a>
## `ZDICT_trainFromBuffer_cover`

Обучите словарь из array выборок с помощью алгоритма COVER. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Полученный словарь будет сохранен в `dictBuffer`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `@` | Данные словаря кодека Zstandard. † |
| `dictBufferCapacity` | `size_t` | Доступная вместимость буфера `dictBuffer`. † |
| `samplesBuffer` | `const: @` | Объединённые обучающие образцы для построения содержимого словаря или энтропийных таблиц. † |
| `samplesSizes` | `const: @size_t` | Массив длин отдельных обучающих образцов в байтах в порядке samplesBuffer. † |
| `nbSamples` | `uint` | Количество образцов для обучения словаря сжатия. † |
| `parameters` | `ZDICT_cover_params_t` | Настройки выбранного алгоритма обучения словаря, включая поиск/сегментацию и параметры завершения словаря. † |

**Тип результата LMX:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t parameters )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZDICT_trainFromBuffer_cover`](../archive.lm2#L15813):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

**Реализация C:** [zstd.c:49452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-49452)

Источник: [zdict.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-338) · [Адаптер LMX: archive.lm2:15793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15793) · [zdict.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:15793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15793)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:352 (zstd: ZDICT_trainFromBuffer_cover)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:15793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15793)


<a id="method-capi_adcd988bc86cb263"></a>
## `ZDICT_trainFromBuffer_fastCover`

Обучите словарь из array выборок, используя модифицированную версию алгоритма COVER. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. d и k обязательны. Все остальные parameter являются необязательными, если они не указаны, будут использоваться значения по умолчанию. Результирующий словарь будет сохранен в `dictBuffer`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `@` | Данные словаря кодека Zstandard. † |
| `dictBufferCapacity` | `size_t` | Доступная вместимость буфера `dictBuffer`. † |
| `samplesBuffer` | `const: @` | Объединённые обучающие образцы для построения содержимого словаря или энтропийных таблиц. † |
| `samplesSizes` | `const: @size_t` | Массив длин отдельных обучающих образцов в байтах в порядке samplesBuffer. † |
| `nbSamples` | `uint` | Количество образцов для обучения словаря сжатия. † |
| `parameters` | `ZDICT_fastCover_params_t` | Настройки выбранного алгоритма обучения словаря, включая поиск/сегментацию и параметры завершения словаря. † |

**Тип результата LMX:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t parameters )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZDICT_trainFromBuffer_fastCover`](../archive.lm2#L15838):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

**Реализация C:** [zstd.c:52505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52505)

Источник: [zdict.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:15818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15818) · [zdict.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-395) · [Адаптер LMX: archive.lm2:15818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15818)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:395 (zstd: ZDICT_trainFromBuffer_fastCover)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-395) · [Адаптер LMX: archive.lm2:15818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15818)


<a id="method-capi_6252951d0241d27c"></a>
## `ZDICT_trainFromBuffer_legacy`

Обучите словарь из array образцов. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Результирующий словарь будет сохранен в `dictBuffer`. `parameters`  (это необязательно), и ему могут быть присвоены значения, установленные в 0, что означает "default".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `@` | Данные словаря кодека Zstandard. † |
| `dictBufferCapacity` | `size_t` | Доступная вместимость буфера `dictBuffer`. † |
| `samplesBuffer` | `const: @` | Объединённые обучающие образцы для построения содержимого словаря или энтропийных таблиц. † |
| `samplesSizes` | `const: @size_t` | Массив длин отдельных обучающих образцов в байтах в порядке samplesBuffer. † |
| `nbSamples` | `uint` | Количество образцов для обучения словаря сжатия. † |
| `parameters` | `ZDICT_legacy_params_t` | Настройки выбранного алгоритма обучения словаря, включая поиск/сегментацию и параметры завершения словаря. † |

**Тип результата LMX:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_legacy ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_legacy_params_t parameters )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZDICT_trainFromBuffer_legacy`](../archive.lm2#L15864):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_legacy(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

**Реализация C:** [zstd.c:53812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53812)

Источник: [zdict.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-428) · [Адаптер LMX: archive.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15843) · [zdict.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15843)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:443 (zstd: ZDICT_trainFromBuffer_legacy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15843)


<a id="method-capi_ded0f917ca2b318a"></a>
## `ZSTD_CCtxParams_getParameter`

Аналогично ZSTD_CCtx_getParameter. Получите запрошенное значение одного parameter сжатия, выбранного перечислением ZSTD_cParameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `const: @ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |
| `param` | `ZSTD_cParameter` | Значение ZSTD_cParameter, выбирающее параметр сжатия для изменения, чтения или проверки границ. † |
| `value` | `@int` | Принимает текущее значение настройки, выбранной param. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_getParameter ( const ZSTD_CCtx_params * params , ZSTD_cParameter param , int * value )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_CCtxParams_getParameter`](../archive.lm2#L16112):**

```lm2
archive\zstd\CCtxParams_getParameter(input_params input_param input_value)
```

**Реализация C:** [zstd.c:24611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24611)

Источник: [zstd.h:2484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2484) · [Адаптер LMX: archive.lm2:16100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16100) · [zstd.h:2489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2489) · [Адаптер LMX: archive.lm2:16100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16100)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2489 (zstd: ZSTD_CCtxParams_getParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2489) · [Адаптер LMX: archive.lm2:16100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16100)


<a id="method-capi_801eefdd93e7c15b"></a>
## `ZSTD_CCtxParams_init`

Инициализирует parameter сжатия cctxParams в соответствии с уровнем сжатия. Все остальные parameter сбрасываются до значений по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctxParams` | `@ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init ( ZSTD_CCtx_params * cctxParams , int compressionLevel )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_CCtxParams_init`](../archive.lm2#L14973):**

```lm2
archive\zstd\CCtxParams_init(input_cctxParams input_compressionLevel)
```

**Реализация C:** [zstd.c:23941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23941)

Источник: [zstd.h:2462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2462) · [Адаптер LMX: archive.lm2:14964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14964) · [zstd.h:2466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2466) · [Адаптер LMX: archive.lm2:14964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14964)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2466 (zstd: ZSTD_CCtxParams_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2466) · [Адаптер LMX: archive.lm2:14964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14964)


<a id="method-capi_69505a85fb6391d9"></a>
## `ZSTD_CCtxParams_init_advanced`

Инициализируйте существующий object parameter сжатия, используя значение ZSTD_parameters. parameter сжатия и parameter frame берутся из params; все остальные настройки возвращаются к значениям по умолчанию. Примените object parameter к context сжатия с помощью ZSTD_CCtx_setParametersUsingCCtxParams, прежде чем использовать этот context для сжатия.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctxParams` | `@ZSTD_CCtx_params` | Существующий object parameter, например возвращаемый ZSTD_createCCtxParams. Этот вызов обновляет его; выпустите его с помощью ZSTD_freeCCtxParams, когда он больше не нужен. |
| `params` | `ZSTD_parameters` | Значение ZSTD_parameters, содержащее выбранные настройки сжатия и frame, передаваемое по значению. ZSTD_getParams может выдавать начальное значение. |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init_advanced ( ZSTD_CCtx_params * cctxParams , ZSTD_parameters params )
```

**Результат:** Ноль успеха. error code size_t возвращается для object нулевого parameter или недопустимых parameter сжатия; используйте ZSTD_isError для его классификации.

**Пример LMX:**

```lm2
Example:
    return: int
    run:
        @archive\zstd\ZSTD_CCtx_params: options c.ZSTD_createCCtxParams()
        if: options = 0
            return: 0
        archive\zstd\ZSTD_parameters: parameters c.ZSTD_getParams(3 0U 0U)
        size_t: status archive\zstd\CCtxParams_init_advanced(options parameters)
        c.ZSTD_freeCCtxParams(options)
        return: c.ZSTD_isError(status) = 0
```

Подключите расширенный интерфейс Zstandard. Метод создаёт набор параметров, проверяет код состояния и освобождает набор. Сами данные при этом не сжимаются.

**Форма вызова [`ZSTD_CCtxParams_init_advanced`](../archive.lm2#L14959):**

```lm2
archive\zstd\CCtxParams_init_advanced(input_cctxParams input_params)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это объявление принадлежит расширенному API, выбранному ZSTD_STATIC_LINKING_ONLY в сохраненном заголовке. Собственный профиль включения/сборки должен выбрать это объявление.

</details>

**Реализация C:** [zstd.c:23978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23978)

Источник: [zstd.c:23978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23978) · [zstd.h:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2468) · [Адаптер LMX: archive.lm2:14945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14945) · [zstd.h:2438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2438) · [Адаптер LMX: archive.lm2:14945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14945) · [zstd.h:2472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2472) · [Адаптер LMX: archive.lm2:14945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14945)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2472 (zstd: ZSTD_CCtxParams_init_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2472) · [Адаптер LMX: archive.lm2:14945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14945)


<a id="method-capi_ec358fa1f7ee7801"></a>
## `ZSTD_CCtxParams_registerSequenceProducer`

То же, что ZSTD_registerSequenceProducer(), но работает с ZSTD_CCtx_params. Это используется для точной оценки размера с помощью ZSTD_estimateCCtxSize_usingCCtxParams(), что необходимо при создании ZSTD_CCtx с помощью ZSTD_initStaticCCtx().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |
| `sequenceProducerState` | `@` | Состояние приложения для внешнего обработчика создания последовательностей. † |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | Внешний обработчик поиска совпадений, предоставляющий длины литералов, длины совпадений и смещения для сжатия. † |

```c
ZSTDLIB_STATIC_API void ZSTD_CCtxParams_registerSequenceProducer ( ZSTD_CCtx_params * params , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

**Нативный результат:** `void`.

**Форма вызова [`ZSTD_CCtxParams_registerSequenceProducer`](../archive.lm2#L14990):**

```lm2
archive\zstd\CCtxParams_registerSequenceProducer(input_params input_sequenceProducerState input_sequenceProducer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если вы используете внешний производитель последовательности API в сценарии, где требуется ZSTD_initStaticCCtx(), то эта function для вас. В противном случае, вам, вероятно, это не нужно.

См. тесты/zstreamtest.c для примера использования.

</details>

**Реализация C:** [zstd.c:32088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32088)

Источник: [zstd.h:3038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3038) · [Адаптер LMX: archive.lm2:14978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14978) · [zstd.h:3048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3048) · [Адаптер LMX: archive.lm2:14978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14978)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3048 (zstd: ZSTD_CCtxParams_registerSequenceProducer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3048) · [Адаптер LMX: archive.lm2:14978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14978)


<a id="method-capi_f8f424ebeb24753e"></a>
## `ZSTD_CCtxParams_reset`

Сбросьте параметры к значениям по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_reset ( ZSTD_CCtx_params * params )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_CCtxParams_reset`](../archive.lm2#L16318):**

```lm2
archive\zstd\CCtxParams_reset(input_params)
```

**Реализация C:** [zstd.c:23936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23936)

Источник: [zstd.h:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2457) · [Адаптер LMX: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16312) · [zstd.h:2460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2460) · [Адаптер LMX: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16312)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2460 (zstd: ZSTD_CCtxParams_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2460) · [Адаптер LMX: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16312)


<a id="method-capi_2970801b0014132e"></a>
## `ZSTD_CCtxParams_setParameter`

Требуется версия 1.4.0+ Аналогично ZSTD_CCtx_setParameter. Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. parameter должны быть применены к ZSTD_CCtx с помощью ZSTD_CCtx_setParametersUsingCCtxParams().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |
| `param` | `ZSTD_cParameter` | Значение ZSTD_cParameter, выбирающее параметр сжатия для изменения, чтения или проверки границ. † |
| `value` | `int` | Новое значение настройки, выбранной param. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_setParameter ( ZSTD_CCtx_params * params , ZSTD_cParameter param , int value )
```

**Результат:** : код, обозначающий успех или неудачу (который можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_CCtxParams_setParameter`](../archive.lm2#L14940):**

```lm2
archive\zstd\CCtxParams_setParameter(input_params input_param input_value)
```

**Реализация C:** [zstd.c:24353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24353)

Источник: [zstd.h:2474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2474) · [Адаптер LMX: archive.lm2:14928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14928) · [zstd.h:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2482) · [Адаптер LMX: archive.lm2:14928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14928)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2482 (zstd: ZSTD_CCtxParams_setParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2482) · [Адаптер LMX: archive.lm2:14928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14928)


<a id="method-capi_a84059c77d420e5f"></a>
## `ZSTD_CCtx_getParameter`

Получите запрошенное значение parameter сжатия, выбранное перечислением ZSTD_cParameter, и сохраните его в значении int*.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `param` | `ZSTD_cParameter` | Значение ZSTD_cParameter, выбирающее параметр сжатия для изменения, чтения или проверки границ. † |
| `value` | `@int` | Принимает текущее значение настройки, выбранной param. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_getParameter ( const ZSTD_CCtx * cctx , ZSTD_cParameter param , int * value )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_CCtx_getParameter`](../archive.lm2#L16095):**

```lm2
archive\zstd\CCtx_getParameter(input_cctx input_param input_value)
```

**Реализация C:** [zstd.c:24606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24606)

Источник: [zstd.h:2429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2429) · [Адаптер LMX: archive.lm2:16084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16084) · [zstd.h:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2434) · [Адаптер LMX: archive.lm2:16084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16084)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2434 (zstd: ZSTD_CCtx_getParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2434) · [Адаптер LMX: archive.lm2:16084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16084)


<a id="method-capi_3f17413822328e60"></a>
## `ZSTD_CCtx_loadDictionary`

Требуется v1.4.0+ Создайте внутренний CDict из buffer `dict`. Для декомпрессии придется использовать тот же словарь.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Особенность: загрузка словаря размера NULL (или 0) делает недействительным предыдущий словарь, что означает "return to no-dictionary mode". Примечание 1: словарь закреплен, он будет использоваться для всех будущих сжатых frame до тех пор, пока parameter не будут сброшены, не будет загружен новый словарь или словарь не станет явно недействительным при загрузке словаря NULL.

Примечание 2: Загрузка словаря включает в себя создание таблиц. Это также операция, потребляющая CPU, с существенным влиянием на задержку. Таблицы зависят от parameter сжатия, и по этой причине parameter сжатия больше нельзя изменить после загрузки словаря.

Примечание. Содержимое 3 :`dict`  будет скопировано внутрь. Вместо этого используйте экспериментальный ZSTD_CCtx_loadDictionary_byReference() для ссылки на контент.

В таком случае buffer словаря должен пережить своих пользователей. Примечание 4: используйте ZSTD_CCtx_loadDictionary_advanced(), чтобы точно выбрать, как следует интерпретировать содержимое словаря. Примечание 5: Этот method не использует LDM (режим междугородной связи).

Если вы хотите использовать LDM для большого содержимого словаря, предпочитайте использовать ZSTD_CCtx_refPrefix(), описанный ниже.

**Форма вызова [`ZSTD_CCtx_loadDictionary`](../archive.lm2#L14848):**

```lm2
archive\zstd\CCtx_loadDictionary(input_cctx input_dict input_dictSize)
```

**Реализация C:** [zstd.c:24911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24911)

Источник: [zstd.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1131) · [Адаптер LMX: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14827) · [zstd.h:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1153) · [Адаптер LMX: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14827)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1153 (zstd: ZSTD_CCtx_loadDictionary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1153) · [Адаптер LMX: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14827)


<a id="method-capi_607374ecf6587de3"></a>
## `ZSTD_CCtx_loadDictionary_advanced`

Требуется v1.6.0+ То же, что и ZSTD_CCtx_loadDictionary(), но дает более точный контроль над тем, как загружать словарь (путем копирования? по ссылке?) и как его интерпретировать (автоматически? принудительный необработанный режим? только полный режим?)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_CCtx_loadDictionary_advanced`](../archive.lm2#L14923):**

```lm2
archive\zstd\CCtx_loadDictionary_advanced(input_cctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

**Реализация C:** [zstd.c:24873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24873)

Источник: [zstd.h:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1166) · [Адаптер LMX: archive.lm2:14906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14906) · [zstd.h:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1170) · [Адаптер LMX: archive.lm2:14906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14906)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1170 (zstd: ZSTD_CCtx_loadDictionary_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1170) · [Адаптер LMX: archive.lm2:14906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14906)


<a id="method-capi_a586a20ce5d40c8b"></a>
## `ZSTD_CCtx_loadDictionary_byReference`

То же, что ZSTD_CCtx_loadDictionary(), но используется ссылка на содержимое словаря, а не копирование в CCtx. Это экономит немного memory, но также требует, чтобы `dict` переживал свое использование в `cctx`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_loadDictionary_byReference ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_CCtx_loadDictionary_byReference`](../archive.lm2#L14857):**

```lm2
archive\zstd\CCtx_loadDictionary_byReference(input_cctx input_dict input_dictSize)
```

**Реализация C:** [zstd.c:24904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24904)

Источник: [zstd.h:2086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2086) · [Адаптер LMX: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14827) · [zstd.h:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2089) · [Адаптер LMX: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14827)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2089 (zstd: ZSTD_CCtx_loadDictionary_byReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2089) · [Адаптер LMX: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14827)


<a id="method-capi_62bb525677bb6a1d"></a>
## `ZSTD_CCtx_refCDict`

Требуется v1.4.0+ Ссылка на подготовленный словарь, который будет использоваться для всех будущих сжатых frame. Обратите внимание, что parameter сжатия применяются внутри CDict и заменяют собой любые parameter сжатия, ранее установленные в CCtx. Игнорируемые parameter помечены как "superseded-by-cdict" в документации по перечислению ZSTD_cParameter. Игнорированные parameter будут использоваться снова, если CCtx будет возвращен в режим без словаря. Словарь останется действительным для будущих сжатых frame с использованием того же CCtx.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_refCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Специальное предложение: ссылка на NULL CDict означает "return to no-dictionary mode".
Примечание 1: В настоящее время можно управлять только одним словарем.
Ссылка на новый словарь эффективно "discards" на любой предыдущий.
Примечание 2: CDict просто упоминается, срок его службы должен пережить его использование в CCtx.

**Форма вызова [`ZSTD_CCtx_refCDict`](../archive.lm2#L15253):**

```lm2
archive\zstd\CCtx_refCDict(input_cctx input_cdict)
```

**Реализация C:** [zstd.c:24918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24918)

Источник: [zstd.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1172) · [Адаптер LMX: archive.lm2:15238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15238) · [zstd.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1184) · [Адаптер LMX: archive.lm2:15238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15238)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1184 (zstd: ZSTD_CCtx_refCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1184) · [Адаптер LMX: archive.lm2:15238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15238)


<a id="method-capi_f2b4d49ad6f0de55"></a>
## `ZSTD_CCtx_refPrefix`

Требуется v1.4.0+ Ссылка на префикс (словарь одноразового использования) для следующего сжатого frame. Префикс используется **только один раз**. Таблицы удаляются в конце frame (ZSTD_e_end). Для правильной регенерации данных для декомпрессии потребуется тот же префикс. Сжатие с префиксом по результату аналогично выполнению сравнения и его сжатию, но выполняется намного быстрее, особенно во время распаковки (скорость сжатия настраивается в зависимости от уровня сжатия). Этот method совместим с LDM (режим междугородной связи).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `prefix` | `const: @` | Предыдущие несжатые байты, используемые как префиксный словарь следующего кадра. † |
| `prefixSize` | `size_t` | Длина или размер данных, на которые ссылается `prefix`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_refPrefix ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Особенность: добавление любого префикса (включая NULL) делает недействительным любой предыдущий префикс или словарь. Примечание. 1: ссылка на buffer префикса.

Он **должен** пережить сжатие. Его содержимое должно оставаться неизменным во время сжатия. Примечание 2: Если намерение состоит в том, чтобы сравнить какой-то большой блок данных src с некоторой предыдущей версией самого себя, убедитесь, что размер окна достаточно велик, чтобы вместить весь источник.

См. ZSTD_c_windowLog. Примечание 3: обращение к префиксу предполагает создание таблиц, которые зависят от parameter сжатия.

Это операция, потребляющая CPU, с существенным влиянием на задержку. Если необходимо использовать один и тот же префикс несколько раз, рассмотрите вместо него loadDictionary. Примечание 4: по умолчанию префикс интерпретируется как необработанное содержимое (ZSTD_dct_rawContent).

Используйте экспериментальную функцию ZSTD_CCtx_refPrefix_advanced(), чтобы изменить интерпретацию словаря.

**Форма вызова [`ZSTD_CCtx_refPrefix`](../archive.lm2#L14882):**

```lm2
archive\zstd\CCtx_refPrefix(input_cctx input_prefix input_prefixSize)
```

**Реализация C:** [zstd.c:24945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24945)

Источник: [zstd.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1186) · [Адаптер LMX: archive.lm2:14861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14861) · [zstd.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1205) · [Адаптер LMX: archive.lm2:14861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14861)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1205 (zstd: ZSTD_CCtx_refPrefix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1205) · [Адаптер LMX: archive.lm2:14861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14861)


<a id="method-capi_db33a091ad0af70f"></a>
## `ZSTD_CCtx_refPrefix_advanced`

То же, что ZSTD_CCtx_refPrefix(), но дает более точный контроль над тем, как интерпретировать содержимое префикса (автоматически? принудительный необработанный режим (по умолчанию)? только полный режим?)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `prefix` | `const: @` | Предыдущие несжатые байты, используемые как префиксный словарь следующего кадра. † |
| `prefixSize` | `size_t` | Длина или размер данных, на которые ссылается `prefix`. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refPrefix_advanced ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_CCtx_refPrefix_advanced`](../archive.lm2#L14901):**

```lm2
archive\zstd\CCtx_refPrefix_advanced(input_cctx input_prefix input_prefixSize input_dictContentType)
```

**Реализация C:** [zstd.c:24950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24950)

Источник: [zstd.h:2091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2091) · [Адаптер LMX: archive.lm2:14887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14887) · [zstd.h:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2094) · [Адаптер LMX: archive.lm2:14887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14887)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2094 (zstd: ZSTD_CCtx_refPrefix_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2094) · [Адаптер LMX: archive.lm2:14887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14887)


<a id="method-capi_7e3f469b101f525b"></a>
## `ZSTD_CCtx_refThreadPool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `pool` | `@ZSTD_threadPool` | Пул рабочих потоков, совместно используемый контекстами сжатия. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refThreadPool ( ZSTD_CCtx * cctx , ZSTD_threadPool * pool )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_CCtx_refThreadPool`](../archive.lm2#L15022):**

```lm2
archive\zstd\CCtx_refThreadPool(input_cctx input_pool)
```

**Реализация C:** [zstd.c:24928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24928)

Источник: [zstd.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1985) · [Адаптер LMX: archive.lm2:15015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15015)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1985 (zstd: ZSTD_CCtx_refThreadPool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1985) · [Адаптер LMX: archive.lm2:15015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15015)


<a id="method-capi_d7bc88eb5f8d7f87"></a>
## `ZSTD_CCtx_reset`

Существуют 2 различные вещи, которые можно сбросить независимо или совместно: - Сеанс: прекратит сжатие текущего frame и подготовит CCtx к запуску нового. Полезно после ошибки или для прерывания текущего сжатия. Любые внутренние данные, которые еще не очищены, удаляются.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `reset` | `ZSTD_ResetDirective` | Выбирает сброс сеанса, настроек либо обоих состояний. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_reset ( ZSTD_CCtx * cctx , ZSTD_ResetDirective reset )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_CCtx_reset`](../archive.lm2#L14759):**

```lm2
archive\zstd\CCtx_reset(input_cctx input_reset)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Существуют 2 различные вещи, которые можно сбросить независимо или совместно: - Сеанс: прекратит сжатие текущего frame и подготовит CCtx к запуску нового. Полезно после ошибки или для прерывания текущего сжатия. Любые внутренние данные, которые еще не очищены, удаляются.

С nbWorkers >= 1, it ожидает завершения уже начатых заданий. parameter сжатия и словарь остаются неизменными. Они будут использоваться для сжатия следующего frame. Сброс сеанса никогда не дает сбоя. - parameter: изменяет все parameter обратно на "default".

При этом также удаляются любые ссылки на любой словарь или внешний производитель последовательностей. parameter можно изменять только между сеансами 2 (т. е. в настоящее время сжатие не происходит), в противном случае сброс не удастся, и function вернет значение ошибки (которое можно проверить с помощью ZSTD_isError()) - Оба: аналогично сбросу сеанса с последующим сбросом parameter.

</details>

**Реализация C:** [zstd.c:24966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24966)

Источник: [zstd.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-620) · [Адаптер LMX: archive.lm2:14748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14748) · [zstd.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-635) · [Адаптер LMX: archive.lm2:14748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14748)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:635 (zstd: ZSTD_CCtx_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-635) · [Адаптер LMX: archive.lm2:14748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14748)


<a id="method-capi_743e7d1d99721176"></a>
## `ZSTD_CCtx_setCParams`

Установите все parameter, представленные в `cparams`, в рабочий `cctx.`. Примечание. При изменении parameter во время сжатия (только режим MT) обратите внимание, что изменения parameter .windowLog будут игнорироваться.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `cparams` | `ZSTD_compressionParameters` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setCParams ( ZSTD_CCtx * cctx , ZSTD_compressionParameters cparams )
```

**Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).
В случае сбоя никакие parameter не обновляются.

**Форма вызова [`ZSTD_CCtx_setCParams`](../archive.lm2#L14793):**

```lm2
archive\zstd\CCtx_setCParams(input_cctx input_cparams)
```

**Реализация C:** [zstd.c:24775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24775)

Источник: [zstd.h:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2040) · [Адаптер LMX: archive.lm2:14782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14782) · [zstd.h:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2047) · [Адаптер LMX: archive.lm2:14782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14782)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2047 (zstd: ZSTD_CCtx_setCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2047) · [Адаптер LMX: archive.lm2:14782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14782)


<a id="method-capi_8e4e9c64711e31fd"></a>
## `ZSTD_CCtx_setFParams`

Установите все parameter, предусмотренные в `fparams`, в рабочий `cctx.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `fparams` | `ZSTD_frameParameters` | Настройки заголовка кадра: наличие размера данных, контрольной суммы и идентификатора словаря. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setFParams ( ZSTD_CCtx * cctx , ZSTD_frameParameters fparams )
```

**Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_CCtx_setFParams`](../archive.lm2#L14808):**

```lm2
archive\zstd\CCtx_setFParams(input_cctx input_fparams)
```

**Реализация C:** [zstd.c:24791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24791)

Источник: [zstd.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2049) · [Адаптер LMX: archive.lm2:14798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14798) · [zstd.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2053) · [Адаптер LMX: archive.lm2:14798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14798)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2053 (zstd: ZSTD_CCtx_setFParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2053) · [Адаптер LMX: archive.lm2:14798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14798)


<a id="method-capi_93c9693e62b6a194"></a>
## `ZSTD_CCtx_setParameter`

Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_cParam_getBounds().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `param` | `ZSTD_cParameter` | Значение ZSTD_cParameter, выбирающее параметр сжатия для изменения, чтения или проверки границ. † |
| `value` | `int` | Новое значение настройки, выбранной param. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_setParameter ( ZSTD_CCtx * cctx , ZSTD_cParameter param , int value )
```

**Результат:** : error code (который можно проверить с помощью ZSTD_isError()).

**Фрагмент исходного примера:**

```c
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

/* Set any parameters you want.
 * Here we set the compression level, and enable the checksum.
 */
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
if (nbThreads > 1) {
    size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
    if (ZSTD_isError(r)) {
        fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                         "Reverting to single-thread mode. \n");
    }
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_CCtx_setParameter`](../archive.lm2#L14777):**

```lm2
archive\zstd\CCtx_setParameter(input_cctx input_param input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_cParam_getBounds().

Предоставление значения за пределами границы либо зафиксирует его, либо вызовет ошибку (в зависимости от parameter). Установка parameter обычно возможна только во время инициализации frame (перед началом сжатия). Исключение: при использовании многопоточного режима (nbWorkers >= 1),  следующие parameter могут быть обновлены при сжатии _during_ (в пределах того же frame): => compressionLevel, hashLog, chainLog, searchLog, minMatch, targetLength and Strategy. новые parameter будут активны только для следующего задания (после сброса()).

</details>

**Реализация C:** [zstd.c:24291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24291)

Источник: [zstd.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-584) · [Адаптер LMX: archive.lm2:14764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14764) · [zstd.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-595) · [Адаптер LMX: archive.lm2:14764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14764) · [streaming_compression.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=ru#line-43)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:595 (zstd: ZSTD_CCtx_setParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-595) · [Адаптер LMX: archive.lm2:14764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14764)


<a id="method-capi_6d0a56829cd2948f"></a>
## `ZSTD_CCtx_setParametersUsingCCtxParams`

Примените набор ZSTD_CCtx_params к context сжатия. Это можно сделать даже после начала сжатия, если nbWorkers==0, , это не повлияет, пока не будет начато новое сжатие. если nbWorkers>=1, новые parameter будут выбраны при следующем задании, с некоторыми ограничениями (windowLog, pledgedSrcSize, nbWorkers, jobSize,  и overlapLog не обновляются).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `params` | `const: @ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParametersUsingCCtxParams ( ZSTD_CCtx * cctx , const ZSTD_CCtx_params * params )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_CCtx_setParametersUsingCCtxParams`](../archive.lm2#L15233):**

```lm2
archive\zstd\CCtx_setParametersUsingCCtxParams(input_cctx input_params)
```

**Реализация C:** [zstd.c:24761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24761)

Источник: [zstd.h:2491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2491) · [Адаптер LMX: archive.lm2:15223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15223) · [zstd.h:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2498) · [Адаптер LMX: archive.lm2:15223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15223)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2498 (zstd: ZSTD_CCtx_setParametersUsingCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2498) · [Адаптер LMX: archive.lm2:15223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15223)


<a id="method-capi_de4aab0228e56298"></a>
## `ZSTD_CCtx_setParams`

Установите все parameter, предусмотренные в `params`, в рабочий `cctx.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `params` | `ZSTD_parameters` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParams ( ZSTD_CCtx * cctx , ZSTD_parameters params )
```

**Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_CCtx_setParams`](../archive.lm2#L14822):**

```lm2
archive\zstd\CCtx_setParams(input_cctx input_params)
```

**Реализация C:** [zstd.c:24801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24801)

Источник: [zstd.h:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2055) · [Адаптер LMX: archive.lm2:14813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14813) · [zstd.h:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2059) · [Адаптер LMX: archive.lm2:14813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14813)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2059 (zstd: ZSTD_CCtx_setParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2059) · [Адаптер LMX: archive.lm2:14813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14813)


<a id="method-capi_e32c63bc2283ddaf"></a>
## `ZSTD_CCtx_setPledgedSrcSize`

Общий размер входных данных, подлежащих сжатию в один frame. Значение будет записано в заголовке frame, если только использование ZSTD_c_contentSizeFlag явно не запрещено. Это значение также будет контролироваться в конце frame и вызывать ошибку, если оно не будет соблюдено.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `pledgedSrcSize` | `ulonglong` | Обещанная полная длина несжатого входа кадра либо предусмотренное значение неизвестного размера. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_setPledgedSrcSize ( ZSTD_CCtx * cctx , unsigned long long pledgedSrcSize )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Примечание. 1 : pledgedSrcSize==0  на самом деле означает ноль, то есть пустой frame. Чтобы обозначить "unknown content size", передайте константу ZSTD_CONTENTSIZE_UNKNOWN.

ZSTD_CONTENTSIZE_UNKNOWN  — значение по умолчанию для любого нового frame. Примечание. 2 : pledgedSrcSize  действителен только один раз для следующего frame. Он удаляется в конце frame и заменяется на ZSTD_CONTENTSIZE_UNKNOWN.

Примечание 3: всякий раз, когда все входные данные предоставляются и используются в одном раунде, например, с помощью ZSTD_compress2() или немедленного вызова ZSTD_compressStream2(,,,ZSTD_e_end),
, вместо этого это значение автоматически переопределяется srcSize.

**Форма вызова [`ZSTD_CCtx_setPledgedSrcSize`](../archive.lm2#L15275):**

```lm2
archive\zstd\CCtx_setPledgedSrcSize(input_cctx input_pledgedSrcSize)
```

**Реализация C:** [zstd.c:24813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24813)

Источник: [zstd.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-597) · [Адаптер LMX: archive.lm2:15258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15258) · [zstd.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-612) · [Адаптер LMX: archive.lm2:15258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15258)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:612 (zstd: ZSTD_CCtx_setPledgedSrcSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-612) · [Адаптер LMX: archive.lm2:15258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15258)


<a id="method-capi_4ae0e367a636eb2e"></a>
## `ZSTD_CStreamInSize`

Эти размеры buffer являются рекомендуемыми. Они не обязательны: ZSTD_compressStream*() с радостью принимает любой размер buffer как для ввода, так и для вывода. Соблюдение рекомендуемого размера лишь немного упрощает работу ZSTD_compressStream*(), уменьшая объем перетасовки и буферизации memory, что приводит к незначительной экономии производительности.

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CStreamInSize ( void )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
FILE* const fout = fopen_orDie(outName, "wb");
/* Create the input and output buffers.
 * They may be any size, but we recommend using these functions to size them.
 * Performance will only suffer significantly for very tiny buffers.
 */
size_t const buffInSize = ZSTD_CStreamInSize();
void*  const buffIn  = malloc_orDie(buffInSize);
size_t const buffOutSize = ZSTD_CStreamOutSize();
void*  const buffOut = malloc_orDie(buffOutSize);

/* Create the context. */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_CStreamInSize`](../archive.lm2#L16252):**

```lm2
archive\zstd\CStreamInSize()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Однако обратите внимание, что эти рекомендации даны с точки зрения вызывающей программы C.
Если интерфейс потоковой передачи вызывается из какого-либо другого языка, особенно управляемого, такого как Java или Go, через интерфейс сторонней function, такой как jni или cgo, основное правило производительности — свести пересечение такого интерфейса к абсолютному минимуму.
Нередко производительность тратится больше на интерфейс, чем на само сжатие.
В этих случаях предпочтительнее использовать большие buffer, насколько это практически возможно, как для ввода, так и для вывода, чтобы уменьшить количество циклов туда и обратно.

</details>

**Реализация C:** [zstd.c:29544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29544)

Источник: [zstd.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-859) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [zstd.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-872) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [streaming_compression.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=ru#line-31)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:872 (zstd: ZSTD_CStreamInSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-872) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)


<a id="method-capi_1ba8316f8ac7e521"></a>
## `ZSTD_CStreamOutSize`

<рекомендуемый размер output buffer. Гарантия успешной очистки хотя бы одного полного сжатого блока.

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CStreamOutSize ( void )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
 * They may be any size, but we recommend using these functions to size them.
 * Performance will only suffer significantly for very tiny buffers.
 */
size_t const buffInSize = ZSTD_CStreamInSize();
void*  const buffIn  = malloc_orDie(buffInSize);
size_t const buffOutSize = ZSTD_CStreamOutSize();
void*  const buffOut = malloc_orDie(buffOutSize);

/* Create the context. */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

/* Set any parameters you want.
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_CStreamOutSize`](../archive.lm2#L16258):**

```lm2
archive\zstd\CStreamOutSize()
```

**Реализация C:** [zstd.c:29546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29546)

Источник: [zstd.h:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-873) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [streaming_compression.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=ru#line-33)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:873 (zstd: ZSTD_CStreamOutSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-873) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)


<a id="method-capi_61a80d3a9f791f59"></a>
## `ZSTD_DCtx_getParameter`

Получите запрошенное значение parameter декомпрессии, выбранное перечислением ZSTD_dParameter, и сохраните его в значении int*.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `param` | `ZSTD_dParameter` | Значение ZSTD_dParameter, выбирающее параметр распаковки для изменения, чтения или проверки границ. † |
| `value` | `@int` | Принимает текущее значение настройки, выбранной param. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_getParameter ( ZSTD_DCtx * dctx , ZSTD_dParameter param , int * value )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_DCtx_getParameter`](../archive.lm2#L15376):**

```lm2
archive\zstd\DCtx_getParameter(input_dctx input_param input_value)
```

**Реализация C:** [zstd.c:45079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45079)

Источник: [zstd.h:2548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2548) · [Адаптер LMX: archive.lm2:15365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15365) · [zstd.h:2553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2553) · [Адаптер LMX: archive.lm2:15365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15365)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2553 (zstd: ZSTD_DCtx_getParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2553) · [Адаптер LMX: archive.lm2:15365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15365)


<a id="method-capi_cc837f674d445e3a"></a>
## `ZSTD_DCtx_loadDictionary`

Требуется v1.4.0+ Создайте внутренний DDict из buffer dict, который будет использоваться для распаковки всех будущих frame. Словарь остается действительным для всех будущих frame до тех пор, пока он не будет явно недействителен или пока не будет загружен новый словарь.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Особенность: добавление словаря размера NULL (или 0) делает недействительным любой предыдущий словарь, то есть "return to no-dictionary mode". Загрузка любого словаря также удаляет справочную таблицу с несколькими DDict без отключения ZSTD_d_refMultipleDDicts.

Примечание 1: Загрузка словаря включает в себя создание таблиц, что оказывает существенное влияние на использование CPU и задержку. Для компенсации стоимости рекомендуется использовать "load once, use many times". Примечание.

Содержимое 2 :`dict`  будет скопировано внутри системы, поэтому `dict` можно будет освободить после загрузки. Вместо этого используйте ZSTD_DCtx_loadDictionary_byReference() для ссылки на содержимое словаря. Примечание 3: используйте ZSTD_DCtx_loadDictionary_advanced(), чтобы контролировать загрузку и интерпретацию содержимого словаря.

**Форма вызова [`ZSTD_DCtx_loadDictionary`](../archive.lm2#L15400):**

```lm2
archive\zstd\DCtx_loadDictionary(input_dctx input_dict input_dictSize)
```

**Реализация C:** [zstd.c:44918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44918)

Источник: [zstd.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1208) · [Адаптер LMX: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15381) · [zstd.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1225) · [Адаптер LMX: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1225 (zstd: ZSTD_DCtx_loadDictionary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1225) · [Адаптер LMX: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15381)


<a id="method-capi_7ce5520a8506281b"></a>
## `ZSTD_DCtx_loadDictionary_advanced`

Требуется v1.6.0+ То же, что и ZSTD_DCtx_loadDictionary(), но дает прямой контроль над тем, как загружать словарь (путем копирования? по ссылке?) и как его интерпретировать (автоматически? принудительный необработанный режим? только полный режим?).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary_advanced ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_DCtx_loadDictionary_advanced`](../archive.lm2#L15484):**

```lm2
archive\zstd\DCtx_loadDictionary_advanced(input_dctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

**Реализация C:** [zstd.c:44894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44894)

Источник: [zstd.h:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1227) · [Адаптер LMX: archive.lm2:15467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15467) · [zstd.h:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1232) · [Адаптер LMX: archive.lm2:15467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15467)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1232 (zstd: ZSTD_DCtx_loadDictionary_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1232) · [Адаптер LMX: archive.lm2:15467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15467)


<a id="method-capi_c96cee22f3ba266f"></a>
## `ZSTD_DCtx_loadDictionary_byReference`

То же, что ZSTD_DCtx_loadDictionary(), но ссылается на содержимое `dict`, а не копирует его в `dctx`. Это экономит memory, если `dict` остается. Однако крайне важно, чтобы `dict` оставался доступным (и неизмененным) во время использования, поэтому он должен пережить распаковку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_loadDictionary_byReference ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_DCtx_loadDictionary_byReference`](../archive.lm2#L15410):**

```lm2
archive\zstd\DCtx_loadDictionary_byReference(input_dctx input_dict input_dictSize)
```

**Реализация C:** [zstd.c:44913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44913)

Источник: [zstd.h:2525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2525) · [Адаптер LMX: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15381) · [zstd.h:2530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2530) · [Адаптер LMX: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2530 (zstd: ZSTD_DCtx_loadDictionary_byReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2530) · [Адаптер LMX: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15381)


<a id="method-capi_32a0586a4f99cba0"></a>
## `ZSTD_DCtx_refDDict`

Требуется v1.4.0+ Ссылка на подготовленный словарь, который будет использоваться для распаковки следующих frame. В режиме одиночного DDict словарь остается активным для распаковки будущих frame с использованием того же DCtx.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `ddict` | `const: @ZSTD_DDict` | Подготовленный словарь распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_refDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Специально: ссылка на NULL DDict означает "return to no-dictionary mode".
Примечание. 2: DDict только что упоминается, срок его службы должен пережить его использование из DCtx.

**Форма вызова [`ZSTD_DCtx_refDDict`](../archive.lm2#L15606):**

```lm2
archive\zstd\DCtx_refDDict(input_dctx input_ddict)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При вызове с включенным ZSTD_d_refMultipleDDicts повторные вызовы этой function будут сохранять ссылки DDict в таблице, а DDict, используемый для распаковки, будет определен во время распаковки в соответствии с dict ID в frame.
memory для таблицы выделяется при первом вызове refDDict. Таблица освобождается с помощью ZSTD_DCtx_refDDict(dctx, NULL), ZSTD_DCtx_reset() с ZSTD_reset_parameters или ZSTD_reset_session_and_parameters, любым вызовом ZSTD_DCtx_loadDictionary() или ZSTD_DCtx_refPrefix(), отключением режима нескольких DDict и ZSTD_freeDCtx().

Отключение режима Multiple-DDict освобождает все словарные ссылки из набора; ни один словарь из набора не сохраняется для последующей распаковки. Ссылка на DDict делает недействительным любой ранее загруженный словарь или префикс.

При вызове с отключенным ZSTD_d_refMultipleDDicts (по умолчанию) будет управляться только один словарь и эффективно ссылаться на любой предыдущий словарь "discards".

</details>

**Реализация C:** [zstd.c:44978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44978)

Источник: [zstd.h:1234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1234) · [Адаптер LMX: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15594) · [zstd.h:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1258) · [Адаптер LMX: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15594)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1258 (zstd: ZSTD_DCtx_refDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1258) · [Адаптер LMX: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15594)


<a id="method-capi_5756e43130beb926"></a>
## `ZSTD_DCtx_refPrefix`

Требуется v1.4.0+. Ссылка на префикс (словарь одноразового использования) для распаковки. Это операция, обратная ZSTD_CCtx_refPrefix(), и она должна использовать тот же префикс, который использовался при сжатии.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `prefix` | `const: @` | Предыдущие несжатые байты, используемые как префиксный словарь следующего кадра. † |
| `prefixSize` | `size_t` | Длина или размер данных, на которые ссылается `prefix`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_refPrefix ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Примечание 1: добавление любого префикса (включая NULL или префикс нулевого размера) делает недействительным любой ранее установленный префикс или словарь, включая справочную таблицу с несколькими DDict. Успешная загрузка или ссылка на другой словарь или вызов ZSTD_initDStream() также отбрасывает префикс.

Примечание. 2: имеется ссылка на buffer префикса. Он **должен** пережить декомпрессию. Он должен оставаться неизменным до тех пор, пока не вернется одноразовый вызов, не завершится потоковый frame или пока префикс не будет явно отброшен.

Примечание 3: по умолчанию префикс рассматривается как необработанный контент (ZSTD_dct_rawContent). Используйте ZSTD_DCtx_refPrefix_advanced() для изменения dictMode (Экспериментальный раздел). Примечание 4: Ссылка на префикс необработанного содержимого практически не требует затрат ни процессора, ни memory.

Полный словарь обходится дороже, так как требует построения таблиц.

**Форма вызова [`ZSTD_DCtx_refPrefix`](../archive.lm2#L15442):**

```lm2
archive\zstd\DCtx_refPrefix(input_dctx input_prefix input_prefixSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется v1.4.0+. Ссылка на префикс (словарь одноразового использования) для распаковки. Это операция, обратная ZSTD_CCtx_refPrefix(), и она должна использовать тот же префикс, который использовался при сжатии.

Префикс используется **только один раз**: - ZSTD_decompressDCtx() использует его ровно для одного вызова, включая все frame в объединенном вводе. Вызов использует префикс, даже если входные данные пусты, содержат только пропускаемые frame или выдают ошибку. - ZSTD_decompressStream() использует его до тех пор, пока первый frame не будет полностью декодирован и сброшен, на что указывает return value 0.

Сюда входят пустые frame и frame с возможностью пропуска, даже если они не производят вывода. function явного словаря ZSTD_decompress_usingDict() и ZSTD_decompress_usingDDict() вместо этого используют argument словаря и не используют префикс, настроенный в DCtx.

ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only) сохраняет неиспользуемый префикс, если распаковка потоковой передачи не началась. После начала потоковой передачи, даже с неполным заголовком, сброс только для сеанса приводит к отмене frame и префикса. После ошибки потоковой передачи DCtx может находиться в неопределенном состоянии и должен быть сброшен, прежде чем потоковая передача сможет возобновиться.

Ошибки, возвращаемые до начала потоковой передачи, могут привести к тому, что будет установлен неиспользуемый префикс. Чтобы безоговорочно отбросить его, используйте ZSTD_reset_session_and_parameters или ZSTD_reset_parameters, когда ни один frame не активен. Последний может выйти из строя с помощью ZSTD_error_stage_wrong во время распаковки.

</details>

**Реализация C:** [zstd.c:44930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44930)

Источник: [zstd.h:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1260) · [Адаптер LMX: archive.lm2:15421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15421) · [zstd.h:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1298) · [Адаптер LMX: archive.lm2:15421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15421)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1298 (zstd: ZSTD_DCtx_refPrefix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1298) · [Адаптер LMX: archive.lm2:15421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15421)


<a id="method-capi_2d37a56a395a1ca0"></a>
## `ZSTD_DCtx_refPrefix_advanced`

То же, что и ZSTD_DCtx_refPrefix(), но дает более точный контроль над интерпретацией содержимого префикса (автоматически? принудительный необработанный режим (по умолчанию)? только полный режим?). Префикс имеет такое же поведение одноразового использования и сброса, как описано в ZSTD_DCtx_refPrefix().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `prefix` | `const: @` | Предыдущие несжатые байты, используемые как префиксный словарь следующего кадра. † |
| `prefixSize` | `size_t` | Длина или размер данных, на которые ссылается `prefix`. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_refPrefix_advanced ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_DCtx_refPrefix_advanced`](../archive.lm2#L15462):**

```lm2
archive\zstd\DCtx_refPrefix_advanced(input_dctx input_prefix input_prefixSize input_dictContentType)
```

**Реализация C:** [zstd.c:44923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44923)

Источник: [zstd.h:2532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2532) · [Адаптер LMX: archive.lm2:15447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15447) · [zstd.h:2537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2537) · [Адаптер LMX: archive.lm2:15447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15447)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2537 (zstd: ZSTD_DCtx_refPrefix_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2537) · [Адаптер LMX: archive.lm2:15447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15447)


<a id="method-capi_49eb19328ba53014"></a>
## `ZSTD_DCtx_reset`

Верните DCtx в чистое состояние. Сессия и parameter могут быть сброшены вместе или по отдельности. ZSTD_reset_parameters можно использовать только в том случае, если ни один frame не распаковывается; в противном случае возвращается ZSTD_error_stage_wrong без сброса parameter. ZSTD_reset_session_and_parameters также удаляет любой активный frame. Успешный сброс parameter отбрасывает любой ссылочный префикс или словарь. См. ZSTD_DCtx_refPrefix(), чтобы узнать о влиянии сброса только сеанса на префикс.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `reset` | `ZSTD_ResetDirective` | Выбирает сброс сеанса, настроек либо обоих состояний. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_reset ( ZSTD_DCtx * dctx , ZSTD_ResetDirective reset )
```

**Результат:** : 0 или error code, который можно проверить с помощью ZSTD_isError().

**Форма вызова [`ZSTD_DCtx_reset`](../archive.lm2#L15342):**

```lm2
archive\zstd\DCtx_reset(input_dctx input_reset)
```

**Реализация C:** [zstd.c:45155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45155)

Источник: [zstd.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-714) · [Адаптер LMX: archive.lm2:15330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15330) · [zstd.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-724) · [Адаптер LMX: archive.lm2:15330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15330)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:724 (zstd: ZSTD_DCtx_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-724) · [Адаптер LMX: archive.lm2:15330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15330)


<a id="method-capi_d3c29a0d00eaf687"></a>
## `ZSTD_DCtx_setFormat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `format` | `ZSTD_format_e` | Выбор формата кадра: обычный Zstandard либо вариант без сигнатуры. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_setParameter() instead" ) ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setFormat ( ZSTD_DCtx * dctx , ZSTD_format_e format )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_setParameter() instead" ) size_t`.

**Форма вызова `ZSTD_DCtx_setFormat`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:45018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45018)

Источник: [zstd.h:2677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2677) · [Описание LMX: archives_zstd.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-101)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2677 (zstd: ZSTD_DCtx_setFormat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2677) · [Описание LMX: archives_zstd.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-101)


<a id="method-capi_80731b804c70b4db"></a>
## `ZSTD_DCtx_setMaxWindowSize`

Отказывается выделять внутренние buffer для frame, требующих размера окна, превышающего предусмотренный предел. Это защищает context декодера от резервирования слишком большого количества memory для себя (потенциальный сценарий атаки). Этот parameter полезен только в потоковом режиме, поскольку в однопроходном режиме внутренний buffer не выделяется. По умолчанию context распаковки принимает все размеры окон <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `maxWindowSize` | `size_t` | Максимальный размер окна истории распаковки в байтах. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setMaxWindowSize ( ZSTD_DCtx * dctx , size_t maxWindowSize )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_DCtx_setMaxWindowSize`](../archive.lm2#L15628):**

```lm2
archive\zstd\DCtx_setMaxWindowSize(input_dctx input_maxWindowSize)
```

**Реализация C:** [zstd.c:45006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45006)

Источник: [zstd.h:2539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2539) · [Адаптер LMX: archive.lm2:15617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15617) · [zstd.h:2546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2546) · [Адаптер LMX: archive.lm2:15617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15617)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2546 (zstd: ZSTD_DCtx_setMaxWindowSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2546) · [Адаптер LMX: archive.lm2:15617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15617)


<a id="method-capi_a93ca57ef335f1e9"></a>
## `ZSTD_DCtx_setParameter`

Установите один parameter сжатия, выбранный перечислением ZSTD_dParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_dParam_getBounds(). Предоставление значения за пределами границы либо зафиксирует его, либо вызовет ошибку (в зависимости от parameter). Установка parameter возможна только во время инициализации frame (до начала распаковки).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `param` | `ZSTD_dParameter` | Значение ZSTD_dParameter, выбирающее параметр распаковки для изменения, чтения или проверки границ. † |
| `value` | `int` | Новое значение настройки, выбранной param. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_setParameter ( ZSTD_DCtx * dctx , ZSTD_dParameter param , int value )
```

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_DCtx_setParameter`](../archive.lm2#L15360):**

```lm2
archive\zstd\DCtx_setParameter(input_dctx input_param input_value)
```

**Реализация C:** [zstd.c:45108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45108)

Источник: [zstd.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-705) · [Адаптер LMX: archive.lm2:15347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15347) · [zstd.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-712) · [Адаптер LMX: archive.lm2:15347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15347)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:712 (zstd: ZSTD_DCtx_setParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-712) · [Адаптер LMX: archive.lm2:15347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15347)


<a id="method-capi_4d8d9157edf28331"></a>
## `ZSTD_DStreamInSize`

<рекомендуемый размер input buffer

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DStreamInSize ( void )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
#include "common.h"    // Helper functions, CHECK(), and CHECK_ZSTD()

static void decompressFile_orDie(const char* fname)
{
    FILE* const fin  = fopen_orDie(fname, "rb");
    size_t const buffInSize = ZSTD_DStreamInSize();
    void*  const buffIn  = malloc_orDie(buffInSize);
    FILE* const fout = stdout;
    size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
    void*  const buffOut = malloc_orDie(buffOutSize);

    ZSTD_DCtx* const dctx = ZSTD_createDCtx();
    CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_DStreamInSize`](../archive.lm2#L16264):**

```lm2
archive\zstd\DStreamInSize()
```

<a id="worked-capi_4d8d9157edf28331"></a>
**Пример на LMX · `ZSTD_DStreamInSize`**

Сравним результат `DStreamInSize` с порогом 16, включая саму границу.

```lm2
size_t: measured := archive\zstd\DStreamInSize()
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [zstd.c:44891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44891)

Источник: [zstd.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-983) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [streaming_decompression.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=ru#line-20)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:983 (zstd: ZSTD_DStreamInSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-983) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)


<a id="method-capi_c144a9956e42118b"></a>
## `ZSTD_DStreamOutSize`

<рекомендуемый размер output buffer. Гарантия успешной очистки хотя бы одного полного блока при любых обстоятельствах.

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DStreamOutSize ( void )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
{
    FILE* const fin  = fopen_orDie(fname, "rb");
    size_t const buffInSize = ZSTD_DStreamInSize();
    void*  const buffIn  = malloc_orDie(buffInSize);
    FILE* const fout = stdout;
    size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
    void*  const buffOut = malloc_orDie(buffOutSize);

    ZSTD_DCtx* const dctx = ZSTD_createDCtx();
    CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");

    /* This loop assumes that the input file is one or more concatenated zstd
     * streams. This example won't work if there is trailing non-zstd data at
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_DStreamOutSize`](../archive.lm2#L16271):**

```lm2
archive\zstd\DStreamOutSize()
```

**Реализация C:** [zstd.c:44892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44892)

Источник: [zstd.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-984) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [streaming_decompression.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=ru#line-23)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:984 (zstd: ZSTD_DStreamOutSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-984) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)


<a id="method-capi_af69013399075e52"></a>
## `ZSTD_adjustCParams`

Оптимизировать parameters для заданных `srcSize` и `dictSize`. Если `srcSize` неизвестен, используйте ZSTD_CONTENTSIZE_UNKNOWN. При отсутствии dictionary `dictSize` должен быть `0`. cPar может быть недопустимым: в возвращаемой @return struct все parameters ограничиваются допустимым range. Эта function никогда не завершается ошибкой (wide contract)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cPar` | `ZSTD_compressionParameters` | Настройки сжатия Zstandard, передаваемые операции. † |
| `srcSize` | `ulonglong` | Длина несжатого входа в байтах для оценки выхода или настройки параметров сжатия. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |

**Тип результата LMX:** `ZSTD_compressionParameters`.

```c
ZSTDLIB_STATIC_API ZSTD_compressionParameters ZSTD_adjustCParams ( ZSTD_compressionParameters cPar , unsigned long long srcSize , size_t dictSize )
```

**Нативный результат:** `ZSTD_compressionParameters`.

**Форма вызова [`ZSTD_adjustCParams`](../archive.lm2#L14427):**

```lm2
archive\zstd\adjustCParams(input_cPar input_srcSize input_dictSize)
```

**Реализация C:** [zstd.c:25216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25216)

Источник: [zstd.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2032) · [Адаптер LMX: archive.lm2:14414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14414) · [zstd.h:2038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2038) · [Адаптер LMX: archive.lm2:14414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14414)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2038 (zstd: ZSTD_adjustCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2038) · [Адаптер LMX: archive.lm2:14414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14414)


<a id="method-capi_0638446e33efbb21"></a>
## `ZSTD_cParam_getBounds`

Все parameter должны принадлежать интервалу с нижней и верхней границей, иначе они либо вызовут ошибку, либо будут автоматически ограничены.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cParam` | `ZSTD_cParameter` | Значение ZSTD_cParameter, выбирающее параметр сжатия для изменения, чтения или проверки границ. † |

**Тип результата LMX:** `ZSTD_bounds`.

```c
ZSTDLIB_API ZSTD_bounds ZSTD_cParam_getBounds ( ZSTD_cParameter cParam )
```

**Результат:** : structure ZSTD_bounds, содержащая
- field статуса ошибки, которое необходимо проверить с помощью ZSTD_isError().
- нижняя и верхняя границы, оба включительно

**Форма вызова [`ZSTD_cParam_getBounds`](../archive.lm2#L14142):**

```lm2
archive\zstd\cParam_getBounds(input_cParam)
```

**Реализация C:** [zstd.c:24002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24002)

Источник: [zstd.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-575) · [Адаптер LMX: archive.lm2:14133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14133) · [zstd.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-582) · [Адаптер LMX: archive.lm2:14133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14133)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:582 (zstd: ZSTD_cParam_getBounds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-582) · [Адаптер LMX: archive.lm2:14133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14133)


<a id="method-capi_b869fe1f5d9a625d"></a>
## `ZSTD_checkCParams`

Убедитесь, что значения параметров находятся в пределах разрешенного диапазона.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `ZSTD_compressionParameters` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_checkCParams ( ZSTD_compressionParameters params )
```

**Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError())

**Форма вызова [`ZSTD_checkCParams`](../archive.lm2#L14180):**

```lm2
archive\zstd\checkCParams(input_params)
```

**Реализация C:** [zstd.c:24992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24992)

Источник: [zstd.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2027) · [Адаптер LMX: archive.lm2:14173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14173) · [zstd.h:2030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2030) · [Адаптер LMX: archive.lm2:14173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14173)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2030 (zstd: ZSTD_checkCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2030) · [Адаптер LMX: archive.lm2:14173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14173)


<a id="method-capi_401975d9a2ff1e21"></a>
## `ZSTD_compress`

Сжимает содержимое `src` как один сжатый zstd frame в уже выделенный `dst`. Примечание. Предоставление `dstCapacity >= ZSTD_compressBound(srcSize)` гарантирует, что zstd будет иметь достаточно места для успешного сжатия данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress ( void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

**Результат:** : сжатый размер, записанный в `dst` (<= `dstCapacity), или error code в случае сбоя (который можно проверить с помощью ZSTD_isError()).

**Фрагмент исходного примера:**

```c

/* Compress.
 * If you are doing many compressions, you may want to reuse the context.
 * See the multiple_simple_compression.c example.
 */
size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_compress`](../archive.lm2#L16037):**

```lm2
archive\zstd\compress(input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
```

**Реализация C:** [zstd.c:29049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29049)

Источник: [zstd.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-154) · [Адаптер LMX: archive.lm2:16019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16019) · [zstd.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-160) · [Адаптер LMX: archive.lm2:16019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16019) · [simple_compression.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_compression.c&lang=ru#line-28)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:160 (zstd: ZSTD_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-160) · [Адаптер LMX: archive.lm2:16019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16019)


<a id="method-capi_3168cdfe9fad46f0"></a>
## `ZSTD_compress2`

Работает так же, как ZSTD_compressCCtx(), но parameter сжатия задаются с использованием расширенного API. (обратите внимание, что эта точка входа даже не предоставляет parameter уровня сжатия).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress2 ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Результат:** : сжатый размер, записанный в `dst` (<= `dstCapacity), или error code в случае сбоя (который можно проверить с помощью ZSTD_isError()).

**Форма вызова [`ZSTD_compress2`](../archive.lm2#L15060):**

```lm2
archive\zstd\compress2(input_cctx input_dst input_dstCapacity input_src input_srcSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Работает так же, как ZSTD_compressCCtx(), но parameter сжатия задаются с использованием расширенного API. (обратите внимание, что эта точка входа даже не предоставляет parameter уровня сжатия). ZSTD_compress2() всегда начинает новый frame. Если в cctx хранятся данные из ранее незавершенного frame, все о нем забывается. - parameter сжатия помещаются в CCtx перед началом сжатия с помощью ZSTD_CCtx_set*(). - function всегда блокируется и возвращается после завершения сжатия. Примечание. Предоставление `dstCapacity >= ZSTD_compressBound(srcSize)` гарантирует, что zstd будет иметь достаточно места для успешного сжатия данных, хотя возможен сбой по другим причинам.

</details>

**Реализация C:** [zstd.c:30179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-30179)

Источник: [zstd.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-637) · [Адаптер LMX: archive.lm2:15042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15042) · [zstd.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-649) · [Адаптер LMX: archive.lm2:15042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15042)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:649 (zstd: ZSTD_compress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-649) · [Адаптер LMX: archive.lm2:15042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15042)


<a id="method-capi_e7c80db3af5ed6a9"></a>
## `ZSTD_compressBegin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin ( ZSTD_CCtx * cctx , int compressionLevel )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова `ZSTD_compressBegin`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:28887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28887)

Источник: [zstd.h:3100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3100) · [Описание LMX: archives_zstd.lmx:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-118)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3100 (zstd: ZSTD_compressBegin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3100) · [Описание LMX: archives_zstd.lmx:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-118)


<a id="method-capi_ed54e9830079d9da"></a>
## `ZSTD_compressBegin_advanced`

< pledgedSrcSize: если srcSize неизвестен во время инициализации, используйте ZSTD_CONTENTSIZE_UNKNOWN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `params` | `ZSTD_parameters` | Настройки сжатия Zstandard, передаваемые операции. † |
| `pledgedSrcSize` | `ulonglong` | Обещанная полная длина несжатого входа кадра либо предусмотренное значение неизвестного размера. † |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Форма вызова `ZSTD_compressBegin_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:28857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28857)

Источник: [zstd.h:3114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3114) · [Описание LMX: archives_zstd.lmx:119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-119)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3114 (zstd: ZSTD_compressBegin_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3114) · [Описание LMX: archives_zstd.lmx:119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-119)


<a id="method-capi_bbbbd21d58448763"></a>
## `ZSTD_compressBegin_usingCDict`

< примечание: произойдет сбой, если cdict==NULL

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова `ZSTD_compressBegin_usingCDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29471)

Источник: [zstd.h:3104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3104) · [Описание LMX: archives_zstd.lmx:120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-120)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3104 (zstd: ZSTD_compressBegin_usingCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3104) · [Описание LMX: archives_zstd.lmx:120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-120)


<a id="method-capi_c233b9717fb39d2c"></a>
## `ZSTD_compressBegin_usingCDict_advanced`

parameter сжатия уже установлены в cdict. pledgedSrcSize должен быть правильным. Если srcSize неизвестен, используйте макрос ZSTD_CONTENTSIZE_UNKNOWN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |
| `fParams` | `const: ZSTD_frameParameters` | Настройки заголовка кадра: наличие размера данных, контрольной суммы и идентификатора словаря. † |
| `pledgedSrcSize` | `const: ulonglong` | Обещанная полная длина несжатого входа кадра либо предусмотренное значение неизвестного размера. † |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict_advanced ( ZSTD_CCtx * const cctx , const ZSTD_CDict * const cdict , ZSTD_frameParameters const fParams , unsigned long long const pledgedSrcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Форма вызова `ZSTD_compressBegin_usingCDict_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29456)

Источник: [zstd.h:3117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3117) · [Описание LMX: archives_zstd.lmx:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3117 (zstd: ZSTD_compressBegin_usingCDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3117) · [Описание LMX: archives_zstd.lmx:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-121)


<a id="method-capi_0186d65c5b0142f6"></a>
## `ZSTD_compressBegin_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingDict ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , int compressionLevel )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова `ZSTD_compressBegin_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:28882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28882)

Источник: [zstd.h:3102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3102) · [Описание LMX: archives_zstd.lmx:122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-122)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3102 (zstd: ZSTD_compressBegin_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3102) · [Описание LMX: archives_zstd.lmx:122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-122)


<a id="method-capi_fa9b04f6f2324929"></a>
## `ZSTD_compressBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBlock ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Форма вызова `ZSTD_compressBlock`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:28426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28426)

Источник: [zstd.h:3285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3285) · [Описание LMX: archives_zstd.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-123)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3285 (zstd: ZSTD_compressBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3285) · [Описание LMX: archives_zstd.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-123)


<a id="method-capi_c8501e55fe98b393"></a>
## `ZSTD_compressBound`

< максимальный сжатый размер в худшем случае при однопроходном сценарии

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `srcSize` | `size_t` | Длина несжатого входа в байтах для оценки выхода или настройки параметров сжатия. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressBound ( size_t srcSize )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c

static void compress_orDie(const char* fname, const char* oname)
{
    size_t fSize;
    void* const fBuff = mallocAndLoadFile_orDie(fname, &fSize);
    size_t const cBuffSize = ZSTD_compressBound(fSize);
    void* const cBuff = malloc_orDie(cBuffSize);

    /* Compress.
     * If you are doing many compressions, you may want to reuse the context.
     * See the multiple_simple_compression.c example.
     */
    size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_compressBound`](../archive.lm2#L16610):**

```lm2
archive\zstd\compressBound(input_srcSize)
```

**Реализация C:** [zstd.c:23641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23641)

Источник: [zstd.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604) · [simple_compression.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_compression.c&lang=ru#line-21)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:272 (zstd: ZSTD_compressBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604)


<a id="method-capi_4d2b4f8b1c29abc9"></a>
## `ZSTD_compressCCtx`

То же, что и ZSTD_compress(), с использованием явного ZSTD_CCtx. Важно: чтобы отразить поведение `ZSTD_compress()`, эта function сжимает до запрошенного уровня сжатия __ignoring любой другой расширенный parameter__. Если какой-либо расширенный parameter был установлен с помощью расширенного API, все они будут сброшены. Остался только @compressionLevel.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressCCtx ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_compressCCtx`](../archive.lm2#L15111):**

```lm2
archive\zstd\compressCCtx(input_cctx input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
```

**Реализация C:** [zstd.c:29039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29039)

Источник: [zstd.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-306) · [Адаптер LMX: archive.lm2:15093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15093) · [zstd.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:15093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15093)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:314 (zstd: ZSTD_compressCCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:15093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15093)

<a id="scenario-zstd-reuse-context"></a>
**Использовать один контекст для разных сообщений**

Создадим контекст сжатия один раз и последовательно обработаем сообщения разной длины. Для второго сообщения поменяем уровень сжатия.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/archive.lm2"

ZstdReuseContext:
    return: int
    run:
        []char:
            first := "first packet"
            second := "second packet: longer and independent"
        @archive\zstd\ZSTD_CCtx: context := archive\createCCtx()
        if: context = 0
            return: 1
        [128]uchar: packed
        [64]uchar: restored
        int:
            failed := 0
            i := 0
        while: i < 2
            @char: message := @first[0]
            size_t: messageSize := length(first)
            if: i = 1
                message := @second[0]
                messageSize := length(second)
            size_t: count := archive\compressCCtx(context @packed[0] 128 message messageSize (1 + i * 4))
            if: archive\isError(count) != 0
                failed := 1
                break
            size_t: decoded := archive\decompress(@restored[0] 64 @packed[0] count)
            if: archive\isError(decoded) != 0 || decoded != messageSize
                failed := 1
                break
            if: Standard\memcmp(@restored[0] message messageSize) != 0
                failed := 1
                break
            i += 1
        if: archive\isError(archive\freeCCtx(context)) != 0 || failed != 0
            return: 1
        Standard\puts("zstd-reuse-context: ok")
        return: 0
```

Каждый полученный кадр распаковывается независимо. После двух операций контекст освобождается, а выходные буферы остаются собственностью вызывающего кода.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-reuse-context.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-reuse-context.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_5ce93dc50fcf0be6"></a>
## `ZSTD_compressContinue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressContinue ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова `ZSTD_compressContinue`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:28395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28395)

Источник: [zstd.h:3107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3107) · [Описание LMX: archives_zstd.lmx:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-126)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3107 (zstd: ZSTD_compressContinue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3107) · [Описание LMX: archives_zstd.lmx:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-126)


<a id="method-capi_f1da51615ff14a8d"></a>
## `ZSTD_compressEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressEnd ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова `ZSTD_compressEnd`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:28986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28986)

Источник: [zstd.h:3109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3109) · [Описание LMX: archives_zstd.lmx:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-127)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3109 (zstd: ZSTD_compressEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3109) · [Описание LMX: archives_zstd.lmx:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-127)


<a id="method-capi_6f432648a70fbf44"></a>
## `ZSTD_compressSequences`

Сжать array ZSTD_Sequence, связанный с buffer @src, в dst. содержит весь ввод (а не только литералы). Если @srcSize > sum(sequence.length), оставшиеся byte считаются литералами. Если включен словарь, то cctx должен ссылаться на dict (см.: ZSTD_CCtx_refCDict(), ZSTD_CCtx_loadDictionary(), etc.). Весь исходник сжимается в один frame.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `inSeqs` | `const: @ZSTD_Sequence` | Входные последовательности с длинами литералов, длинами совпадений, смещениями и необязательными разделителями блоков. † |
| `inSeqsSize` | `size_t` | Длина или размер данных, на которые ссылается `inSeqs`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequences ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t inSeqsSize , const void * src , size_t srcSize )
```

**Результат:** : окончательный сжатый размер или error code ZSTD.

**Форма вызова [`ZSTD_compressSequences`](../archive.lm2#L15192):**

```lm2
archive\zstd\compressSequences(input_cctx input_dst input_dstCapacity input_inSeqs input_inSeqsSize input_src input_srcSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Поведение сжатия меняется в зависимости от parameter cctx. В частности:
Если ZSTD_c_blockDelimiters == ZSTD_sf_noBlockDelimiters, , ожидается, что array ZSTD_Sequence не будет содержать разделителей блоков (определенных в ZSTD_Sequence). Границы блоков грубо определяются на основе размера блока, полученного из cctx, и последовательности могут быть разделены. Это настройка по умолчанию.

Если ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters, , ожидается, что array ZSTD_Sequence будет содержать допустимые разделители блоков (определенные в ZSTD_Sequence). Поведение не определено, если не указаны разделители блоков.

При ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters,  можно принять решение о создании повторных кодов с помощью расширенного parameter ZSTD_c_repcodeResolution. Рекоды улучшат степень сжатия, хотя польза может сильно различаться в зависимости от последовательностей. С другой стороны, разрешение повторного кода — дорогостоящая операция.
По умолчанию он отключен при низких уровнях сжатия (<10) и включается выше порогового значения (>=10).
ZSTD_c_repcodeResolution , что позволяет напрямую управлять этой обработкой в любом направлении.

Если ZSTD_c_validateSequences == 0, , эта function слепо принимает предоставленные последовательности. Недопустимые последовательности вызывают неопределенное поведение. Если ZSTD_c_validateSequences == 1, , то function обнаружит недопустимые последовательности (см. документ zstd_compression_format.md для получения подробной информации о требованиях к offset/длине соответствия), а затем выйдет из строя и вернет ошибку.

Помимо двух настраиваемых экспериментальных parameter, есть и другие важные parameter cctx.
- ZSTD_c_minMatch должен быть установлен меньше или равен наименьшему совпадению, сгенерированному средством поиска совпадений. Он имеет минимальное значение ZSTD_MINMATCH_MIN.
- ZSTD_c_compressionLevel  и соответственно регулирует мощность энтропийного кодера, как при обычном сжатии.
- ZSTD_c_windowLog влияет на проверку offset: эта function вернет ошибку на более высоких уровнях отладки, если предоставленное offset больше, чем разрешено спецификацией для данного журнала окна и словаря (если они есть). См.: документ/zstd_compression_format.md.

Примечание. На данный момент реплики всегда пересчитываются внутри этой function, ZSTD_Sequence.rep фактически не используется.
Примечание разработчика: как только станет доступна возможность приема репкодов, режим явного разделения блоков должен точно учитывать эти репкоды и не может создавать блок RLE, который не соответствует истории репкода.

</details>

**Реализация C:** [zstd.c:30679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-30679)

Источник: [zstd.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1712) · [Адаптер LMX: archive.lm2:15169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15169) · [zstd.h:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1749) · [Адаптер LMX: archive.lm2:15169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1749 (zstd: ZSTD_compressSequences)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1749) · [Адаптер LMX: archive.lm2:15169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15169)


<a id="method-capi_35a5ef2b5d261329"></a>
## `ZSTD_compressSequencesAndLiterals`

Это вариант ZSTD_compressSequences(), который вместо получения (src,srcSize) в качестве входного parameter получает (литералы, litSize), то есть все литералы, уже извлеченные и помещенные в один непрерывный buffer. Это может быть полезно, если процесс генерации последовательностей также генерирует buffer литералов, пропуская таким образом этап извлечения + кэширования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `inSeqs` | `const: @ZSTD_Sequence` | Входные последовательности с длинами литералов, длинами совпадений, смещениями и необязательными разделителями блоков. † |
| `nbSequences` | `size_t` | Число записей последовательностей в inSeqs. † |
| `literals` | `const: @` | Непрерывный массив байтов всех литералов, указанных входными последовательностями. † |
| `litSize` | `size_t` | Число байтов литералов, равное сумме их длин в последовательностях. † |
| `litBufCapacity` | `size_t` | Вместимость буфера литералов, минимум на восемь байтов больше litSize. † |
| `decompressedSize` | `size_t` | Точное число несжатых байтов, представленных последовательностями. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequencesAndLiterals ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t nbSequences , const void * literals , size_t litSize , size_t litBufCapacity , size_t decompressedSize )
```

**Результат:** : окончательный сжатый размер или error code ZSTD.

**Форма вызова [`ZSTD_compressSequencesAndLiterals`](../archive.lm2#L15164):**

```lm2
archive\zstd\compressSequencesAndLiterals(input_cctx input_dst input_dstCapacity input_inSeqs input_nbSequences input_literals input_litSize input_litBufCapacity input_decompressedSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это вариант ZSTD_compressSequences(), который вместо получения (src,srcSize) в качестве входного parameter получает (литералы, litSize), то есть все литералы, уже извлеченные и помещенные в один непрерывный buffer. Это может быть полезно, если процесс генерации последовательностей также генерирует buffer литералов, пропуская таким образом этап извлечения + кэширования.

Это оптимизация скорости, полезная при соблюдении правильных условий, но она также имеет следующие ограничения: - Поддерживается только режим явного разделителя - В настоящее время не поддерживается проверка последовательностей (поэтому входным последовательностям доверяют) - Несовместимо с контрольной суммой frame, которую необходимо отключить - Если какой-либо блок несжимаем, произойдет сбой и вернет ошибку - @litSize должен быть == суммой всех field @.litLength в @ inSeqs.

Любое несоответствие приведет к ошибке. - @litBufCapacity — это размер базового buffer, в который записываются литералы, начиная с адреса @literals. должен быть как минимум на 8 byte больше, чем @litSize. - @decompressedSize должен быть правильным и соответствовать сумме всех последовательностей. Любое несоответствие приведет к ошибке. - Каждый блок должен регенерировать не более ZSTD_BLOCKSIZE_MAX byte или меньше при меньшем окне или ZSTD_c_maxBlockSize. Блок большего размера вызовет ошибку.

</details>

**Реализация C:** [zstd.c:31706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31706)

Источник: [zstd.h:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1755) · [Адаптер LMX: archive.lm2:15139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15139) · [zstd.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1776) · [Адаптер LMX: archive.lm2:15139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15139)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1776 (zstd: ZSTD_compressSequencesAndLiterals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1776) · [Адаптер LMX: archive.lm2:15139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15139)


<a id="method-capi_3f70e5f5fba5fa85"></a>
## `ZSTD_compressStream`

Альтернатива для ZSTD_compressStream2(zcs,output,input,ZSTD_e_continue). Примечание. return value отличается. ZSTD_compressStream() возвращает подсказку для следующего размера чтения (если оно не равно нулю и не является ошибкой). ZSTD_compressStream2() возвращает минимальное количество byte, оставшихся для сброса (если оно не равно нулю и не является ошибкой).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `output` | `@ZSTD_outBuffer` | Описание выходного буфера: адрес, вместимость и позиция записи. † |
| `input` | `@ZSTD_inBuffer` | Описание входного буфера: адрес, размер и позиция потребления данных. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output , ZSTD_inBuffer * input )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_compressStream`](../archive.lm2#L15325):**

```lm2
archive\zstd\compressStream(input_zcs input_output input_input)
```

**Реализация C:** [zstd.c:29893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29893)

Источник: [zstd.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-893) · [Адаптер LMX: archive.lm2:15313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15313) · [zstd.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-899) · [Адаптер LMX: archive.lm2:15313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15313)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:899 (zstd: ZSTD_compressStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-899) · [Адаптер LMX: archive.lm2:15313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15313)


<a id="method-capi_9f378ce5eb81d8eb"></a>
## `ZSTD_compressStream2`

Требуется v1.4.0+. Действует примерно так же, как ZSTD_compressStream, с дополнительным контролем в конечной директиве. - parameter сжатия помещаются в CCtx перед началом сжатия с помощью ZSTD_CCtx_set*() - parameter сжатия не могут быть изменены после начала сжатия (сохраните список исключений в многопоточном режиме) - вывод->pos должен быть <= dstCapacity, вход->pos должен быть <= srcSize - вывод->pos и ввод->pos будут обновлены.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `output` | `@ZSTD_outBuffer` | Описание выходного буфера: адрес, вместимость и позиция записи. † |
| `input` | `@ZSTD_inBuffer` | Описание входного буфера: адрес, размер и позиция потребления данных. † |
| `endOp` | `ZSTD_EndDirective` | Указание продолжения, сброса либо завершения кадра при потоковом сжатии. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressStream2 ( ZSTD_CCtx * cctx , ZSTD_outBuffer * output , ZSTD_inBuffer * input , ZSTD_EndDirective endOp )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
do {
    /* Compress into the output buffer and write all of the output to
     * the file so we can reuse the buffer next iteration.
     */
    ZSTD_outBuffer output = { buffOut, buffOutSize, 0 };
    size_t const remaining = ZSTD_compressStream2(cctx, &output , &input, mode);
    CHECK_ZSTD(remaining);
    fwrite_orDie(buffOut, output.pos, fout);
    /* If we're on the last chunk we're finished when zstd returns 0,
     * which means its consumed all the input AND finished the frame.
     * Otherwise, we're finished when we've consumed all the input.
     */
    finished = lastChunk ? (remaining == 0) : (input.pos == input.size);
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_compressStream2`](../archive.lm2#L15010):**

```lm2
archive\zstd\compressStream2(input_cctx input_output input_input input_endOp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется v1.4.0+. Действует примерно так же, как ZSTD_compressStream, с дополнительным контролем в конечной директиве. - parameter сжатия помещаются в CCtx перед началом сжатия с помощью ZSTD_CCtx_set*() - parameter сжатия не могут быть изменены после начала сжатия (сохраните список исключений в многопоточном режиме) - вывод->pos должен быть <= dstCapacity, вход->pos должен быть <= srcSize - вывод->pos и ввод->pos будут обновлены.

Они гарантированно останутся ниже соответствующего предела. - endOp должна быть допустимой директивой. - Если nbWorkers==0 (default), function блокируется: она завершает свою работу перед возвратом к вызывающей стороне. - Когда function nbWorkers>=1,  неблокируется: она копирует часть входных данных, распределяет задания по внутренним worker thread, сбрасывает на вывод все доступное, а затем немедленно возвращает, просто указывая, что остались некоторые данные, которые необходимо сбросить.

Тем не менее, function гарантирует прогресс вперед: она вернется только после того, как прочитает или запишет хотя бы 1+ byte. - Исключение: если первый вызов запрашивает директиву ZSTD_e_end и предоставляет достаточно dstCapacity, function делегирует ZSTD_compress2(), которая всегда блокируется. - @return предоставляет минимальный объем данных, оставшихся для очистки из внутренних buffer, или error code, который можно проверить с помощью ZSTD_isError(). если @return != 0, очистка не завершена полностью, во внутренних buffer еще остались некоторые данные.

Это полезно для ZSTD_e_flush, так как в этом случае необходимо больше сбросов для очистки всех buffer. Для ZSTD_e_end @return == 0, когда внутренние buffer полностью очищены и frame завершен. - после директивы ZSTD_e_end, если внутренний buffer не полностью очищен (@return != 0), разрешены только операции ZSTD_e_end или ZSTD_e_flush. Перед началом нового задания сжатия или изменением parameter сжатия необходимо полностью очистить внутренние buffer. - примечание: если операция завершается с ошибкой, @cctx может остаться в неопределенном состоянии.

Следовательно, UB вызывает ZSTD_compressStream2() из ZSTD_compressStream() в таком состоянии. Для повторного использования после ошибки состояние должно быть сброшено, что можно сделать явно (ZSTD_CCtx_reset()) или иногда подразумевается method, запускающими новое задание сжатия (ZSTD_initCStream(), ZSTD_compressCCtx())

</details>

**Реализация C:** [zstd.c:30039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-30039)

Источник: [zstd.h:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-826) · [Адаптер LMX: archive.lm2:14995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14995) · [zstd.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-853) · [Адаптер LMX: archive.lm2:14995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14995) · [streaming_compression.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=ru#line-78)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:853 (zstd: ZSTD_compressStream2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-853) · [Адаптер LMX: archive.lm2:14995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14995)


<a id="method-capi_1324394bcea9a01a"></a>
## `ZSTD_compressStream2_simpleArgs`

То же, что ZSTD_compressStream2(), но использует в качестве argument только целочисленные type. Этот вариант может быть полезен для связующих из динамических языков, у которых возникают проблемы с обработкой structure, содержащих pointer на memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `dstPos` | `@size_t` | Выходная позиция в байтах, обновляемая после записанных данных. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `srcPos` | `@size_t` | Входная позиция в байтах, обновляемая до позиции после использованных данных. † |
| `endOp` | `ZSTD_EndDirective` | Указание продолжения, сброса либо завершения кадра при потоковом сжатии. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressStream2_simpleArgs ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos , ZSTD_EndDirective endOp )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_compressStream2_simpleArgs`](../archive.lm2#L15218):**

```lm2
archive\zstd\compressStream2_simpleArgs(input_cctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos input_endOp)
```

**Реализация C:** [zstd.c:30157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-30157)

Источник: [zstd.h:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2501) · [Адаптер LMX: archive.lm2:15197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15197) · [zstd.h:2507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2507) · [Адаптер LMX: archive.lm2:15197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2507 (zstd: ZSTD_compressStream2_simpleArgs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2507) · [Адаптер LMX: archive.lm2:15197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15197)


<a id="method-capi_c95e85baefd4e85b"></a>
## `ZSTD_compress_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `params` | `ZSTD_parameters` | Настройки сжатия Zstandard, передаваемые операции. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , ZSTD_parameters params )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_compress2" ) size_t`.

**Форма вызова `ZSTD_compress_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:28993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28993)

Источник: [zstd.h:2067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2067) · [Описание LMX: archives_zstd.lmx:133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-133)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2067 (zstd: ZSTD_compress_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2067) · [Описание LMX: archives_zstd.lmx:133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-133)


<a id="method-capi_6769cf30a5489526"></a>
## `ZSTD_compress_usingCDict`

Сжатие с использованием переваренного словаря. Рекомендуется, когда один и тот же словарь используется несколько раз. Примечание. Уровень сжатия _определяется при создании словаря time_, а parameter frame жестко запрограммированы (dictID=да, contentSize=да, контрольная сумма=нет).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress_usingCDict ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
 * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
 * and ZSTD_compress2().
 */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_compress_usingCDict`](../archive.lm2#L15134):**

```lm2
archive\zstd\compress_usingCDict(input_cctx input_dst input_dstCapacity input_src input_srcSize input_cdict)
```

**Реализация C:** [zstd.c:29504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29504)

Источник: [zstd.h:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1042) · [Адаптер LMX: archive.lm2:15116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15116) · [zstd.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1047) · [Адаптер LMX: archive.lm2:15116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15116) · [dictionary_compression.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=ru#line-55)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1047 (zstd: ZSTD_compress_usingCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1047) · [Адаптер LMX: archive.lm2:15116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15116)


<a id="method-capi_21ea11cd55880e80"></a>
## `ZSTD_compress_usingCDict_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |
| `fParams` | `ZSTD_frameParameters` | Настройки заголовка кадра: наличие размера данных, контрольной суммы и идентификатора словаря. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_usingCDict_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) size_t`.

**Форма вызова `ZSTD_compress_usingCDict_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29491)

Источник: [zstd.h:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2079) · [Описание LMX: archives_zstd.lmx:135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2079 (zstd: ZSTD_compress_usingCDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2079) · [Описание LMX: archives_zstd.lmx:135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-135)


<a id="method-capi_7a8d2bfc173590cd"></a>
## `ZSTD_compress_usingDict`

Сжатие на явном уровне сжатия с использованием словаря. Словарем может быть любой произвольный сегмент данных (также называемый префиксом) или buffer с указанной информацией (см. zdict.h). Примечание. Эта function загружает словарь, что приводит к значительной задержке запуска. Он предназначен для словаря, используемого только один раз. Примечание 2: При `dict == NULL || dictSize < 8` словарь не используется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress_usingDict ( ZSTD_CCtx * ctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , int compressionLevel )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_compress_usingDict`](../archive.lm2#L15088):**

```lm2
archive\zstd\compress_usingDict(input_ctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize input_compressionLevel)
```

**Реализация C:** [zstd.c:29024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29024)

Источник: [zstd.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-990) · [Адаптер LMX: archive.lm2:15065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15065) · [zstd.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-997) · [Адаптер LMX: archive.lm2:15065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15065)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:997 (zstd: ZSTD_compress_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-997) · [Адаптер LMX: archive.lm2:15065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15065)


<a id="method-capi_48a996bd5f8619db"></a>
## `ZSTD_createCCtx`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@ZSTD_CCtx`.

```c
ZSTDLIB_API ZSTD_CCtx * ZSTD_createCCtx ( void )
```

**Нативный результат:** `ZSTD_CCtx *`.

**Фрагмент исходного примера:**

```c
 * This function writes the dictionary id, and content size into the header.
 * But, it doesn't use a checksum. You can control these options using the
 * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
 * and ZSTD_compress2().
 */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_createCCtx`](../archive.lm2#L16204):**

```lm2
archive\zstd\createCCtx()
```

**Реализация C:** [zstd.c:23668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23668)

Источник: [zstd.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:16199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16199) · [dictionary_compression.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=ru#line-53)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:303 (zstd: ZSTD_createCCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:16199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16199)


<a id="method-capi_3dc4ec7ad278a871"></a>
## `ZSTD_createCCtxParams`

ZSTD_CCtx_params : Краткое руководство : - ZSTD_createCCtxParams() : Создать structure ZSTD_CCtx_params - ZSTD_CCtxParams_setParameter() : Поместить parameter один за другим в существующую structure ZSTD_CCtx_params. Это похоже на ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Применить parameter к существующему CCtx. Эти parameter будут применяться ко всем последующим frame. - ZSTD_compressStream2(): выполнить сжатие с использованием CCtx. - ZSTD_freeCCtxParams() : Освободить memory, принять pointer NULL.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@ZSTD_CCtx_params`.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx_params * ZSTD_createCCtxParams ( void )
```

**Нативный результат:** `ZSTD_CCtx_params *`.

**Форма вызова [`ZSTD_createCCtxParams`](../archive.lm2#L16216):**

```lm2
archive\zstd\createCCtxParams()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это можно использовать с ZSTD_estimateCCtxSize_advanced_usingCCtxParams() для статического выделения CCtx для однопоточного сжатия.

</details>

**Реализация C:** [zstd.c:23924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23924)

Источник: [zstd.h:2437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2437) · [Адаптер LMX: archive.lm2:16207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16207) · [zstd.h:2454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2454) · [Адаптер LMX: archive.lm2:16207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16207)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2454 (zstd: ZSTD_createCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2454) · [Адаптер LMX: archive.lm2:16207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16207)


<a id="method-capi_2ef482ee099ffa8e"></a>
## `ZSTD_createCCtx_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Пользовательские обработчики выделения и освобождения памяти с контекстом аллокатора. † |

**Тип результата LMX:** `@ZSTD_CCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx * ZSTD_createCCtx_advanced ( ZSTD_customMem customMem )
```

**Нативный результат:** `ZSTD_CCtx *`.

**Форма вызова [`ZSTD_createCCtx_advanced`](../archive.lm2#L14202):**

```lm2
archive\zstd\createCCtx_advanced(input_customMem)
```

**Реализация C:** [zstd.c:23687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23687)

Источник: [zstd.h:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1960) · [Адаптер LMX: archive.lm2:14197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1960 (zstd: ZSTD_createCCtx_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1960) · [Адаптер LMX: archive.lm2:14197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14197)


<a id="method-capi_06471215fc1afac5"></a>
## `ZSTD_createCDict`

При сжатии нескольких сообщений или блоков с использованием одного и того же словаря рекомендуется обрабатывать словарь только один раз, поскольку это дорогостоящая операция. ZSTD_createCDict() создаст состояние на основе словаря. Полученное состояние можно использовать для будущих операций сжатия с очень ограниченными затратами на запуск.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

**Тип результата LMX:** `@ZSTD_CDict`.

```c
ZSTDLIB_API ZSTD_CDict * ZSTD_createCDict ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

**Нативный результат:** `ZSTD_CDict *`.

**Фрагмент исходного примера:**

```c
static ZSTD_CDict* createCDict_orDie(const char* dictFileName, int cLevel)
{
    size_t dictSize;
    printf("loading dictionary %s \n", dictFileName);
    void* const dictBuffer = mallocAndLoadFile_orDie(dictFileName, &dictSize);
    ZSTD_CDict* const cdict = ZSTD_createCDict(dictBuffer, dictSize, cLevel);
    CHECK(cdict != NULL, "ZSTD_createCDict() failed!");
    free(dictBuffer);
    return cdict;
}


static void compress(const char* fname, const char* oname, const ZSTD_CDict* cdict)
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_createCDict`](../archive.lm2#L14699):**

```lm2
archive\zstd\createCDict(input_dictBuffer input_dictSize input_compressionLevel)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При сжатии нескольких сообщений или блоков с использованием одного и того же словаря рекомендуется обрабатывать словарь только один раз, поскольку это дорогостоящая операция. ZSTD_createCDict() создаст состояние на основе словаря. Полученное состояние можно использовать для будущих операций сжатия с очень ограниченными затратами на запуск.

ZSTD_CDict может быть создан один раз и использоваться несколькими thread одновременно, поскольку его использование доступно read-only. может быть выпущен после создания ZSTD_CDict, поскольку его содержимое копируется в CDict. Примечание 1: рассмотрите экспериментальную function `ZSTD_createCDict_byReference()`, если вы предпочитаете не дублировать контент @dictBuffer. Примечание 2: ZSTD_CDict может быть создан из пустого @dictBuffer, и в этом случае единственное, что он транспортирует, — это @compressionLevel.

Это может быть полезно в конвейере, использующем исключительно ZSTD_compress_usingCDict(), ожидающем parameter ZSTD_CDict с любыми данными, в том числе без известного словаря.

</details>

**Реализация C:** [zstd.c:29307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29307)

Источник: [zstd.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1022) · [Адаптер LMX: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14686) · [zstd.h:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1034) · [Адаптер LMX: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14686) · [dictionary_compression.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=ru#line-33)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1034 (zstd: ZSTD_createCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1034) · [Адаптер LMX: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14686)


<a id="method-capi_b6bcc1abbb1b473e"></a>
## `ZSTD_createCDict_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |
| `cParams` | `ZSTD_compressionParameters` | Настройки сжатия Zstandard, передаваемые операции. † |
| `customMem` | `ZSTD_customMem` | Пользовательские обработчики выделения и освобождения памяти с контекстом аллокатора. † |

**Тип результата LMX:** `@ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams , ZSTD_customMem customMem )
```

**Нативный результат:** `ZSTD_CDict *`.

**Форма вызова [`ZSTD_createCDict_advanced`](../archive.lm2#L14661):**

```lm2
archive\zstd\createCDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams input_customMem)
```

**Реализация C:** [zstd.c:29215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29215)

Источник: [zstd.h:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1965) · [Адаптер LMX: archive.lm2:14644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14644)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1965 (zstd: ZSTD_createCDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1965) · [Адаптер LMX: archive.lm2:14644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14644)


<a id="method-capi_5af12ec3d6fa4b3b"></a>
## `ZSTD_createCDict_advanced2`

Этот API является временным и, как ожидается, изменится или исчезнет в будущем!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |
| `cctxParams` | `const: @ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |
| `customMem` | `ZSTD_customMem` | Пользовательские обработчики выделения и освобождения памяти с контекстом аллокатора. † |

**Тип результата LMX:** `@ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced2 ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , const ZSTD_CCtx_params * cctxParams , ZSTD_customMem customMem )
```

**Нативный результат:** `ZSTD_CDict *`.

**Форма вызова [`ZSTD_createCDict_advanced2`](../archive.lm2#L14639):**

```lm2
archive\zstd\createCDict_advanced2(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cctxParams input_customMem)
```

**Реализация C:** [zstd.c:29292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29292)

Источник: [zstd.h:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1988) · [Адаптер LMX: archive.lm2:14621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14621) · [zstd.h:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1991) · [Адаптер LMX: archive.lm2:14621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14621)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1991 (zstd: ZSTD_createCDict_advanced2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1991) · [Адаптер LMX: archive.lm2:14621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14621)


<a id="method-capi_64643ee7b93df014"></a>
## `ZSTD_createCDict_byReference`

Создание обобщенного словаря для сжатия. Содержимое словаря просто ссылается на него, а не дублируется. Как следствие, `dictBuffer` **должен** пережить CDict, а его содержимое должно оставаться неизменным на протяжении всего времени существования CDict. примечание: эквивалент ZSTD_createCDict_advanced(), с dictLoadMethod==ZSTD_dlm_byRef

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

**Тип результата LMX:** `@ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_byReference ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

**Нативный результат:** `ZSTD_CDict *`.

**Форма вызова [`ZSTD_createCDict_byReference`](../archive.lm2#L14709):**

```lm2
archive\zstd\createCDict_byReference(input_dictBuffer input_dictSize input_compressionLevel)
```

**Реализация C:** [zstd.c:29318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29318)

Источник: [zstd.h:2009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2009) · [Адаптер LMX: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14686) · [zstd.h:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2015) · [Адаптер LMX: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14686)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2015 (zstd: ZSTD_createCDict_byReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2015) · [Адаптер LMX: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14686)


<a id="method-capi_de49286640ae8dd7"></a>
## `ZSTD_createCStream`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@ZSTD_CStream`.

```c
ZSTDLIB_API ZSTD_CStream * ZSTD_createCStream ( void )
```

**Нативный результат:** `ZSTD_CStream *`.

**Форма вызова [`ZSTD_createCStream`](../archive.lm2#L16224):**

```lm2
archive\zstd\createCStream()
```

**Реализация C:** [zstd.c:29519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29519)

Источник: [zstd.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-809) · [Адаптер LMX: archive.lm2:16219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16219)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:809 (zstd: ZSTD_createCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-809) · [Адаптер LMX: archive.lm2:16219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16219)


<a id="method-capi_0c816f0d0bef0ce0"></a>
## `ZSTD_createCStream_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Пользовательские обработчики выделения и освобождения памяти с контекстом аллокатора. † |

**Тип результата LMX:** `@ZSTD_CStream`.

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_createCStream_advanced ( ZSTD_customMem customMem )
```

**Нативный результат:** `ZSTD_CStream *`.

**Форма вызова [`ZSTD_createCStream_advanced`](../archive.lm2#L14211):**

```lm2
archive\zstd\createCStream_advanced(input_customMem)
```

**Реализация C:** [zstd.c:29530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29530)

Источник: [zstd.h:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1961) · [Адаптер LMX: archive.lm2:14206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14206)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1961 (zstd: ZSTD_createCStream_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1961) · [Адаптер LMX: archive.lm2:14206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14206)


<a id="method-capi_9717a8c1ea09e8b2"></a>
## `ZSTD_createDCtx`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@ZSTD_DCtx`.

```c
ZSTDLIB_API ZSTD_DCtx * ZSTD_createDCtx ( void )
```

**Нативный результат:** `ZSTD_DCtx *`.

**Фрагмент исходного примера:**

```c
/* Decompress using the dictionary.
 * If you need to control the decompression parameters, then use the
 * advanced API: ZSTD_DCtx_setParameter(), ZSTD_DCtx_refDDict(), and
 * ZSTD_decompressDCtx().
 */
ZSTD_DCtx* const dctx = ZSTD_createDCtx();
CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
size_t const dSize = ZSTD_decompress_usingDDict(dctx, rBuff, rSize, cBuff, cSize, ddict);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_createDCtx`](../archive.lm2#L16232):**

```lm2
archive\zstd\createDCtx()
```

**Реализация C:** [zstd.c:43436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43436)

Источник: [zstd.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-326) · [Адаптер LMX: archive.lm2:16227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16227) · [dictionary_decompression.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-62)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:326 (zstd: ZSTD_createDCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-326) · [Адаптер LMX: archive.lm2:16227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16227)


<a id="method-capi_b0b8b0ddbe49a107"></a>
## `ZSTD_createDCtx_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Пользовательские обработчики выделения и освобождения памяти с контекстом аллокатора. † |

**Тип результата LMX:** `@ZSTD_DCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_DCtx * ZSTD_createDCtx_advanced ( ZSTD_customMem customMem )
```

**Нативный результат:** `ZSTD_DCtx *`.

**Форма вызова [`ZSTD_createDCtx_advanced`](../archive.lm2#L14220):**

```lm2
archive\zstd\createDCtx_advanced(input_customMem)
```

**Реализация C:** [zstd.c:43431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43431)

Источник: [zstd.h:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1962) · [Адаптер LMX: archive.lm2:14215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14215)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1962 (zstd: ZSTD_createDCtx_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1962) · [Адаптер LMX: archive.lm2:14215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14215)


<a id="method-capi_6a8ab66afd95b092"></a>
## `ZSTD_createDDict`

Создайте обработанный словарь, готовый начать операцию распаковки без задержки при запуске. dictBuffer можно освободить после создания DDict, поскольку его содержимое копируется внутри DDict.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |

**Тип результата LMX:** `@ZSTD_DDict`.

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict ( const void * dictBuffer , size_t dictSize )
```

**Нативный результат:** `ZSTD_DDict *`.

**Фрагмент исходного примера:**

```c
static ZSTD_DDict* createDict_orDie(const char* dictFileName)
{
    size_t dictSize;
    printf("loading dictionary %s \n", dictFileName);
    void* const dictBuffer = mallocAndLoadFile_orDie(dictFileName, &dictSize);
    ZSTD_DDict* const ddict = ZSTD_createDDict(dictBuffer, dictSize);
    CHECK(ddict != NULL, "ZSTD_createDDict() failed!");
    free(dictBuffer);
    return ddict;
}

static void decompress(const char* fname, const ZSTD_DDict* ddict)
{
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_createDDict`](../archive.lm2#L14462):**

```lm2
archive\zstd\createDDict(input_dictBuffer input_dictSize)
```

**Реализация C:** [zstd.c:42976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42976)

Источник: [zstd.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1055) · [Адаптер LMX: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14453) · [zstd.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1058) · [Адаптер LMX: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14453) · [dictionary_decompression.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-24)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1058 (zstd: ZSTD_createDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1058) · [Адаптер LMX: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14453)


<a id="method-capi_d7e3c880dff31b96"></a>
## `ZSTD_createDDict_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |
| `customMem` | `ZSTD_customMem` | Пользовательские обработчики выделения и освобождения памяти с контекстом аллокатора. † |

**Тип результата LMX:** `@ZSTD_DDict`.

```c
ZSTDLIB_STATIC_API ZSTD_DDict * ZSTD_createDDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_customMem customMem )
```

**Нативный результат:** `ZSTD_DDict *`.

**Форма вызова [`ZSTD_createDDict_advanced`](../archive.lm2#L14681):**

```lm2
archive\zstd\createDDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_customMem)
```

**Реализация C:** [zstd.c:42960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42960)

Источник: [zstd.h:1998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1998) · [Адаптер LMX: archive.lm2:14666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14666)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1998 (zstd: ZSTD_createDDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1998) · [Адаптер LMX: archive.lm2:14666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14666)


<a id="method-capi_5b939b11f335548d"></a>
## `ZSTD_createDDict_byReference`

Требуется v1.6.0+. Создайте готовый словарь, готовый начать операцию распаковки без задержки при запуске. Содержимое словаря имеет ссылку и поэтому остается в dictBuffer. Важно, чтобы dictBuffer переживал DDict, он должен оставаться доступным для чтения на протяжении всего времени существования DDict.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |

**Тип результата LMX:** `@ZSTD_DDict`.

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict_byReference ( const void * dictBuffer , size_t dictSize )
```

**Нативный результат:** `ZSTD_DDict *`.

**Форма вызова [`ZSTD_createDDict_byReference`](../archive.lm2#L14471):**

```lm2
archive\zstd\createDDict_byReference(input_dictBuffer input_dictSize)
```

**Реализация C:** [zstd.c:42986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42986)

Источник: [zstd.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1060) · [Адаптер LMX: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14453) · [zstd.h:1065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1065) · [Адаптер LMX: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14453)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1065 (zstd: ZSTD_createDDict_byReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1065) · [Адаптер LMX: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14453)


<a id="method-capi_27799ab343d77f2b"></a>
## `ZSTD_createDStream`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@ZSTD_DStream`.

```c
ZSTDLIB_API ZSTD_DStream * ZSTD_createDStream ( void )
```

**Нативный результат:** `ZSTD_DStream *`.

**Форма вызова [`ZSTD_createDStream`](../archive.lm2#L16240):**

```lm2
archive\zstd\createDStream()
```

**Реализация C:** [zstd.c:44867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44867)

Источник: [zstd.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-941) · [Адаптер LMX: archive.lm2:16235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16235)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:941 (zstd: ZSTD_createDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-941) · [Адаптер LMX: archive.lm2:16235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16235)


<a id="method-capi_23d5343fcde9726c"></a>
## `ZSTD_createDStream_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Пользовательские обработчики выделения и освобождения памяти с контекстом аллокатора. † |

**Тип результата LMX:** `@ZSTD_DStream`.

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_createDStream_advanced ( ZSTD_customMem customMem )
```

**Нативный результат:** `ZSTD_DStream *`.

**Форма вызова [`ZSTD_createDStream_advanced`](../archive.lm2#L14229):**

```lm2
archive\zstd\createDStream_advanced(input_customMem)
```

**Реализация C:** [zstd.c:44878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44878)

Источник: [zstd.h:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1963) · [Адаптер LMX: archive.lm2:14224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14224)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1963 (zstd: ZSTD_createDStream_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1963) · [Адаптер LMX: archive.lm2:14224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14224)


<a id="method-capi_90a57ad6d60eae0c"></a>
## `ZSTD_createThreadPool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numThreads` | `size_t` | Число рабочих потоков в пуле сжатия. † |

**Тип результата LMX:** `@ZSTD_threadPool`.

```c
ZSTDLIB_STATIC_API ZSTD_threadPool * ZSTD_createThreadPool ( size_t numThreads )
```

**Нативный результат:** `ZSTD_threadPool *`.

**Форма вызова [`ZSTD_createThreadPool`](../archive.lm2#L16579):**

```lm2
archive\zstd\createThreadPool(input_numThreads)
```

**Реализация C:** [zstd.c:7925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-7925)

Источник: [zstd.h:1983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1983) · [Адаптер LMX: archive.lm2:16574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16574)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1983 (zstd: ZSTD_createThreadPool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1983) · [Адаптер LMX: archive.lm2:16574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16574)


<a id="method-capi_566072334303ae06"></a>
## `ZSTD_dParam_getBounds`

Все parameter должны принадлежать интервалу с нижней и верхней границей, иначе они либо вызовут ошибку, либо будут автоматически ограничены.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dParam` | `ZSTD_dParameter` | Значение ZSTD_dParameter, выбирающее параметр распаковки для изменения, чтения или проверки границ. † |

**Тип результата LMX:** `ZSTD_bounds`.

```c
ZSTDLIB_API ZSTD_bounds ZSTD_dParam_getBounds ( ZSTD_dParameter dParam )
```

**Результат:** : structure ZSTD_bounds, содержащая
- field статуса ошибки, которое необходимо проверить с помощью ZSTD_isError().
- как нижняя, так и верхняя границы включительно

**Форма вызова [`ZSTD_dParam_getBounds`](../archive.lm2#L14255):**

```lm2
archive\zstd\dParam_getBounds(input_dParam)
```

**Реализация C:** [zstd.c:45023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45023)

Источник: [zstd.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-696) · [Адаптер LMX: archive.lm2:14246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14246) · [zstd.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-703) · [Адаптер LMX: archive.lm2:14246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14246)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:703 (zstd: ZSTD_dParam_getBounds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-703) · [Адаптер LMX: archive.lm2:14246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14246)


<a id="method-capi_2cf106090bb714d1"></a>
## `ZSTD_decodingBufferSize_min`

< если размер содержимого фрейма неизвестен, введите frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `windowSize` | `ulonglong` | Размер окна истории в байтах, требуемый сжатым кадром. † |
| `frameContentSize` | `ulonglong` | Размер несжатого содержимого кадра либо поддерживаемое значение неизвестного размера. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decodingBufferSize_min ( unsigned long long windowSize , unsigned long long frameContentSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_decodingBufferSize_min`](../archive.lm2#L16631):**

```lm2
archive\zstd\decodingBufferSize_min(input_windowSize input_frameContentSize)
```

**Реализация C:** [zstd.c:45195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45195)

Источник: [zstd.h:3197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3197) · [Адаптер LMX: archive.lm2:16623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16623)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3197 (zstd: ZSTD_decodingBufferSize_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3197) · [Адаптер LMX: archive.lm2:16623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16623)


<a id="method-capi_ad16ae631e328c4a"></a>
## `ZSTD_decompress`

`compressedSize` : должен иметь размер _exact_ некоторого количества сжатых и/или пропускаемых frame. С помощью этого method можно одновременно распаковать несколько сжатых frame. Результатом будет объединение всех распакованных frame подряд. `dstCapacity` — это верхняя граница originalSize для регенерации. Распакованный размер первого frame можно извлечь с помощью ZSTD_getFrameContentSize(). Если максимальная верхняя граница неизвестна, лучше использовать потоковый режим для распаковки данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `compressedSize` | `size_t` | Длина предоставленного сжатого входа в байтах. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress ( void * dst , size_t dstCapacity , const void * src , size_t compressedSize )
```

**Результат:** : количество byte, распакованных в `dst` (<= `dstCapacity`),
 или в errorCode в случае неудачи (что можно проверить с помощью ZSTD_isError()).

**Фрагмент исходного примера:**

```c
/* Decompress.
 * If you are doing many decompressions, you may want to reuse the context
 * and use ZSTD_decompressDCtx(). If you want to set advanced parameters,
 * use ZSTD_DCtx_setParameter().
 */
size_t const dSize = ZSTD_decompress(rBuff, rSize, cBuff, cSize);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_decompress`](../archive.lm2#L15937):**

```lm2
archive\zstd\decompress(input_dst input_dstCapacity input_src input_compressedSize)
```

**Реализация C:** [zstd.c:44373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44373)

Источник: [zstd.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-164) · [Адаптер LMX: archive.lm2:15920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15920) · [zstd.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-173) · [Адаптер LMX: archive.lm2:15920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15920) · [simple_decompression.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_decompression.c&lang=ru#line-37)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:173 (zstd: ZSTD_decompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-173) · [Адаптер LMX: archive.lm2:15920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15920)


<a id="method-capi_5274d213365784b7"></a>
## `ZSTD_decompressBegin`

Инициализируйте безбуферный декодер, чтобы начать новый frame без словаря. parameter декомпрессии необходимо настроить перед вызовом этой function. Вызовите эту function ZSTD_decompressBegin_usingDict() или ZSTD_decompressBegin_usingDDict() перед первым вызовом ZSTD_decompressContinue() для каждого frame, в том числе после ZSTD_DCtx_reset(). Используйте варианты использования словаря, когда фрейму требуется словарь.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin ( ZSTD_DCtx * dctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_decompressBegin`](../archive.lm2#L16369):**

```lm2
archive\zstd\decompressBegin(input_dctx)
```

**Реализация C:** [zstd.c:44747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44747)

Источник: [zstd.h:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3199) · [Адаптер LMX: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360) · [zstd.h:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3206) · [Адаптер LMX: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3206 (zstd: ZSTD_decompressBegin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3206) · [Адаптер LMX: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360)


<a id="method-capi_3820e06f91e5ef2a"></a>
## `ZSTD_decompressBegin_usingDDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `ddict` | `const: @ZSTD_DDict` | Подготовленный словарь распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_decompressBegin_usingDDict`](../archive.lm2#L15612):**

```lm2
archive\zstd\decompressBegin_usingDDict(input_dctx input_ddict)
```

**Реализация C:** [zstd.c:44792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44792)

Источник: [zstd.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3208) · [Адаптер LMX: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15594)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3208 (zstd: ZSTD_decompressBegin_usingDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3208) · [Адаптер LMX: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15594)


<a id="method-capi_a3ef8128b5314c9a"></a>
## `ZSTD_decompressBegin_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDict ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_decompressBegin_usingDict`](../archive.lm2#L15417):**

```lm2
archive\zstd\decompressBegin_usingDict(input_dctx input_dict input_dictSize)
```

**Реализация C:** [zstd.c:44776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44776)

Источник: [zstd.h:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3207) · [Адаптер LMX: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3207 (zstd: ZSTD_decompressBegin_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3207) · [Адаптер LMX: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15381)


<a id="method-capi_bf8b1a4f34d984b4"></a>
## `ZSTD_decompressBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_decompressBlock ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Форма вызова `ZSTD_decompressBlock`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:47985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-47985)

Источник: [zstd.h:3287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3287) · [Описание LMX: archives_zstd.lmx:160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3287 (zstd: ZSTD_decompressBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3287) · [Описание LMX: archives_zstd.lmx:160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-160)


<a id="method-capi_1f25ccb11bc703ff"></a>
## `ZSTD_decompressBound`

`src` должен указывать на начало серии ZSTD закодированных и/или пропускаемых frame. `srcSize` должен быть размером _exact_ этой серии (т. е. на `src + srcSize` должна быть граница frame).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `ulonglong`.

```c
ZSTDLIB_STATIC_API unsigned long long ZSTD_decompressBound ( const void * src , size_t srcSize )
```

**Результат:** : - верхняя граница распакованного размера всех данных во всех последовательных frame.
- если произошла ошибка: ZSTD_CONTENTSIZE_ERROR

note 1 : ошибка может возникнуть, если `src` содержит недопустимый или неправильно отформатированный frame или граница превышает наибольшее возвращаемое значение, ZSTD_CONTENTSIZE_ERROR - 1.
note 2 : верхняя граница является точной, когда field распакованного размера доступно в каждом закодированном ZSTD frame `src`.
Если этот точный размер представим, `ZSTD_findDecompressedSize` и `ZSTD_decompressBound` возвращают одно и то же значение.
примечание 3: если field размера в распакованном виде недоступно, верхняя граница для этого frame рассчитывается по формуле:
верхняя граница = # блоков * мин(128 KB, Window_Size)

**Форма вызова [`ZSTD_decompressBound`](../archive.lm2#L14585):**

```lm2
archive\zstd\decompressBound(input_src input_srcSize)
```

**Реализация C:** [zstd.c:43957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43957)

Источник: [zstd.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1578) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569) · [zstd.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1592) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1592 (zstd: ZSTD_decompressBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1592) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569)


<a id="method-capi_9c211fad7df28e49"></a>
## `ZSTD_decompressContinue`

Декодируйте следующую часть frame, инициализированного с помощью ZSTD_decompressBegin() или одного из его вариантов использования словаря. Эта function не инициализирует декодер. После завершения frame или сброса сеанса снова инициализируйте декодер, прежде чем вызывать эту function для нового frame.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Должен точно совпадать с ожидаемым числом bytes (см. ZSTD_nextSrcSizeToDecompress()). |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressContinue ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_decompressContinue`](../archive.lm2#L15505):**

```lm2
archive\zstd\decompressContinue(input_dctx input_dst input_dstCapacity input_src input_srcSize)
```

**Реализация C:** [zstd.c:44447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44447)

Источник: [zstd.h:3212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3212) · [Адаптер LMX: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15489) · [zstd.h:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3218) · [Адаптер LMX: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15489) · [zstd.c:44444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44444)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3218 (zstd: ZSTD_decompressContinue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3218) · [Адаптер LMX: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15489)


<a id="method-capi_bfaccc708e5dbecf"></a>
## `ZSTD_decompressDCtx`

То же, что и ZSTD_decompress(), требует выделенного ZSTD_DCtx. Совместим с липкими parameter (см. ниже). Сначала сбрасывается сеанс потоковой передачи @dctx, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). См. ZSTD_DCtx_refPrefix(), чтобы узнать о влиянии на ссылочный префикс.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompressDCtx ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_decompressDCtx`](../archive.lm2#L15517):**

```lm2
archive\zstd\decompressDCtx(input_dctx input_dst input_dstCapacity input_src input_srcSize)
```

**Реализация C:** [zstd.c:44358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44358)

Источник: [zstd.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-329) · [Адаптер LMX: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15489) · [zstd.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-337) · [Адаптер LMX: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:337 (zstd: ZSTD_decompressDCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-337) · [Адаптер LMX: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15489)


<a id="method-capi_679d14c1ce5224b2"></a>
## `ZSTD_decompressStream`

function потоковой декомпрессии.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Контекст или состояние потока распаковки Zstandard. † |
| `output` | `@ZSTD_outBuffer` | Описание выходного буфера: адрес, вместимость и позиция записи. † |
| `input` | `@ZSTD_inBuffer` | Описание входного буфера: адрес, размер и позиция потребления данных. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompressStream ( ZSTD_DStream * zds , ZSTD_outBuffer * output , ZSTD_inBuffer * input )
```

**Результат:** : 0, когда frame полностью декодирован и полностью сброшен, или error code, который можно проверить с помощью ZSTD_isError(), или любое другое значение > 0, что означает, что для завершения текущего frame необходимо выполнить некоторое декодирование или очистку.

Примечание. Если операция возвращается с error code, состояние @zds может остаться в неопределенном состоянии.
Это UB для вызова `ZSTD_decompressStream()` в таком состоянии.
Чтобы повторно использовать такое состояние, его необходимо сначала сбросить, что можно сделать явно (`ZSTD_DCtx_reset(zds, ZSTD_reset_session_only)`) или подразумевается для операций, запускающих новое задание распаковки (`ZSTD_initDStream()`, `ZSTD_decompressDCtx()`, `ZSTD_decompress_usingDict()`, `ZSTD_decompress_usingDDict()`).
). Одноразовые function также оставляют сеанс чистым:
потоковая передача может впоследствии начать новый frame без явного сброса.

**Фрагмент исходного примера:**

```c
         * reset the context when a frame is complete. Still, calling
         * ZSTD_DCtx_reset() can be useful to reset the context to a clean
         * state, for instance if the last decompression call returned an
         * error.
         */
        size_t const ret = ZSTD_decompressStream(dctx, &output , &input);
        CHECK_ZSTD(ret);
        fwrite_orDie(buffOut, output.pos, fout);
        lastRet = ret;
    }
}

if (isEmpty) {
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_decompressStream`](../archive.lm2#L15654):**

```lm2
archive\zstd\decompressStream(input_zds input_output input_input)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function потоковой декомпрессии.

Вызовите повторно, чтобы использовать весь ввод, обновляя его по мере необходимости. function обновит как входные, так и выходные field `pos`, раскрывая текущее состояние через эти field: - `input.pos < input.size`, остается некоторый ввод, и вызывающий абонент должен предоставить оставшийся ввод при следующем вызове. - `output.pos < output.size`, декодер очищает внутренний output buffer. - `output.pos == output.size`, несброшенные данные потенциально присутствуют во внутренних buffer, проверьте return value ZSTD_decompressStream(), если > 0, вызовите его снова, чтобы сбросить оставшиеся данные на вывод.

Примечание. Без дополнительного ввода объем сбрасываемых данных <= ZSTD_BLOCKSIZE_MAX.

</details>

**Реализация C:** [zstd.c:45293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45293)

Источник: [zstd.h:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-956) · [Адаптер LMX: archive.lm2:15633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15633) · [zstd.h:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-981) · [Адаптер LMX: archive.lm2:15633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15633) · [streaming_decompression.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=ru#line-56)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:981 (zstd: ZSTD_decompressStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-981) · [Адаптер LMX: archive.lm2:15633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15633)


<a id="method-capi_de82321fd284fd28"></a>
## `ZSTD_decompressStream_simpleArgs`

То же, что ZSTD_decompressStream(), но использует в качестве argument только целочисленные type. Это может быть полезно для связующих из динамических языков, у которых возникают проблемы с обработкой structure, содержащих pointer на memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `dstPos` | `@size_t` | Выходная позиция в байтах, обновляемая после записанных данных. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `srcPos` | `@size_t` | Входная позиция в байтах, обновляемая до позиции после использованных данных. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressStream_simpleArgs ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_decompressStream_simpleArgs`](../archive.lm2#L15589):**

```lm2
archive\zstd\decompressStream_simpleArgs(input_dctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos)
```

**Реализация C:** [zstd.c:45621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45621)

Источник: [zstd.h:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2679) · [Адаптер LMX: archive.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15570) · [zstd.h:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2685) · [Адаптер LMX: archive.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15570)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2685 (zstd: ZSTD_decompressStream_simpleArgs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2685) · [Адаптер LMX: archive.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15570)


<a id="method-capi_9300c14320bcd1df"></a>
## `ZSTD_decompress_usingDDict`

Распаковка с использованием переваренного словаря. Рекомендуется, когда один и тот же словарь используется несколько раз. Использует предоставленный DDict независимо от словарей, на которые есть ссылки в dctx. Сначала сбрасывается сеанс потоковой передачи @dctx, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `ddict` | `const: @ZSTD_DDict` | Подготовленный словарь распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_DDict * ddict )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
 * advanced API: ZSTD_DCtx_setParameter(), ZSTD_DCtx_refDDict(), and
 * ZSTD_decompressDCtx().
 */
ZSTD_DCtx* const dctx = ZSTD_createDCtx();
CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
size_t const dSize = ZSTD_decompress_usingDDict(dctx, rBuff, rSize, cBuff, cSize, ddict);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_decompress_usingDDict`](../archive.lm2#L15565):**

```lm2
archive\zstd\decompress_usingDDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_ddict)
```

**Реализация C:** [zstd.c:44851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44851)

Источник: [zstd.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1072) · [Адаптер LMX: archive.lm2:15547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15547) · [zstd.h:1078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1078) · [Адаптер LMX: archive.lm2:15547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15547) · [dictionary_decompression.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-64)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1078 (zstd: ZSTD_decompress_usingDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1078) · [Адаптер LMX: archive.lm2:15547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15547)


<a id="method-capi_b3552a02896e9e53"></a>
## `ZSTD_decompress_usingDict`

Распаковка с использованием известного словаря. Словарь должен быть идентичен тому, который использовался при сжатии. Примечание. Эта function загружает словарь, что приводит к значительной задержке запуска. Он предназначен для словаря, используемого только один раз. Примечание. При `dict == NULL || dictSize < 8` словарь не используется. Примечание. Сначала сеанс потоковой передачи @dctx сбрасывается, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_decompress_usingDict`](../archive.lm2#L15542):**

```lm2
archive\zstd\decompress_usingDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize)
```

**Реализация C:** [zstd.c:44330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44330)

Источник: [zstd.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1003) · [Адаптер LMX: archive.lm2:15522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15522) · [zstd.h:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1011) · [Адаптер LMX: archive.lm2:15522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15522)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1011 (zstd: ZSTD_decompress_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1011) · [Адаптер LMX: archive.lm2:15522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15522)


<a id="method-capi_e6c5d428dab7e149"></a>
## `ZSTD_decompressionMargin`

Zstd поддерживает декомпрессию на месте, при которой входной и output buffer перекрываются. В этом случае размер output buffer должен быть не менее (Margin + Output_Size) byte, а input buffer должен находиться в конце output buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Сжатый frame(ы) |
| `srcSize` | `size_t` | Размер сжатого frame(ов) |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressionMargin ( const void * src , size_t srcSize )
```

**Результат:** Запас декомпрессии или ошибка, которую можно проверить с помощью ZSTD_isError().

**Форма вызова [`ZSTD_decompressionMargin`](../archive.lm2#L14523):**

```lm2
archive\zstd\decompressionMargin(input_src input_srcSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

_______________________ output buffer ________________________
|                                                              |
|                                        ____ input buffer ____|
|                                       |                      |
v v v
|---------------------------------------|-----------|----------|
^ ^ ^
|___________________ Output_Size ___________________|_ Маржа _|

примечание: см. также ZSTD_DECOMPRESSION_MARGIN().
Примечание. Это применимо только к однопроходной декомпрессии с помощью ZSTD_decompress() или ZSTD_decompressDCtx().
Примечание. Эта function поддерживает многокадровый ввод.

</details>

Источник: [zstd.h:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1605) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512) · [zstd.h:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1628) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1628 (zstd: ZSTD_decompressionMargin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1628) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)


<a id="method-capi_dfaf2482220625de"></a>
## `ZSTD_defaultCLevel`

< уровень сжатия по умолчанию, указанный ZSTD_CLEVEL_DEFAULT, требует v1.5.0+

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
ZSTDLIB_API int ZSTD_defaultCLevel ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`ZSTD_defaultCLevel`](../archive.lm2#L16175):**

```lm2
archive\zstd\defaultCLevel()
```

**Реализация C:** [zstd.c:31933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31933)

Источник: [zstd.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-286) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:286 (zstd: ZSTD_defaultCLevel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-286) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)


<a id="method-capi_fe1d50c3f54854fe"></a>
## `ZSTD_endStream`

Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_end).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `output` | `@ZSTD_outBuffer` | Описание выходного буфера: адрес, вместимость и позиция записи. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_endStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_endStream`](../archive.lm2#L15301):**

```lm2
archive\zstd\endStream(input_zcs input_output)
```

**Реализация C:** [zstd.c:31777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31777)

Источник: [zstd.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-902) · [Адаптер LMX: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293) · [zstd.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-903) · [Адаптер LMX: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:903 (zstd: ZSTD_endStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-903) · [Адаптер LMX: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293)


<a id="method-capi_71d2b336e05d254d"></a>
## `ZSTD_estimateCCtxSize`

ZSTD_estimate*() : эти function позволяют оценить использование memory будущим {D,C}Ctx до его создания. Это полезно в сочетании с ZSTD_initStatic(), что позволяет использовать статический buffer для состояния ZSTD_CCtx*.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `maxCompressionLevel` | `int` | Наибольший уровень сжатия, который должен поддерживать оцениваемый контекст или поток. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize ( int maxCompressionLevel )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateCCtxSize`](../archive.lm2#L14400):**

```lm2
archive\zstd\estimateCCtxSize(input_maxCompressionLevel)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ZSTD_estimateCCtxSize() предоставит достаточно большой бюджет memory для сжатия данных любого размера с использованием однократного сжатия ZSTD_compressCCtx() или ZSTD_compress2(), связанного с любым уровнем сжатия до заданного максимального.
Оценка предполагает, что входные данные могут быть сколь угодно большими, что является худшим случаем.

Обратите внимание, что оценка размера специфична для однократного сжатия, она недействительна для потоковой передачи (см. ZSTD_estimateCStreamSize*()) и других потенциальных способов использования состояния ZSTD_CCtx*.

Когда srcSize может быть привязан к известному значению, а скорее к "small", это знание можно использовать для более точной оценки бюджета, поскольку состоянию ZSTD_CCtx* потребуется меньше memory для небольших входных данных.
Эту более точную оценку можно обеспечить, используя более сложные function ZSTD_estimateCCtxSize_usingCParams(), которые можно использовать в тандеме с ZSTD_getCParams(), и ZSTD_estimateCCtxSize_usingCCtxParams(), которые можно использовать в тандеме с ZSTD_CCtxParams_setParameter().
Оба могут использоваться для оценки memory с использованием пользовательских parameter сжатия и произвольных ограничений srcSize.

Примечание. Поддерживается только однопоточное сжатие.
ZSTD_estimateCCtxSize_usingCCtxParams() вернет error code, если ZSTD_c_nbWorkers >= 1.

</details>

**Реализация C:** [zstd.c:25407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25407)

Источник: [zstd.h:1826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1826) · [Адаптер LMX: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392) · [zstd.h:1853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1853) · [Адаптер LMX: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1853 (zstd: ZSTD_estimateCCtxSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1853) · [Адаптер LMX: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392)


<a id="method-capi_63daf399bfb00f0a"></a>
## `ZSTD_estimateCCtxSize_usingCCtxParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `const: @ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateCCtxSize_usingCCtxParams`](../archive.lm2#L16453):**

```lm2
archive\zstd\estimateCCtxSize_usingCCtxParams(input_params)
```

**Реализация C:** [zstd.c:25358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25358)

Источник: [zstd.h:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1855) · [Адаптер LMX: archive.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16448)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1855 (zstd: ZSTD_estimateCCtxSize_usingCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1855) · [Адаптер LMX: archive.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16448)


<a id="method-capi_d7d6a878e04b7eca"></a>
## `ZSTD_estimateCCtxSize_usingCParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cParams` | `ZSTD_compressionParameters` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCParams ( ZSTD_compressionParameters cParams )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateCCtxSize_usingCParams`](../archive.lm2#L14164):**

```lm2
archive\zstd\estimateCCtxSize_usingCParams(input_cParams)
```

**Реализация C:** [zstd.c:25377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25377)

Источник: [zstd.h:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1854) · [Адаптер LMX: archive.lm2:14159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14159)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1854 (zstd: ZSTD_estimateCCtxSize_usingCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1854) · [Адаптер LMX: archive.lm2:14159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14159)


<a id="method-capi_7b98909dc81e2d4a"></a>
## `ZSTD_estimateCDictSize`

ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() будет делать ставку на то, что размер src равен "small", а содержимое копируется, например ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() , что позволяет точно контролировать parameter сжатия, например ZSTD_createCDict_advanced(). Эти оценки возвращают error code, если dictSize слишком велик. Проверьте результат с помощью ZSTD_isError(). Примечание. Словари, созданные по ссылке (`ZSTD_dlm_byRef`), логически меньше.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize ( size_t dictSize , int compressionLevel )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateCDictSize`](../archive.lm2#L16156):**

```lm2
archive\zstd\estimateCDictSize(input_dictSize input_compressionLevel)
```

**Реализация C:** [zstd.c:29109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29109)

Источник: [zstd.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1884) · [Адаптер LMX: archive.lm2:16145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16145) · [zstd.h:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1891) · [Адаптер LMX: archive.lm2:16145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16145)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1891 (zstd: ZSTD_estimateCDictSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1891) · [Адаптер LMX: archive.lm2:16145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16145)


<a id="method-capi_5af7d6123f171e3b"></a>
## `ZSTD_estimateCDictSize_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |
| `cParams` | `ZSTD_compressionParameters` | Настройки сжатия Zstandard, передаваемые операции. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize_advanced ( size_t dictSize , ZSTD_compressionParameters cParams , ZSTD_dictLoadMethod_e dictLoadMethod )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateCDictSize_advanced`](../archive.lm2#L16127):**

```lm2
archive\zstd\estimateCDictSize_advanced(input_dictSize input_cParams input_dictLoadMethod)
```

**Реализация C:** [zstd.c:29096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29096)

Источник: [zstd.h:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1892) · [Адаптер LMX: archive.lm2:16117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16117)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1892 (zstd: ZSTD_estimateCDictSize_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1892) · [Адаптер LMX: archive.lm2:16117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16117)


<a id="method-capi_54b1dee9d87ca3d2"></a>
## `ZSTD_estimateCStreamSize`

ZSTD_estimateCStreamSize() предоставит достаточно большой бюджет memory для потокового сжатия с использованием любого уровня сжатия вплоть до указанного максимального. Он также будет считать размер src произвольным "large", что является наихудшим сценарием. Если известно, что srcSize всегда мал, ZSTD_estimateCStreamSize_usingCParams() может обеспечить более точную оценку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `maxCompressionLevel` | `int` | Наибольший уровень сжатия, который должен поддерживать оцениваемый контекст или поток. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize ( int maxCompressionLevel )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateCStreamSize`](../archive.lm2#L14409):**

```lm2
archive\zstd\estimateCStreamSize(input_maxCompressionLevel)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ZSTD_estimateCStreamSize() предоставит достаточно большой бюджет memory для потокового сжатия с использованием любого уровня сжатия вплоть до указанного максимального. Он также будет считать размер src произвольным "large", что является наихудшим сценарием. Если известно, что srcSize всегда мал, ZSTD_estimateCStreamSize_usingCParams() может обеспечить более точную оценку.

ZSTD_estimateCStreamSize_usingCParams() можно использовать в тандеме с ZSTD_getCParams() для создания cParams из compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams()  можно использовать в тандеме с ZSTD_CCtxParams_setParameter(). Поддерживается только однопоточное сжатие.

Эта function вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. Оценка размера CStream верна только для однопоточного сжатия.

ZSTD_estimateCStreamSize_usingCCtxParams() вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. function 2 : ZSTD_estimateCStreamSize*  в настоящее время несовместимы с производителем последовательностей на уровне блоков API. Оценки размера предполагают, что внешний производитель последовательности не зарегистрирован.

Бюджет memory ZSTD_DStream зависит от размера окна фрейма.
Эту информацию можно передать вручную, используя ZSTD_estimateDStreamSize, или вычесть из допустимого заголовка frame, используя ZSTD_estimateDStreamSize_fromFrame(); Любой frame, запрашивающий размер окна больше указанного максимального, будет отклонен.

Примечание: если потоковая передача инициализируется с помощью function ZSTD_init?Stream_usingDict(), будет создан внутренний ?Dict, дополнительный размер которого здесь не оценивается.
В этом случае общий размер можно получить, добавив ZSTD_estimate?DictSize.

</details>

**Реализация C:** [zstd.c:25466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25466)

Источник: [zstd.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1858) · [Адаптер LMX: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392) · [zstd.h:1878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1878) · [Адаптер LMX: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1878 (zstd: ZSTD_estimateCStreamSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1878) · [Адаптер LMX: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392)


<a id="method-capi_e17b59ec85ca081b"></a>
## `ZSTD_estimateCStreamSize_usingCCtxParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `const: @ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateCStreamSize_usingCCtxParams`](../archive.lm2#L16458):**

```lm2
archive\zstd\estimateCStreamSize_usingCCtxParams(input_params)
```

**Реализация C:** [zstd.c:25419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25419)

Источник: [zstd.h:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1880) · [Адаптер LMX: archive.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16448)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1880 (zstd: ZSTD_estimateCStreamSize_usingCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1880) · [Адаптер LMX: archive.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16448)


<a id="method-capi_af004c4456b31fea"></a>
## `ZSTD_estimateCStreamSize_usingCParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cParams` | `ZSTD_compressionParameters` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCParams ( ZSTD_compressionParameters cParams )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateCStreamSize_usingCParams`](../archive.lm2#L14169):**

```lm2
archive\zstd\estimateCStreamSize_usingCParams(input_cParams)
```

**Реализация C:** [zstd.c:25443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25443)

Источник: [zstd.h:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1879) · [Адаптер LMX: archive.lm2:14159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14159)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1879 (zstd: ZSTD_estimateCStreamSize_usingCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1879) · [Адаптер LMX: archive.lm2:14159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14159)


<a id="method-capi_4593046add561c9c"></a>
## `ZSTD_estimateDCtxSize`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDCtxSize ( void )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateDCtxSize`](../archive.lm2#L16276):**

```lm2
archive\zstd\estimateDCtxSize()
```

**Реализация C:** [zstd.c:43353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43353)

Источник: [zstd.h:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1856) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1856 (zstd: ZSTD_estimateDCtxSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1856) · [Адаптер LMX: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)


<a id="method-capi_e774c65661fac9f3"></a>
## `ZSTD_estimateDDictSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDDictSize ( size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateDDictSize`](../archive.lm2#L16140):**

```lm2
archive\zstd\estimateDDictSize(input_dictSize input_dictLoadMethod)
```

**Реализация C:** [zstd.c:43030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43030)

Источник: [zstd.h:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1893) · [Адаптер LMX: archive.lm2:16132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16132)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1893 (zstd: ZSTD_estimateDDictSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1893) · [Адаптер LMX: archive.lm2:16132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16132)


<a id="method-capi_b12d9dc9727f1800"></a>
## `ZSTD_estimateDStreamSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `maxWindowSize` | `size_t` | Максимальный размер окна истории распаковки в байтах. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize ( size_t maxWindowSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateDStreamSize`](../archive.lm2#L16570):**

```lm2
archive\zstd\estimateDStreamSize(input_maxWindowSize)
```

**Реализация C:** [zstd.c:45200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45200)

Источник: [zstd.h:1881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1881) · [Адаптер LMX: archive.lm2:16565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16565)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1881 (zstd: ZSTD_estimateDStreamSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1881) · [Адаптер LMX: archive.lm2:16565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16565)


<a id="method-capi_a522d9c627454efb"></a>
## `ZSTD_estimateDStreamSize_fromFrame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Байты закодированного кадра для анализа заголовка или пропускаемого содержимого. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize_fromFrame ( const void * src , size_t srcSize )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_estimateDStreamSize_fromFrame`](../archive.lm2#L14529):**

```lm2
archive\zstd\estimateDStreamSize_fromFrame(input_src input_srcSize)
```

**Реализация C:** [zstd.c:45208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45208)

Источник: [zstd.h:1882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1882) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1882 (zstd: ZSTD_estimateDStreamSize_fromFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1882) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)


<a id="method-capi_b20cfa599edf96bd"></a>
## `ZSTD_findDecompressedSize`

`src` должен указывать на начало серии ZSTD закодированных и/или пропускаемых frame. `srcSize` должен быть размером _exact_ этой серии (т. е. на `src + srcSize` должна быть граница frame).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `ulonglong`.

```c
ZSTDLIB_STATIC_API unsigned long long ZSTD_findDecompressedSize ( const void * src , size_t srcSize )
```

**Результат:** : - распакованный размер всех данных во всех последовательных frame
- если размер распаковки не может быть определен: ZSTD_CONTENTSIZE_UNKNOWN
- если произошла ошибка: ZSTD_CONTENTSIZE_ERROR

примечание 1: размер распакованного файла — это необязательное field, которое может отсутствовать, особенно в потоковом режиме. При `return==ZSTD_CONTENTSIZE_UNKNOWN` данные для распаковки могут быть любого размера. В этом случае необходимо использовать потоковый режим для распаковки данных.
note 2 : распакованный размер всегда присутствует, когда сжатие выполняется с помощью ZSTD_compress().

Примечание 3 : распакованный размер может быть очень большим (значение 64 в bit), потенциально больше, чем то, что локальная система может обработать как один сегмент memory. В этом случае необходимо использовать потоковый режим для распаковки данных.
примечание 4: Если источник ненадежен, размер распакованного файла может быть неправильным или намеренно измененным. Всегда следите за тем, чтобы результат соответствовал разрешенным ограничениям приложения.

Каждое приложение может устанавливать свои собственные ограничения. Примечание. 5 : ZSTD_findDecompressedSize  обрабатывает несколько frame, поэтому он должен пройти через вход, чтобы прочитать каждый содержащийся заголовок frame. Это быстро, поскольку большая часть данных пропускается, однако это означает, что все данные frame должны присутствовать и действительны.

**Форма вызова [`ZSTD_findDecompressedSize`](../archive.lm2#L14605):**

```lm2
archive\zstd\findDecompressedSize(input_src input_srcSize)
```

**Реализация C:** [zstd.c:43786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43786)

Источник: [zstd.h:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1555) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569) · [zstd.h:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1576) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1576 (zstd: ZSTD_findDecompressedSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1576) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569)


<a id="method-capi_aa79a7c76921c349"></a>
## `ZSTD_findFrameCompressedSize`

Требуется v1.4.0+ `src`  должен указывать на начало frame ZSTD или frame с возможностью пропуска. `srcSize` должен быть >= первого размера frame

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_findFrameCompressedSize ( const void * src , size_t srcSize )
```

**Результат:** : сжатый размер первого frame, начиная с `src`, подходящий для передачи от `srcSize` до `ZSTD_decompress` или аналогичного, или error code, если введенные данные недействительны. Примечание 1: этот method называется _find*(), потому что недостаточно прочитать заголовок, возможно, ему придется сканировать содержимое frame, чтобы достичь его конца.
Примечание 2: этот method также работает с пропускаемыми frame. В этом случае он возвращает размер всего пропускаемого frame, который всегда равен размеру его содержимого + 8 byte для заголовков.

**Форма вызова [`ZSTD_findFrameCompressedSize`](../archive.lm2#L14542):**

```lm2
archive\zstd\findFrameCompressedSize(input_src input_srcSize)
```

<a id="worked-capi_aa79a7c76921c349"></a>
**Пример на LMX · `ZSTD_findFrameCompressedSize`**

Сверим ответ `findFrameCompressedSize` с контрольным значением `expected` того же типа.

```lm2
size_t: observed := archive\zstd\findFrameCompressedSize(src srcSize)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [zstd.c:43946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43946)

Источник: [zstd.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-216) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512) · [zstd.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-227) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:227 (zstd: ZSTD_findFrameCompressedSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-227) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)


<a id="method-capi_0edae9e26573f9c2"></a>
## `ZSTD_flushStream`

Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_flush).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `output` | `@ZSTD_outBuffer` | Описание выходного буфера: адрес, вместимость и позиция записи. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_flushStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_flushStream`](../archive.lm2#L15308):**

```lm2
archive\zstd\flushStream(input_zcs input_output)
```

**Реализация C:** [zstd.c:31770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31770)

Источник: [zstd.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-900) · [Адаптер LMX: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293) · [zstd.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-901) · [Адаптер LMX: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:901 (zstd: ZSTD_flushStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-901) · [Адаптер LMX: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293)


<a id="method-capi_d0600b77263e088d"></a>
## `ZSTD_frameHeaderSize`

srcSize должен быть достаточно большим, то есть >= ZSTD_FRAMEHEADERSIZE_PREFIX.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Байты закодированного кадра для анализа заголовка или пропускаемого содержимого. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_frameHeaderSize ( const void * src , size_t srcSize )
```

**Результат:** : размер заголовка frame или error code (если srcSize слишком мал)

**Форма вызова [`ZSTD_frameHeaderSize`](../archive.lm2#L14550):**

```lm2
archive\zstd\frameHeaderSize(input_src input_srcSize)
```

<a id="worked-capi_d0600b77263e088d"></a>
**Пример на LMX · `ZSTD_frameHeaderSize`**

Перед разбором первого блока кадра Zstandard найдём смещение сразу за заголовком.

```lm2
size_t: headerBytes := archive\zstd\frameHeaderSize(source sourceBytes)
uint: failed := archive\zstd\isError(headerBytes)
if: failed = 0
    size_t: firstBlockOffset := headerBytes
```

Смещение отсчитывается от начала кадра. Если передано слишком мало байтов, функция вернёт код ошибки, который нельзя использовать как смещение.

**Реализация C:** [zstd.c:43578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43578)

Источник: [zstd.h:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1594) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512) · [zstd.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1598) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1598 (zstd: ZSTD_frameHeaderSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1598) · [Адаптер LMX: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)


<a id="method-capi_e3f5c3c6e141fcc6"></a>
## `ZSTD_freeCCtx`

совместим с pointer NULL

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCCtx ( ZSTD_CCtx * cctx )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
    saveFile_orDie(oname, cBuff, cSize);

    /* success */
    printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

    ZSTD_freeCCtx(cctx);   /* never fails */
    free(fBuff);
    free(cBuff);
}


static char* createOutFilename_orDie(const char* filename)
{
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_freeCCtx`](../archive.lm2#L16296):**

```lm2
archive\zstd\freeCCtx(input_cctx)
```

**Реализация C:** [zstd.c:23756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23756)

Источник: [zstd.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-304) · [Адаптер LMX: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290) · [dictionary_compression.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=ru#line-63)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:304 (zstd: ZSTD_freeCCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-304) · [Адаптер LMX: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290)


<a id="method-capi_a988b594bb4a21c9"></a>
## `ZSTD_freeCCtxParams`

принять pointer NULL

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Настройки сжатия Zstandard, передаваемые операции. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_freeCCtxParams ( ZSTD_CCtx_params * params )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_freeCCtxParams`](../archive.lm2#L16324):**

```lm2
archive\zstd\freeCCtxParams(input_params)
```

**Реализация C:** [zstd.c:23929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23929)

Источник: [zstd.h:2455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2455) · [Адаптер LMX: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16312)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2455 (zstd: ZSTD_freeCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2455) · [Адаптер LMX: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16312)


<a id="method-capi_b8f26b19fb621e5a"></a>
## `ZSTD_freeCDict`

function освобождает memory, выделенную ZSTD_createCDict(). Если передается pointer NULL, никакая операция не выполняется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `CDict` | `@ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCDict ( ZSTD_CDict * CDict )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
        char* const outFilename = createOutFilename_orDie(inFilename);
        compress(inFilename, outFilename, dictPtr);
        free(outFilename);
    }

    ZSTD_freeCDict(dictPtr);
    printf("All %u files compressed. \n", argc-2);
    return 0;
}
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_freeCDict`](../archive.lm2#L16335):**

```lm2
archive\zstd\freeCDict(input_CDict)
```

**Реализация C:** [zstd.c:29329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29329)

Источник: [zstd.h:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1037) · [Адаптер LMX: archive.lm2:16329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16329) · [zstd.h:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1040) · [Адаптер LMX: archive.lm2:16329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16329) · [dictionary_compression.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=ru#line-104)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1040 (zstd: ZSTD_freeCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1040) · [Адаптер LMX: archive.lm2:16329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16329)


<a id="method-capi_e48f3c63ea7fe5c7"></a>
## `ZSTD_freeCStream`

принять pointer NULL

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCStream ( ZSTD_CStream * zcs )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_freeCStream`](../archive.lm2#L16346):**

```lm2
archive\zstd\freeCStream(input_zcs)
```

**Реализация C:** [zstd.c:29535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29535)

Источник: [zstd.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-810) · [Адаптер LMX: archive.lm2:16340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:810 (zstd: ZSTD_freeCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-810) · [Адаптер LMX: archive.lm2:16340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16340)


<a id="method-capi_9519bc16376e96aa"></a>
## `ZSTD_freeDCtx`

принять pointer NULL

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDCtx ( ZSTD_DCtx * dctx )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
    CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

    /* success */
    printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

    ZSTD_freeDCtx(dctx);
    free(rBuff);
    free(cBuff);
}


int main(int argc, const char** argv)
{
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_freeDCtx`](../archive.lm2#L16375):**

```lm2
archive\zstd\freeDCtx(input_dctx)
```

**Реализация C:** [zstd.c:43476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43476)

Источник: [zstd.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-327) · [Адаптер LMX: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360) · [dictionary_decompression.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-72)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:327 (zstd: ZSTD_freeDCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-327) · [Адаптер LMX: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360)


<a id="method-capi_8194a25f0ec8d847"></a>
## `ZSTD_freeDDict`

function освобождает memory, выделенную с помощью ZSTD_createDDict(). Если передается pointer NULL, никакая операция не выполняется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ddict` | `@ZSTD_DDict` | Подготовленный словарь распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDDict ( ZSTD_DDict * ddict )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
    ZSTD_DDict* const dictPtr = createDict_orDie(dictName);

    int u;
    for (u=1; u<argc-1; u++) decompress(argv[u], dictPtr);

    ZSTD_freeDDict(dictPtr);
    printf("All %u files correctly decoded (in memory) \n", argc-2);
    return 0;
}
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_freeDDict`](../archive.lm2#L16391):**

```lm2
archive\zstd\freeDDict(input_ddict)
```

**Реализация C:** [zstd.c:43017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43017)

Источник: [zstd.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1067) · [Адаптер LMX: archive.lm2:16385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16385) · [zstd.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1070) · [Адаптер LMX: archive.lm2:16385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16385) · [dictionary_decompression.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-96)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1070 (zstd: ZSTD_freeDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1070) · [Адаптер LMX: archive.lm2:16385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16385)


<a id="method-capi_529d7b119ee8f933"></a>
## `ZSTD_freeDStream`

принять pointer NULL

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Контекст или состояние потока распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDStream ( ZSTD_DStream * zds )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_freeDStream`](../archive.lm2#L16402):**

```lm2
archive\zstd\freeDStream(input_zds)
```

**Реализация C:** [zstd.c:44883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44883)

Источник: [zstd.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-942) · [Адаптер LMX: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:942 (zstd: ZSTD_freeDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-942) · [Адаптер LMX: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396)


<a id="method-capi_b625862812a3c2ab"></a>
## `ZSTD_freeThreadPool`

принять pointer NULL

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@ZSTD_threadPool` | Пул рабочих потоков, совместно используемый контекстами сжатия. † |

```c
ZSTDLIB_STATIC_API void ZSTD_freeThreadPool ( ZSTD_threadPool * pool )
```

**Нативный результат:** `void`.

**Форма вызова [`ZSTD_freeThreadPool`](../archive.lm2#L16419):**

```lm2
archive\zstd\freeThreadPool(input_pool)
```

**Реализация C:** [zstd.c:8018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-8018)

Источник: [zstd.h:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1984) · [Адаптер LMX: archive.lm2:16414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16414)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1984 (zstd: ZSTD_freeThreadPool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1984) · [Адаптер LMX: archive.lm2:16414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16414)


<a id="method-capi_90803b6c8419d2ee"></a>
## `ZSTD_generateSequences`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zc` | `@ZSTD_CCtx` | Compression context для ZSTD_compress2(). Установите на нём необходимые параметры compression. |
| `outSeqs` | `@ZSTD_Sequence` | Выходной buffer sequences размером `outSeqsSize` |
| `outSeqsCapacity` | `size_t` | Размер выходного buffer sequences. ZSTD_sequenceBound(srcSize) задаёт верхнюю границу числа sequences, которые могут быть созданы. |
| `src` | `const: @` | Source buffer размером `srcSize.`, из которого создаются sequences. |
| `srcSize` | `size_t` | Размер source buffer. |

```c
ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) ZSTDLIB_STATIC_API size_t ZSTD_generateSequences ( ZSTD_CCtx * zc , ZSTD_Sequence * outSeqs , size_t outSeqsCapacity , const void * src , size_t srcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) size_t`.

**Форма вызова `ZSTD_generateSequences`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:27050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-27050)

Источник: [zstd.h:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1695) · [Описание LMX: archives_zstd.lmx:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-196) · [zstd.c:6089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-6089) · [zstd.c:6090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-6090) · [zstd.c:6093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-6093) · [zstd.c:6094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-6094) · [zstd.c:6087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-6087)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1695 (zstd: ZSTD_generateSequences)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1695) · [Описание LMX: archives_zstd.lmx:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-196)


<a id="method-capi_6d220f0cceac8118"></a>
## `ZSTD_getBlockSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_getBlockSize ( const ZSTD_CCtx * cctx )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Форма вызова `ZSTD_getBlockSize`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:28410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28410)

Источник: [zstd.h:3283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3283) · [Описание LMX: archives_zstd.lmx:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3283 (zstd: ZSTD_getBlockSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3283) · [Описание LMX: archives_zstd.lmx:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-197)


<a id="method-capi_a3addaaba370fde2"></a>
## `ZSTD_getCParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |
| `estimatedSrcSize` | `ulonglong` | Оценка длины несжатого входа для выбора параметров сжатия. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |

**Тип результата LMX:** `ZSTD_compressionParameters`.

```c
ZSTDLIB_STATIC_API ZSTD_compressionParameters ZSTD_getCParams ( int compressionLevel , unsigned long long estimatedSrcSize , size_t dictSize )
```

**Результат:** structure ZSTD_compressionParameters для выбранного уровня сжатия и расчетное значение srcSize.
`estimatedSrcSize`  не являются обязательными, выберите 0, если неизвестно.

**Форма вызова [`ZSTD_getCParams`](../archive.lm2#L14726):**

```lm2
archive\zstd\getCParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
```

**Реализация C:** [zstd.c:32045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32045)

Источник: [zstd.h:2017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2017) · [Адаптер LMX: archive.lm2:14714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14714) · [zstd.h:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2020) · [Адаптер LMX: archive.lm2:14714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14714)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2020 (zstd: ZSTD_getCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2020) · [Адаптер LMX: archive.lm2:14714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14714)


<a id="method-capi_a30eb585b0e111be"></a>
## `ZSTD_getDecompressedSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

```c
ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) ZSTDLIB_API unsigned long long ZSTD_getDecompressedSize ( const void * src , size_t srcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) unsigned long long`.

**Форма вызова `ZSTD_getDecompressedSize`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:43833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43833)

Источник: [zstd.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-214) · [Описание LMX: archives_zstd.lmx:199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-199)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:214 (zstd: ZSTD_getDecompressedSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-214) · [Описание LMX: archives_zstd.lmx:199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-199)


<a id="method-capi_1a6f075cf11d4ffb"></a>
## `ZSTD_getDictID_fromCDict`

Требуется версия 1.5.0+. Предоставляет dictID словаря, загруженного в `cdict`. Если @return == 0, словарь не соответствует спецификации Zstandard или пуст. Несовместимые словари по-прежнему можно загружать, но как словари только по содержанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |

**Тип результата LMX:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromCDict ( const ZSTD_CDict * cdict )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`ZSTD_getDictID_fromCDict`](../archive.lm2#L16480):**

```lm2
archive\zstd\getDictID_fromCDict(input_cdict)
```

**Реализация C:** [zstd.c:29406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29406)

Источник: [zstd.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1094) · [Адаптер LMX: archive.lm2:16472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16472) · [zstd.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1098) · [Адаптер LMX: archive.lm2:16472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16472)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1098 (zstd: ZSTD_getDictID_fromCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1098) · [Адаптер LMX: archive.lm2:16472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16472)


<a id="method-capi_6ae584679becb71d"></a>
## `ZSTD_getDictID_fromDDict`

Требуется версия 1.4.0+. Предоставляет dictID словаря, загруженного в `ddict`. Если @return == 0, словарь не соответствует спецификации Zstandard или пуст. Несовместимые словари по-прежнему можно загружать, но как словари только по содержанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ddict` | `const: @ZSTD_DDict` | Подготовленный словарь распаковки Zstandard. † |

**Тип результата LMX:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDDict ( const ZSTD_DDict * ddict )
```

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
/* Check that the dictionary ID matches.
 * If a non-zstd dictionary is used, then both will be zero.
 * By default zstd always writes the dictionary ID into the frame.
 * Zstd will check if there is a dictionary ID mismatch as well.
 */
unsigned const expectedDictID = ZSTD_getDictID_fromDDict(ddict);
unsigned const actualDictID = ZSTD_getDictID_fromFrame(cBuff, cSize);
CHECK(actualDictID == expectedDictID,
      "DictID mismatch: expected %u got %u",
      expectedDictID,
      actualDictID);

/* Decompress using the dictionary.
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_getDictID_fromDDict`](../archive.lm2#L16522):**

```lm2
archive\zstd\getDictID_fromDDict(input_ddict)
```

**Реализация C:** [zstd.c:43048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43048)

Источник: [zstd.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1100) · [Адаптер LMX: archive.lm2:16514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16514) · [zstd.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1104) · [Адаптер LMX: archive.lm2:16514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16514) · [dictionary_decompression.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-50)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1104 (zstd: ZSTD_getDictID_fromDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1104) · [Адаптер LMX: archive.lm2:16514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16514)


<a id="method-capi_041813f41e26ad9d"></a>
## `ZSTD_getDictID_fromDict`

Требуется версия 1.4.0+. Предоставляет dictID, хранящийся в словаре. если @return == 0, словарь не соответствует спецификации Zstandard. Его по-прежнему можно загрузить, но как словарь только для содержимого.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

**Тип результата LMX:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDict ( const void * dict , size_t dictSize )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`ZSTD_getDictID_fromDict`](../archive.lm2#L14508):**

```lm2
archive\zstd\getDictID_fromDict(input_dict input_dictSize)
```

**Реализация C:** [zstd.c:44819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44819)

Источник: [zstd.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1088) · [Адаптер LMX: archive.lm2:14499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14499) · [zstd.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1092) · [Адаптер LMX: archive.lm2:14499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14499)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1092 (zstd: ZSTD_getDictID_fromDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1092) · [Адаптер LMX: archive.lm2:14499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14499)


<a id="method-capi_c5e192fbf915632c"></a>
## `ZSTD_getDictID_fromFrame`

Требуется версия 1.4.0+. Предоставляет dictID, необходимый для распаковки frame, хранящегося в `src`. Если @return == 0, dictID не может быть декодирован.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Байты закодированного кадра для анализа заголовка или пропускаемого содержимого. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromFrame ( const void * src , size_t srcSize )
```

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
 * If a non-zstd dictionary is used, then both will be zero.
 * By default zstd always writes the dictionary ID into the frame.
 * Zstd will check if there is a dictionary ID mismatch as well.
 */
unsigned const expectedDictID = ZSTD_getDictID_fromDDict(ddict);
unsigned const actualDictID = ZSTD_getDictID_fromFrame(cBuff, cSize);
CHECK(actualDictID == expectedDictID,
      "DictID mismatch: expected %u got %u",
      expectedDictID,
      actualDictID);

/* Decompress using the dictionary.
 * If you need to control the decompression parameters, then use the
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_getDictID_fromFrame`](../archive.lm2#L14565):**

```lm2
archive\zstd\getDictID_fromFrame(input_src input_srcSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется версия 1.4.0+. Предоставляет dictID, необходимый для распаковки frame, хранящегося в `src`. Если @return == 0, dictID не может быть декодирован.

Это может произойти по одной из следующих причин: - Для декодирования frame не требуется словарь (наиболее распространенный случай). - Рама была построена без намеренного удаления dictID. Какой бы словарь ни был необходим, это скрытая часть информации. Примечание.

Этот вариант использования также имеет место при использовании несовместимого словаря. - `srcSize` слишком мал, и в результате заголовок frame не удалось декодировать (возможно только при `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`). - Это не фрейм Zstandard. При определении точной причины сбоя можно использовать ZSTD_getFrameHeader(), который предоставит более точный error code.

</details>

**Реализация C:** [zstd.c:44839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44839)

Источник: [zstd.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1106) · [Адаптер LMX: archive.lm2:14554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14554) · [zstd.h:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1116) · [Адаптер LMX: archive.lm2:14554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14554) · [dictionary_decompression.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-51)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1116 (zstd: ZSTD_getDictID_fromFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1116) · [Адаптер LMX: archive.lm2:14554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14554)


<a id="method-capi_76814638b8f45501"></a>
## `ZSTD_getErrorCode`

преобразовать результат в error code, который можно сравнить со списком перечисления ошибок

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `functionResult` | `size_t` | Результат операции библиотеки, который может кодировать ошибку вместо успешного размера. † |

**Тип результата LMX:** `ZSTD_ErrorCode`.

```c
ZSTDLIB_API ZSTD_ErrorCode ZSTD_getErrorCode ( size_t functionResult )
```

**Нативный результат:** `ZSTD_ErrorCode`.

**Форма вызова [`ZSTD_getErrorCode`](../archive.lm2#L16561):**

```lm2
archive\zstd\getErrorCode(input_functionResult)
```

**Реализация C:** [zstd.c:16061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16061)

Источник: [zstd.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-282) · [Адаптер LMX: archive.lm2:16555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16555)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:282 (zstd: ZSTD_getErrorCode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-282) · [Адаптер LMX: archive.lm2:16555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16555)


<a id="method-capi_44bbfeb8d8ce01cb"></a>
## `ZSTD_getErrorName`

< предоставляет читаемую string из результата function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `size_t` | Результат операции библиотеки, который может кодировать ошибку вместо успешного размера. † |

**Тип результата LMX:** `const: @char`.

```c
ZSTDLIB_API const char * ZSTD_getErrorName ( size_t result )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ZSTD_getErrorName`](../archive.lm2#L16589):**

```lm2
archive\zstd\getErrorName(input_result)
```

**Реализация C:** [zstd.c:16057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16057)

Источник: [zstd.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-283) · [Адаптер LMX: archive.lm2:16583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:283 (zstd: ZSTD_getErrorName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-283) · [Адаптер LMX: archive.lm2:16583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16583)


<a id="method-capi_58f634ae736cf2c3"></a>
## `ZSTD_getErrorString`

< То же, что ZSTD_getErrorName, но с использованием argument перечисления `ZSTD_ErrorCode`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `ZSTD_ErrorCode` | Значение ZSTD_ErrorCode для преобразования в диагностический текст. † |

**Тип результата LMX:** `const: @char`.

```c
ZSTDERRORLIB_API const char * ZSTD_getErrorString ( ZSTD_ErrorCode code )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ZSTD_getErrorString`](../archive.lm2#L14068):**

```lm2
archive\zstd\getErrorString(input_code)
```

**Реализация C:** [zstd.c:16065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16065)

Источник: [zstd_errors.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd_errors.h&lang=ru#line-100) · [Адаптер LMX: archive.lm2:14062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14062)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd_errors.h:100 (zstd: ZSTD_getErrorString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd_errors.h&lang=ru#line-100) · [Адаптер LMX: archive.lm2:14062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14062)


<a id="method-capi_13af5c9a3b508a69"></a>
## `ZSTD_getFrameContentSize`

Возвращает размер распакованного содержимого, хранящегося в заголовке frame ZSTD.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | pointer на начало frame, закодированного ZSTD. |
| `srcSize` | `size_t` | Размер buffer, на который указывает `src.`. Он должен быть не меньше заголовка frame. Достаточно любого значения, большего или равного `ZSTD_frameHeaderSize_max`. |

**Тип результата LMX:** `ulonglong`.

```c
ZSTDLIB_API unsigned long long ZSTD_getFrameContentSize ( const void * src , size_t srcSize )
```

**Результат:** Распакованный размер в byte, если значение доступно в заголовке frame.
ZSTD_CONTENTSIZE_UNKNOWN frame не кодирует распакованный размер (типичный для потоковой передачи).
ZSTD_CONTENTSIZE_ERROR Произошла ошибка (например, неверный магический номер, `srcSize` слишком мал).

**Фрагмент исходного примера:**

```c
 * that it is always present. By default, zstd will write the content size
 * in the header when it is known. If you can't guarantee that the frame
 * content size is always written into the header, either use streaming
 * decompression, or ZSTD_decompressBound().
 */
unsigned long long const rSize = ZSTD_getFrameContentSize(cBuff, cSize);
CHECK(rSize != ZSTD_CONTENTSIZE_ERROR, "%s: not compressed by zstd!", fname);
CHECK(rSize != ZSTD_CONTENTSIZE_UNKNOWN, "%s: original size unknown!", fname);

void* const rBuff = malloc_orDie((size_t)rSize);

/* Decompress.
 * If you are doing many decompressions, you may want to reuse the context
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_getFrameContentSize`](../archive.lm2#L14616):**

```lm2
archive\zstd\getFrameContentSize(input_src input_srcSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

начиная с: v1.3.0

примечание: return value несовместимо с `ZSTD_isError()`. Примечание. return value 0 обозначает действительный, но пустой frame. frame с возможностью пропуска также сообщают 0. Примечание. field размера в распакованном виде является необязательным.

Когда он отсутствует (function возвращает `ZSTD_CONTENTSIZE_UNKNOWN`), вызывающая сторона должна полагаться на потоковую распаковку или верхнюю границу, специфичную для приложения. Для `ZSTD_decompress()` требуется только верхняя граница, поэтому приложения могут применять свои собственные ограничения на блоки (например, 16 KB).
примечание: распакованный размер гарантированно присутствует, когда сжатие выполнялось с помощью однопроходных API, таких как `ZSTD_compress()`, `ZSTD_compressCCtx()`, `ZSTD_compress_usingDict()`,  или `ZSTD_compress_usingCDict()`. Примечание.

Размер распакованного файла представляет собой битовое значение 64 и может превышать адресное пространство системы. Используйте потоковую декомпрессию, когда значение слишком велико для материализации в непрерывной memory.
предупреждение: при обработке ненадежных входных данных проверяйте возвращаемый размер на соответствие ограничениям приложения; злоумышленники могут подделать сколь угодно большую сумму.
примечание: эта function заменяет `ZSTD_getDecompressedSize()`.

</details>

**Реализация C:** [zstd.c:43712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43712)

Источник: [zstd.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-179) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569) · [zstd.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-205) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569) · [simple_decompression.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_decompression.c&lang=ru#line-26)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:205 (zstd: ZSTD_getFrameContentSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-205) · [Адаптер LMX: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14569)

<a id="scenario-zstd-frame-size"></a>
**Прочитать размер данных из кадра Zstandard**

Сожмём 512 байтов, сохранив размер исходных данных в кадре. Перед распаковкой прочитаем его из заголовка.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/archive.lm2"
include: "../bindings/extensions/zstd.lm2"

ZstdFrameSize:
    return: int
    run:
        [512]uchar: input
        [600]uchar: packed
        [512]uchar: restored
        size_t: i := 0
        while: i < 512
            input[i] := i % 17
            i += 1
        size_t: count := archive\zstd\compress(@packed[0] 600 @input[0] 512 3)
        if: archive\isError(count) != 0
            return: 1
        if: archive\getFrameContentSize(@packed[0] count) != 512
            return: 1
        if: archive\getFrameContentSize(@packed[0] 3) != ZstdNative\ZSTD_CONTENTSIZE_ERROR()
            return: 1
        size_t: decoded := archive\decompress(@restored[0] 512 @packed[0] count)
        if: archive\isError(decoded) != 0 || decoded != 512
            return: 1
        if: Standard\memcmp(@input[0] @restored[0] 512) != 0
            return: 1
        Standard\puts("zstd-frame-size: ok")
        return: 0
```

Заголовок сообщает 512 байтов, а распакованный блок совпадает с исходным. Незавершённый заголовок распознаётся как ошибка, а не как нулевой размер.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-frame-size.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-frame-size.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_a271e91beaeb99ec"></a>
## `ZSTD_getFrameHeader`

Требуется v1.6.0+ для декодирования заголовка frame в `zfhPtr` или требуется более крупный `srcSize`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zfhPtr` | `@ZSTD_FrameHeader` | Принимает свойства кадра: размер содержимого, размер окна, идентификатор словаря и флаг контрольной суммы. † |
| `src` | `const: @` | Байты закодированного кадра для анализа заголовка или пропускаемого содержимого. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_getFrameHeader ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize )
```

**Результат:** : 0 => заголовок заполнен, `zfhPtr` заполнен правильно,
>0 => `srcSize`  слишком мал, @return value — это желаемая сумма `srcSize`, `zfhPtr` не заполнен или error code, который можно проверить с помощью ZSTD_isError().

**Форма вызова [`ZSTD_getFrameHeader`](../archive.lm2#L15672):**

```lm2
archive\zstd\getFrameHeader(input_zfhPtr input_src input_srcSize)
```

**Реализация C:** [zstd.c:43702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43702)

Источник: [zstd.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-244) · [Адаптер LMX: archive.lm2:15659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15659) · [zstd.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:15659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15659)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:249 (zstd: ZSTD_getFrameHeader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:15659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15659)


<a id="method-capi_2346f1c391c9ea22"></a>
## `ZSTD_getFrameHeader_advanced`

то же, что ZSTD_getFrameHeader(), с добавленной возможностью выбора format (например, ZSTD_f_zstd1_magicless)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zfhPtr` | `@ZSTD_FrameHeader` | Принимает свойства кадра: размер содержимого, размер окна, идентификатор словаря и флаг контрольной суммы. † |
| `src` | `const: @` | Байты закодированного кадра для анализа заголовка или пропускаемого содержимого. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `format` | `ZSTD_format_e` | Выбор формата кадра: обычный Zstandard либо вариант без сигнатуры. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_getFrameHeader_advanced ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize , ZSTD_format_e format )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_getFrameHeader_advanced`](../archive.lm2#L15690):**

```lm2
archive\zstd\getFrameHeader_advanced(input_zfhPtr input_src input_srcSize input_format)
```

**Реализация C:** [zstd.c:43590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43590)

Источник: [zstd.h:1600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1600) · [Адаптер LMX: archive.lm2:15677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15677) · [zstd.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1603) · [Адаптер LMX: archive.lm2:15677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15677)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1603 (zstd: ZSTD_getFrameHeader_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1603) · [Адаптер LMX: archive.lm2:15677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15677)


<a id="method-capi_87f801e8240409ad"></a>
## `ZSTD_getFrameProgression`

сообщает, сколько данных было принято (прочитано из ввода), использовано (ввод фактически сжат) и произведено (выведено) для текущего frame. Примечание. (принято-потреблено) — это объем входных данных, буферизованных во внутренней буферизации, но еще не сжатых. Агрегирует прогресс внутри активных worker thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |

**Тип результата LMX:** `ZSTD_frameProgression`.

```c
ZSTDLIB_STATIC_API ZSTD_frameProgression ZSTD_getFrameProgression ( const ZSTD_CCtx * cctx )
```

**Нативный результат:** `ZSTD_frameProgression`.

**Форма вызова [`ZSTD_getFrameProgression`](../archive.lm2#L16432):**

```lm2
archive\zstd\getFrameProgression(input_cctx)
```

**Реализация C:** [zstd.c:25481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25481)

Источник: [zstd.h:2818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2818) · [Адаптер LMX: archive.lm2:16424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16424) · [zstd.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2824) · [Адаптер LMX: archive.lm2:16424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16424)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2824 (zstd: ZSTD_getFrameProgression)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2824) · [Адаптер LMX: archive.lm2:16424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16424)


<a id="method-capi_622bc55c200ead3e"></a>
## `ZSTD_getParams`

то же, что ZSTD_getCParams(), но @return полный object `ZSTD_parameters` вместо подкомпонента `ZSTD_compressionParameters`. Все field `ZSTD_frameParameters` установлены по умолчанию: contentSize=1, checksum=0, noDictID=0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |
| `estimatedSrcSize` | `ulonglong` | Оценка длины несжатого входа для выбора параметров сжатия. † |
| `dictSize` | `size_t` | Размер словаря в байтах для анализа, подготовки или оценки ресурсов. † |

**Тип результата LMX:** `ZSTD_parameters`.

```c
ZSTDLIB_STATIC_API ZSTD_parameters ZSTD_getParams ( int compressionLevel , unsigned long long estimatedSrcSize , size_t dictSize )
```

**Нативный результат:** `ZSTD_parameters`.

**Форма вызова [`ZSTD_getParams`](../archive.lm2#L14743):**

```lm2
archive\zstd\getParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
```

**Реализация C:** [zstd.c:32071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32071)

Источник: [zstd.h:2022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2022) · [Адаптер LMX: archive.lm2:14730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14730) · [zstd.h:2025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2025) · [Адаптер LMX: archive.lm2:14730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14730)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2025 (zstd: ZSTD_getParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2025) · [Адаптер LMX: archive.lm2:14730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14730)


<a id="method-capi_fe3cad5a76fe302e"></a>
## `ZSTD_initCStream`

Эквивалентно:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_initCStream ( ZSTD_CStream * zcs , int compressionLevel )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_initCStream`](../archive.lm2#L15288):**

```lm2
archive\zstd\initCStream(input_zcs input_compressionLevel)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ZSTD_CCtx_reset(zcs, ZSTD_reset_session_only);
ZSTD_CCtx_refCDict(zcs, NULL); // очищаем словарь (если есть) ZSTD_CCtx_setParameter(zcs, ZSTD_c_compressionLevel, compressionLevel);

Обратите внимание, что ZSTD_initCStream() очищает любой ранее установленный словарь. Используйте новый API для сжатия со словарем.

</details>

**Реализация C:** [zstd.c:29669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29669)

Источник: [zstd.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-882) · [Адаптер LMX: archive.lm2:15280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15280) · [zstd.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-892) · [Адаптер LMX: archive.lm2:15280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15280)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:892 (zstd: ZSTD_initCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-892) · [Адаптер LMX: archive.lm2:15280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15280)


<a id="method-capi_36ff9e540b219002"></a>
## `ZSTD_initCStream_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `params` | `ZSTD_parameters` | Настройки сжатия Zstandard, передаваемые операции. † |
| `pledgedSrcSize` | `ulonglong` | Обещанная полная длина несжатого входа кадра либо предусмотренное значение неизвестного размера. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_advanced ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_initCStream_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29627)

Источник: [zstd.h:2750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2750) · [Описание LMX: archives_zstd.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-213)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2750 (zstd: ZSTD_initCStream_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2750) · [Описание LMX: archives_zstd.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-213)


<a id="method-capi_e78c155bac5860e5"></a>
## `ZSTD_initCStream_srcSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |
| `pledgedSrcSize` | `ulonglong` | Обещанная полная длина несжатого входа кадра либо предусмотренное значение неизвестного размера. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_srcSize ( ZSTD_CStream * zcs , int compressionLevel , unsigned long long pledgedSrcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_initCStream_srcSize`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29654)

Источник: [zstd.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2714) · [Описание LMX: archives_zstd.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-214)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2714 (zstd: ZSTD_initCStream_srcSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2714) · [Описание LMX: archives_zstd.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-214)


<a id="method-capi_d73c0b39a455dd4a"></a>
## `ZSTD_initCStream_usingCDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_initCStream_usingCDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29614)

Источник: [zstd.h:2765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2765) · [Описание LMX: archives_zstd.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-215)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2765 (zstd: ZSTD_initCStream_usingCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2765) · [Описание LMX: archives_zstd.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-215)


<a id="method-capi_a2f606ed3fcaf549"></a>
## `ZSTD_initCStream_usingCDict_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |
| `fParams` | `ZSTD_frameParameters` | Настройки заголовка кадра: наличие размера данных, контрольной суммы и идентификатора словаря. † |
| `pledgedSrcSize` | `ulonglong` | Обещанная полная длина несжатого входа кадра либо предусмотренное значение неизвестного размера. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict_advanced ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams , unsigned long long pledgedSrcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_initCStream_usingCDict_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29600)

Источник: [zstd.h:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2781) · [Описание LMX: archives_zstd.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-216)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2781 (zstd: ZSTD_initCStream_usingCDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2781) · [Описание LMX: archives_zstd.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-216)


<a id="method-capi_cc19338a9fd0065e"></a>
## `ZSTD_initCStream_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `compressionLevel` | `int` | Уровень сжатия для настройки Zstandard. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingDict ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , int compressionLevel )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_initCStream_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29645)

Источник: [zstd.h:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2732) · [Описание LMX: archives_zstd.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2732 (zstd: ZSTD_initCStream_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2732) · [Описание LMX: archives_zstd.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-217)


<a id="method-capi_4b578587d85d89db"></a>
## `ZSTD_initDStream`

Инициализируйте/сбросьте состояние DStream для новой операции распаковки. Вызов перед новой операцией декомпрессии с использованием того же DStream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Контекст или состояние потока распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_initDStream ( ZSTD_DStream * zds )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_initDStream`](../archive.lm2#L16409):**

```lm2
archive\zstd\initDStream(input_zds)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Эта function является избыточной для расширенного API и эквивалентна:
ZSTD_DCtx_reset(здс, ZSTD_reset_session_only);
ZSTD_DCtx_refDDict(zds, NULL);

</details>

**Реализация C:** [zstd.c:44948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44948)

Источник: [zstd.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-946) · [Адаптер LMX: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396) · [zstd.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-954) · [Адаптер LMX: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:954 (zstd: ZSTD_initDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-954) · [Адаптер LMX: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396)


<a id="method-capi_db92c717ae962271"></a>
## `ZSTD_initDStream_usingDDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Контекст или состояние потока распаковки Zstandard. † |
| `ddict` | `const: @ZSTD_DDict` | Подготовленный словарь распаковки Zstandard. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDDict ( ZSTD_DStream * zds , const ZSTD_DDict * ddict )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_initDStream_usingDDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:44959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44959)

Источник: [zstd.h:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2864) · [Описание LMX: archives_zstd.lmx:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-219)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2864 (zstd: ZSTD_initDStream_usingDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2864) · [Описание LMX: archives_zstd.lmx:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-219)


<a id="method-capi_bf58228fbdd4a13d"></a>
## `ZSTD_initDStream_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Контекст или состояние потока распаковки Zstandard. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDict ( ZSTD_DStream * zds , const void * dict , size_t dictSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_initDStream_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:44939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44939)

Источник: [zstd.h:2853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2853) · [Описание LMX: archives_zstd.lmx:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-220)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2853 (zstd: ZSTD_initDStream_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2853) · [Описание LMX: archives_zstd.lmx:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-220)


<a id="method-capi_b674299c1eca324c"></a>
## `ZSTD_initStaticCCtx`

ZSTD_initStatic*() : Инициализировать object, используя предварительно выделенный buffer фиксированного размера. Предоставленный pointer *должен быть выровнен по byte 8*. buffer должен пережить object. насколько большим должно быть рабочее пространство для поддержки целевого сценария.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `workspace` | `@` | Область memory, в которую будет помещен object. |
| `workspaceSize` | `size_t` | Используйте ZSTD_estimate*Size(), чтобы определить |

**Тип результата LMX:** `@ZSTD_CCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx * ZSTD_initStaticCCtx ( void * workspace , size_t workspaceSize )
```

**Результат:** : pointer на object (тот же адрес, что и в рабочей области, но другой type) или NULL в случае ошибки (слишком маленький размер, неправильное alignment и т. д.).

Примечание: zstd никогда не будет изменять размер или malloc() при использовании статического buffer. Если object требуется больше memory, чем доступно, zstd просто выдаст ошибку (обычно ZSTD_error_memory_allocation). Примечание 2: соответствующая function "free" отсутствует.

Поскольку рабочее пространство выделяется извне, его также необходимо освободить извне. Примечание. 3 : cParams : . Используйте ZSTD_getCParams() для преобразования уровня сжатия в связанный с ним cParams.

Ограничение 1: в настоящее время несовместимо с созданием внутреннего словаря, инициируемым ZSTD_CCtx_loadDictionary(), ZSTD_DCtx_loadDictionary(), ZSTD_DCtx_refPrefix(),
ZSTD_initCStream_usingDict()  или ZSTD_initDStream_usingDict(). Для однократной декомпрессии ZSTD_decompress_usingDict() не требует выделения. В противном случае используйте ZSTD_initStaticDDict() + ZSTD_DCtx_refDDict().

Ограничение 2: статический cctx в настоящее время несовместим с многопоточностью. Ограничение 3: статический dctx несовместим с устаревшей поддержкой.

**Форма вызова [`ZSTD_initStaticCCtx`](../archive.lm2#L15730):**

```lm2
archive\zstd\initStaticCCtx(input_workspace input_workspaceSize)
```

**Реализация C:** [zstd.c:23699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23699)

Источник: [zstd.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1895) · [Адаптер LMX: archive.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15711) · [zstd.h:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1919) · [Адаптер LMX: archive.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15711)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1919 (zstd: ZSTD_initStaticCCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1919) · [Адаптер LMX: archive.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15711)


<a id="method-capi_fa5375ef900d0d39"></a>
## `ZSTD_initStaticCDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `workspace` | `@` | Область memory для размещения dictionary. Заданный pointer должен иметь выравнивание 8-bytes. Область должна существовать всё время использования dictionary. |
| `workspaceSize` | `size_t` | Используйте ZSTD_estimateCDictSize(), чтобы определить необходимый размер workspace. |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |
| `cParams` | `ZSTD_compressionParameters` | Используйте ZSTD_getCParams() для преобразования compression level в соответствующие cParams. |

**Тип результата LMX:** `const: @ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API const ZSTD_CDict * ZSTD_initStaticCDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams )
```

**Нативный результат:** `const ZSTD_CDict *`.

**Форма вызова [`ZSTD_initStaticCDict`](../archive.lm2#L15963):**

```lm2
archive\zstd\initStaticCDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams)
```

**Реализация C:** [zstd.c:29355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29355)

Источник: [zstd.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1925) · [Адаптер LMX: archive.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15942) · [zstd.c:29349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29349) · [zstd.c:29344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29344) · [zstd.c:29347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29347)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1925 (zstd: ZSTD_initStaticCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1925) · [Адаптер LMX: archive.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15942)


<a id="method-capi_bcd3b262c5c0ff73"></a>
## `ZSTD_initStaticCStream`

< то же, что ZSTD_initStaticCCtx()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `workspace` | `@` | Область memory, в которую будет помещен object. |
| `workspaceSize` | `size_t` | Используйте ZSTD_estimate*Size(), чтобы определить |

**Тип результата LMX:** `@ZSTD_CStream`.

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_initStaticCStream ( void * workspace , size_t workspaceSize )
```

**Нативный результат:** `ZSTD_CStream *`.

**Форма вызова [`ZSTD_initStaticCStream`](../archive.lm2#L15742):**

```lm2
archive\zstd\initStaticCStream(input_workspace input_workspaceSize)
```

**Реализация C:** [zstd.c:29525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29525)

Источник: [zstd.h:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1920) · [Адаптер LMX: archive.lm2:15734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15734) · [zstd.c:29525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29525) · [zstd.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1895) · [Адаптер LMX: archive.lm2:15734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15734)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1920 (zstd: ZSTD_initStaticCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1920) · [Адаптер LMX: archive.lm2:15734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15734)


<a id="method-capi_eb12b2fe87c7e12e"></a>
## `ZSTD_initStaticDCtx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `workspace` | `@` | Предоставленная выровненная рабочая память для статического контекста распаковки или словаря. † |
| `workspaceSize` | `size_t` | Длина или размер данных, на которые ссылается `workspace`. † |

**Тип результата LMX:** `@ZSTD_DCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_DCtx * ZSTD_initStaticDCtx ( void * workspace , size_t workspaceSize )
```

**Нативный результат:** `ZSTD_DCtx *`.

**Форма вызова [`ZSTD_initStaticDCtx`](../archive.lm2#L15753):**

```lm2
archive\zstd\initStaticDCtx(input_workspace input_workspaceSize)
```

**Реализация C:** [zstd.c:43408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43408)

Источник: [zstd.h:1922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1922) · [Адаптер LMX: archive.lm2:15746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15746)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1922 (zstd: ZSTD_initStaticDCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1922) · [Адаптер LMX: archive.lm2:15746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15746)


<a id="method-capi_c4f5334b719e9e88"></a>
## `ZSTD_initStaticDDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `workspace` | `@` | Предоставленная выровненная рабочая память для статического контекста распаковки или словаря. † |
| `workspaceSize` | `size_t` | Длина или размер данных, на которые ссылается `workspace`. † |
| `dict` | `const: @` | Данные словаря кодека Zstandard. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Выбирает копирование байтов словаря либо сохранение ссылки на словарь вызывающей стороны. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Выбирает автоматическое распознавание, необработанную историю либо полный словарь Zstandard. † |

**Тип результата LMX:** `const: @ZSTD_DDict`.

```c
ZSTDLIB_STATIC_API const ZSTD_DDict * ZSTD_initStaticDDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Нативный результат:** `const ZSTD_DDict *`.

**Форма вызова [`ZSTD_initStaticDDict`](../archive.lm2#L15985):**

```lm2
archive\zstd\initStaticDDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

**Реализация C:** [zstd.c:42993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42993)

Источник: [zstd.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1932) · [Адаптер LMX: archive.lm2:15968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15968)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1932 (zstd: ZSTD_initStaticDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1932) · [Адаптер LMX: archive.lm2:15968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15968)


<a id="method-capi_956e2742c7fd5dd6"></a>
## `ZSTD_initStaticDStream`

< то же, что ZSTD_initStaticDCtx()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `workspace` | `@` | Предоставленная выровненная рабочая память для статического контекста распаковки или словаря. † |
| `workspaceSize` | `size_t` | Длина или размер данных, на которые ссылается `workspace`. † |

**Тип результата LMX:** `@ZSTD_DStream`.

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_initStaticDStream ( void * workspace , size_t workspaceSize )
```

**Нативный результат:** `ZSTD_DStream *`.

**Форма вызова [`ZSTD_initStaticDStream`](../archive.lm2#L15765):**

```lm2
archive\zstd\initStaticDStream(input_workspace input_workspaceSize)
```

**Реализация C:** [zstd.c:44873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44873)

Источник: [zstd.h:1923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1923) · [Адаптер LMX: archive.lm2:15757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15757)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1923 (zstd: ZSTD_initStaticDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1923) · [Адаптер LMX: archive.lm2:15757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15757)


<a id="method-capi_357cc420a044f45f"></a>
## `ZSTD_insertBlock`

< вставить несжатый блок в историю `dctx`. Полезно для декомпрессии нескольких блоков.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |
| `blockStart` | `const: @` | Байты несжатого блока для добавления в историю распаковки. † |
| `blockSize` | `size_t` | Число байтов несжатого блока, добавляемых в историю. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_insertBlock ( ZSTD_DCtx * dctx , const void * blockStart , size_t blockSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Форма вызова `ZSTD_insertBlock`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:44029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44029)

Источник: [zstd.h:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3289) · [Описание LMX: archives_zstd.lmx:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-227)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3289 (zstd: ZSTD_insertBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3289) · [Описание LMX: archives_zstd.lmx:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-227)


<a id="method-capi_b631dccf97cf6f6a"></a>
## `ZSTD_isDeterministicBuild`

Возвращает 1, если библиотека собрана с использованием стандартных flag компиляции и участвует в гарантиях детерминизма с другими сборками той же версии. Если эта function возвращает 0, это означает, что библиотека была скомпилирована с нестандартными flag компиляции, которые изменяют выходные данные компрессора. В основном это используется для набора тестов детерминизма Zstd, который запускается только тогда, когда эта function возвращает 1.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
ZSTDLIB_API int ZSTD_isDeterministicBuild ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`ZSTD_isDeterministicBuild`](../archive.lm2#L16184):**

```lm2
archive\zstd\isDeterministicBuild()
```

**Реализация C:** [zstd.c:16067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16067)

Источник: [zstd.h:3226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3226) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169) · [zstd.h:3236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3236) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3236 (zstd: ZSTD_isDeterministicBuild)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3236) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)


<a id="method-capi_9dd75f33780541a0"></a>
## `ZSTD_isError`

Большинство function ZSTD_*, возвращающих значение size_t, можно проверить на наличие ошибок с помощью ZSTD_isError().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `size_t` | Результат операции библиотеки, который может кодировать ошибку вместо успешного размера. † |

**Тип результата LMX:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_isError ( size_t result )
```

**Результат:** 1 в случае ошибки, 0 в противном случае.

**Фрагмент исходного примера:**

```c
 */
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
if (nbThreads > 1) {
    size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
    if (ZSTD_isError(r)) {
        fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                         "Reverting to single-thread mode. \n");
    }
}

/* This loop read from the input file, compresses that entire chunk,
 * and writes all output produced to the output file.
```

Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

**Форма вызова [`ZSTD_isError`](../archive.lm2#L16600):**

```lm2
archive\zstd\isError(input_result)
```

**Реализация C:** [zstd.c:16053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16053)

Источник: [zstd.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-276) · [Адаптер LMX: archive.lm2:16593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16593) · [zstd.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:16593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16593) · [streaming_compression.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=ru#line-47)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:281 (zstd: ZSTD_isError)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:16593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16593)


<a id="method-capi_e42cdb55c836df41"></a>
## `ZSTD_isFrame`

Сообщает, начинается ли содержимое `buffer` с допустимым идентификатором frame. Примечание. Идентификатор frame — это 4 byte. Если `size < 4`, @return всегда будет 0. Примечание 2: Идентификаторы устаревших frame считаются действительными только в том случае, если включена поддержка устаревших версий. Примечание 3: Идентификаторы frame с возможностью пропуска считаются действительными.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Начало закодированных данных для проверки сигнатуры кадра. † |
| `size` | `size_t` | Число доступных байтов для проверки сигнатуры кадра. † |

**Тип результата LMX:** `uint`.

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isFrame ( const void * buffer , size_t size )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`ZSTD_isFrame`](../archive.lm2#L14442):**

```lm2
archive\zstd\isFrame(input_buffer input_size)
```

**Реализация C:** [zstd.c:43528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43528)

Источник: [zstd.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2518) · [Адаптер LMX: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14432) · [zstd.h:2523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2523) · [Адаптер LMX: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2523 (zstd: ZSTD_isFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2523) · [Адаптер LMX: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14432)


<a id="method-capi_9dad9af652a2116d"></a>
## `ZSTD_isSkippableFrame`

Сообщает, начинается ли содержимое `buffer` с допустимого идентификатора frame для пропускаемого frame.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Начало закодированных данных для проверки сигнатуры кадра. † |
| `size` | `size_t` | Число доступных байтов для проверки сигнатуры кадра. † |

**Тип результата LMX:** `uint`.

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isSkippableFrame ( const void * buffer , size_t size )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`ZSTD_isSkippableFrame`](../archive.lm2#L14449):**

```lm2
archive\zstd\isSkippableFrame(input_buffer input_size)
```

**Реализация C:** [zstd.c:43545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43545)

Источник: [zstd.h:1815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1815) · [Адаптер LMX: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14432) · [zstd.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1818) · [Адаптер LMX: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1818 (zstd: ZSTD_isSkippableFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1818) · [Адаптер LMX: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14432)


<a id="method-capi_4e215c2c331de2c6"></a>
## `ZSTD_maxCLevel`

< максимально доступный уровень сжатия

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
ZSTDLIB_API int ZSTD_maxCLevel ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`ZSTD_maxCLevel`](../archive.lm2#L16190):**

```lm2
archive\zstd\maxCLevel()
```

**Реализация C:** [zstd.c:31931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31931)

Источник: [zstd.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-285) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:285 (zstd: ZSTD_maxCLevel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-285) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)


<a id="method-capi_78817dc0b704ec5a"></a>
## `ZSTD_mergeBlockDelimiters`

Учитывая array ZSTD_Sequence, удалите все последовательности, которые представляют разделители блоков/последние литералы, объединив их с литералами следующей последовательности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sequences` | `@ZSTD_Sequence` | Массив последовательностей, изменяемый на месте для слияния литералов разделителей блоков со следующими последовательностями. † |
| `seqsSize` | `size_t` | Число записей последовательностей до слияния разделителей блоков. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_mergeBlockDelimiters ( ZSTD_Sequence * sequences , size_t seqsSize )
```

**Результат:** : количество последовательностей, оставшихся после слияния

**Форма вызова [`ZSTD_mergeBlockDelimiters`](../archive.lm2#L15706):**

```lm2
archive\zstd\mergeBlockDelimiters(input_sequences input_seqsSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Таким образом, окончательный сгенерированный результат не имеет явного представления границ блоков, а последний сегмент последних литералов не представлен в последовательностях.

Вывод этой function можно передать в ZSTD_compressSequences() с настройкой CCtx для ZSTD_c_blockDelimiters как ZSTD_sf_noBlockDelimiters.

</details>

**Реализация C:** [zstd.c:27085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-27085)

Источник: [zstd.h:1699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1699) · [Адаптер LMX: archive.lm2:15695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15695) · [zstd.h:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1710) · [Адаптер LMX: archive.lm2:15695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15695)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1710 (zstd: ZSTD_mergeBlockDelimiters)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1710) · [Адаптер LMX: archive.lm2:15695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15695)


<a id="method-capi_97ca6b7d954da259"></a>
## `ZSTD_minCLevel`

< минимально допустимый уровень отрицательного сжатия, требуется v1.4.0+

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
ZSTDLIB_API int ZSTD_minCLevel ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`ZSTD_minCLevel`](../archive.lm2#L16196):**

```lm2
archive\zstd\minCLevel()
```

**Реализация C:** [zstd.c:31932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31932)

Источник: [zstd.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-284) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:284 (zstd: ZSTD_minCLevel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-284) · [Адаптер LMX: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)


<a id="method-capi_43befd72b02b80f0"></a>
## `ZSTD_nextInputType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |

**Тип результата LMX:** `ZSTD_nextInputType_e`.

```c
ZSTDLIB_STATIC_API ZSTD_nextInputType_e ZSTD_nextInputType ( ZSTD_DCtx * dctx )
```

**Нативный результат:** `ZSTD_nextInputType_e`.

**Форма вызова [`ZSTD_nextInputType`](../archive.lm2#L16356):**

```lm2
archive\zstd\nextInputType(input_dctx)
```

**Реализация C:** [zstd.c:44414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44414)

Источник: [zstd.h:3222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3222) · [Адаптер LMX: archive.lm2:16351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16351)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3222 (zstd: ZSTD_nextInputType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3222) · [Адаптер LMX: archive.lm2:16351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16351)


<a id="method-capi_4704d1af4174d333"></a>
## `ZSTD_nextSrcSizeToDecompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_nextSrcSizeToDecompress ( ZSTD_DCtx * dctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_nextSrcSizeToDecompress`](../archive.lm2#L16380):**

```lm2
archive\zstd\nextSrcSizeToDecompress(input_dctx)
```

**Реализация C:** [zstd.c:44394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44394)

Источник: [zstd.h:3210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3210) · [Адаптер LMX: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3210 (zstd: ZSTD_nextSrcSizeToDecompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3210) · [Адаптер LMX: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360)


<a id="method-capi_c2bf796aa3e0957d"></a>
## `ZSTD_readSkippableFrame`

Извлекает содержимое пропускаемого frame zstd, начиная с @src, и записывает его в buffer @dst.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `magicVariant` | `@uint` | Получает вариант magicVariant, заданный при записи кадра: magicNumber − ZSTD_MAGIC_SKIPPABLE_START. Допускается NULL, если вызывающей стороне это значение не нужно. |
| `src` | `const: @` | Байты закодированного кадра для анализа заголовка или пропускаемого содержимого. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_readSkippableFrame ( void * dst , size_t dstCapacity , unsigned * magicVariant , const void * src , size_t srcSize )
```

**Результат:** : количество записанных byte или ошибка ZSTD.

**Форма вызова [`ZSTD_readSkippableFrame`](../archive.lm2#L16079):**

```lm2
archive\zstd\readSkippableFrame(input_dst input_dstCapacity input_magicVariant input_src input_srcSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter @magicVariant получит magicVariant, который был предоставлен при записи frame, т. е. magicNumber - ZSTD_MAGIC_SKIPPABLE_START.
. Это может быть NULL, если вызывающая сторона не заинтересована в magicVariant.

Возвращает ошибку, если buffer назначения недостаточно велик или если frame нельзя пропустить.

</details>

**Реализация C:** [zstd.c:43757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43757)

Источник: [zstd.h:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1800) · [Адаптер LMX: archive.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16062) · [zstd.h:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1811) · [Адаптер LMX: archive.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16062) · [zstd.c:43749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43749)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1811 (zstd: ZSTD_readSkippableFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1811) · [Адаптер LMX: archive.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16062)


<a id="method-capi_0204a01127fc15e3"></a>
## `ZSTD_registerSequenceProducer`

Укажите zstd использовать function внешнего производителя последовательности на уровне блока.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |
| `sequenceProducerState` | `@` | Состояние приложения для внешнего обработчика создания последовательностей. † |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | Внешний обработчик поиска совпадений, предоставляющий длины литералов, длины совпадений и смещения для сжатия. † |

```c
ZSTDLIB_STATIC_API void ZSTD_registerSequenceProducer ( ZSTD_CCtx * cctx , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

**Нативный результат:** `void`.

**Форма вызова [`ZSTD_registerSequenceProducer`](../archive.lm2#L15037):**

```lm2
archive\zstd\registerSequenceProducer(input_cctx input_sequenceProducerState input_sequenceProducer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

sequenceProducerState должен быть инициализирован вызывающей стороной, и вызывающая сторона несет ответственность за управление ее lifetime. Этот parameter является неизменным для всех видов сжатия. Он останется установленным до тех пор, пока пользователь явно не сбросит parameter сжатия.

Регистрация производителя последовательности считается "advanced parameter", частью "advanced API". Это означает, что это повлияет только на API сжатия, которые учитывают расширенные parameter, такие как compress2() и compressStream2().
Старые API сжатия, такие как compressCCtx(), появившиеся до появления "advanced parameters", будут игнорировать любые настройки внешнего производителя последовательности.

Производителем последовательности может быть "cleared" путем регистрации pointer function NULL. Это снимает все ограничения, описанные выше в разделе "LIMITATIONS" документации API.

Пользователю настоятельно рекомендуется прочитать полную документацию API (выше) перед вызовом этой function.

</details>

**Реализация C:** [zstd.c:32077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32077)

Источник: [zstd.h:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3012) · [Адаптер LMX: archive.lm2:15027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15027) · [zstd.h:3032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3032) · [Адаптер LMX: archive.lm2:15027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15027)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3032 (zstd: ZSTD_registerSequenceProducer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3032) · [Адаптер LMX: archive.lm2:15027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15027)


<a id="method-capi_29cc3122c194a213"></a>
## `ZSTD_resetCStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |
| `pledgedSrcSize` | `ulonglong` | Обещанная полная длина несжатого входа кадра либо предусмотренное значение неизвестного размера. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_resetCStream ( ZSTD_CStream * zcs , unsigned long long pledgedSrcSize )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_resetCStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:29561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29561)

Источник: [zstd.h:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2806) · [Описание LMX: archives_zstd.lmx:239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-239)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2806 (zstd: ZSTD_resetCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2806) · [Описание LMX: archives_zstd.lmx:239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-239)


<a id="method-capi_8a854b1a8d75c682"></a>
## `ZSTD_resetDStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Контекст или состояние потока распаковки Zstandard. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_resetDStream ( ZSTD_DStream * zds )
```

**Нативный результат:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова `ZSTD_resetDStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [zstd.c:44970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44970)

Источник: [zstd.h:2874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2874) · [Описание LMX: archives_zstd.lmx:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-240)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2874 (zstd: ZSTD_resetDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2874) · [Описание LMX: archives_zstd.lmx:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-240)


<a id="method-capi_7dbefc9b47df67de"></a>
## `ZSTD_sequenceBound`

`srcSize` : размер input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `srcSize` | `size_t` | Длина несжатого входа в байтах для оценки выхода или настройки параметров сжатия. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_sequenceBound ( size_t srcSize )
```

**Результат:** : верхняя граница количества последовательностей, которые могут быть сгенерированы из buffer размером srcSize byte.

примечание: возвращает количество последовательностей — чтобы получить byte, умножьте на sizeof(ZSTD_Sequence).

**Форма вызова [`ZSTD_sequenceBound`](../archive.lm2#L16618):**

```lm2
archive\zstd\sequenceBound(input_srcSize)
```

**Реализация C:** [zstd.c:27044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-27044)

Источник: [zstd.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1656) · [Адаптер LMX: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604) · [zstd.h:1663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1663) · [Адаптер LMX: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1663 (zstd: ZSTD_sequenceBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1663) · [Адаптер LMX: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604)


<a id="method-capi_94accdbfaea32920"></a>
## `ZSTD_sizeof_CCtx`

ZSTD_sizeof_*() : требуется версия 1.4.0+. Эти function определяют использование memory _current_ для выбранного object. Обратите внимание, что использование объектной memory может меняться (увеличиваться или уменьшаться) с течением времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CCtx ( const ZSTD_CCtx * cctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_sizeof_CCtx`](../archive.lm2#L16443):**

```lm2
archive\zstd\sizeof_CCtx(input_cctx)
```

**Реализация C:** [zstd.c:23781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23781)

Источник: [zstd.h:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1303) · [Адаптер LMX: archive.lm2:16436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16436) · [zstd.h:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1306) · [Адаптер LMX: archive.lm2:16436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16436)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1306 (zstd: ZSTD_sizeof_CCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1306) · [Адаптер LMX: archive.lm2:16436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16436)


<a id="method-capi_8fe3f13389cb8466"></a>
## `ZSTD_sizeof_CDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdict` | `const: @ZSTD_CDict` | Подготовленный словарь сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CDict ( const ZSTD_CDict * cdict )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_sizeof_CDict`](../archive.lm2#L16468):**

```lm2
archive\zstd\sizeof_CDict(input_cdict)
```

<a id="worked-capi_8fe3f13389cb8466"></a>
**Пример на LMX · `ZSTD_sizeof_CDict`**

Сравним результат `sizeof_CDict` с порогом 16, включая саму границу.

```lm2
size_t: measured := archive\zstd\sizeof_CDict(cdict)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [zstd.c:29115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29115)

Источник: [zstd.h:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1310) · [Адаптер LMX: archive.lm2:16463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16463)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1310 (zstd: ZSTD_sizeof_CDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1310) · [Адаптер LMX: archive.lm2:16463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16463)


<a id="method-capi_ca2a92c5df8c382a"></a>
## `ZSTD_sizeof_CStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zcs` | `const: @ZSTD_CStream` | Контекст или состояние потока сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CStream ( const ZSTD_CStream * zcs )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_sizeof_CStream`](../archive.lm2#L16490):**

```lm2
archive\zstd\sizeof_CStream(input_zcs)
```

**Реализация C:** [zstd.c:23791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23791)

Источник: [zstd.h:1308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1308) · [Адаптер LMX: archive.lm2:16485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16485)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1308 (zstd: ZSTD_sizeof_CStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1308) · [Адаптер LMX: archive.lm2:16485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16485)


<a id="method-capi_0831aef15fc5b10a"></a>
## `ZSTD_sizeof_DCtx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `const: @ZSTD_DCtx` | Контекст или состояние потока распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DCtx ( const ZSTD_DCtx * dctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_sizeof_DCtx`](../archive.lm2#L16500):**

```lm2
archive\zstd\sizeof_DCtx(input_dctx)
```

**Реализация C:** [zstd.c:43345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43345)

Источник: [zstd.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1307) · [Адаптер LMX: archive.lm2:16495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1307 (zstd: ZSTD_sizeof_DCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1307) · [Адаптер LMX: archive.lm2:16495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16495)


<a id="method-capi_072bdc2ab5be510c"></a>
## `ZSTD_sizeof_DDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ddict` | `const: @ZSTD_DDict` | Подготовленный словарь распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DDict ( const ZSTD_DDict * ddict )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_sizeof_DDict`](../archive.lm2#L16510):**

```lm2
archive\zstd\sizeof_DDict(input_ddict)
```

**Реализация C:** [zstd.c:43038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43038)

Источник: [zstd.h:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1311) · [Адаптер LMX: archive.lm2:16505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16505)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1311 (zstd: ZSTD_sizeof_DDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1311) · [Адаптер LMX: archive.lm2:16505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16505)


<a id="method-capi_df7c54bc0fbf57d6"></a>
## `ZSTD_sizeof_DStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zds` | `const: @ZSTD_DStream` | Контекст или состояние потока распаковки Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DStream ( const ZSTD_DStream * zds )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ZSTD_sizeof_DStream`](../archive.lm2#L16532):**

```lm2
archive\zstd\sizeof_DStream(input_zds)
```

**Реализация C:** [zstd.c:45172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45172)

Источник: [zstd.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1309) · [Адаптер LMX: archive.lm2:16527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16527)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1309 (zstd: ZSTD_sizeof_DStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1309) · [Адаптер LMX: archive.lm2:16527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16527)


<a id="method-capi_4838977939ca9de9"></a>
## `ZSTD_toFlushNow`

Сообщите, сколько byte готовы к немедленному сбросу. Полезно для многопоточных сценариев (nbWorkers >= 1). Проверьте самое старое активное задание, определенное как самое старое задание, еще не полностью очищенное, и проверьте его output buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Контекст или состояние потока сжатия Zstandard. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_toFlushNow ( ZSTD_CCtx * cctx )
```

**Результат:** : объем данных, хранящихся в самом старом задании и готовых к немедленной очистке.
если @return == 0, это означает либо:
+ нет активного задания (можно проверить с помощью ZSTD_frameProgression()), или + самое старое задание все еще активно сжимает данные, но все, что оно создало, также было сброшено, поэтому скорость очистки ограничена скоростью производства самого старого задания, независимо от скорости параллельных (и более новых) заданий.

**Форма вызова [`ZSTD_toFlushNow`](../archive.lm2#L16307):**

```lm2
archive\zstd\toFlushNow(input_cctx)
```

**Реализация C:** [zstd.c:25505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25505)

Источник: [zstd.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2826) · [Адаптер LMX: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290) · [zstd.h:2839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2839) · [Адаптер LMX: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2839 (zstd: ZSTD_toFlushNow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2839) · [Адаптер LMX: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290)


<a id="method-capi_4ff949c990ba23b6"></a>
## `ZSTD_versionNumber`

Возвращает версию библиотеки времени выполнения, значение (MAJOR*100*100 + MINOR*100 + RELEASE).

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_versionNumber ( void )
```

**Нативный результат:** `unsigned`.

**Пример LMX:**

```lm2
archive\zstd\versionNumber()
```

Ожидаемый результат — `10600`.

**Форма вызова [`ZSTD_versionNumber`](../archive.lm2#L16285):**

```lm2
archive\zstd\versionNumber()
```

**Реализация C:** [zstd.c:16041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16041)

Источник: [zstd.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-117) · [Адаптер LMX: archive.lm2:16279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16279) · [zstd.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-119) · [Адаптер LMX: archive.lm2:16279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16279)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:119 (zstd: ZSTD_versionNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-119) · [Адаптер LMX: archive.lm2:16279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16279)


<a id="method-capi_fb3d37ab8d5de945"></a>
## `ZSTD_versionString`

Вернуть версию библиотеки времени выполнения, например "1.4.5". Требуется версия 1.3.0+.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
ZSTDLIB_API const char * ZSTD_versionString ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ZSTD_versionString`](../archive.lm2#L16166):**

```lm2
archive\zstd\versionString()
```

**Реализация C:** [zstd.c:16043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16043)

Источник: [zstd.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-126) · [Адаптер LMX: archive.lm2:16160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16160) · [zstd.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-128) · [Адаптер LMX: archive.lm2:16160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:128 (zstd: ZSTD_versionString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-128) · [Адаптер LMX: archive.lm2:16160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16160)


<a id="method-capi_8e7ef085db6d9595"></a>
## `ZSTD_writeSkippableFrame`

Генерирует пропускаемый frame zstd, содержащий данные, заданные src, и записывает его в buffer dst.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const: @` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `magicVariant` | `uint` | Вариант сигнатуры пропускаемого кадра от 0 до 15, добавляемый к ZSTD_MAGIC_SKIPPABLE_START. † |

**Тип результата LMX:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_writeSkippableFrame ( void * dst , size_t dstCapacity , const void * src , size_t srcSize , unsigned magicVariant )
```

**Результат:** : количество записанных byte или ошибка ZSTD.

**Форма вызова [`ZSTD_writeSkippableFrame`](../archive.lm2#L16057):**

```lm2
archive\zstd\writeSkippableFrame(input_dst input_dstCapacity input_src input_srcSize input_magicVariant)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пропускаемые frame начинаются с магического числа 4-byte. Существует 16 возможных вариантов выбора магического числа в диапазоне от ZSTD_MAGIC_SKIPPABLE_START до ZSTD_MAGIC_SKIPPABLE_START+15.
. Например, parameter magicVariant контролирует точный используемый вариант магического номера frame с возможностью пропуска, поэтому используемое магическое число будет ZSTD_MAGIC_SKIPPABLE_START + magicVariant.

Возвращает ошибку, если целевой buffer недостаточно велик, если исходный размер не может быть представлен с помощью 4-byte без знака int или если parameter magicVariant больше, чем 15 (и, следовательно, недействителен).

</details>

**Реализация C:** [zstd.c:28284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28284)

Источник: [zstd.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1783) · [Адаптер LMX: archive.lm2:16042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16042) · [zstd.h:1796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1796) · [Адаптер LMX: archive.lm2:16042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16042)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1796 (zstd: ZSTD_writeSkippableFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1796) · [Адаптер LMX: archive.lm2:16042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16042)
