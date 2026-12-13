# knowledge_extra:libtiff — справка по методам

Закреплённая версия исходников: `4.7.2`. Лицензия: Разрешительная лицензия TIFF и разрешительные уведомления Berkeley с требованием указания авторства LZW; port/getopt — BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `LogL10toY`

В формате TIFF LogL10 нулевой код выделен для чёрного. Преобразуем его в линейную яркость.

```lm2
BlackLuminance:
    return: double
    run:
        int: sample := 0
        return: image\tiff\libtiff\LogL10toY(sample)
```

Получим 0,0. Этот код учитывается отдельно от положительных уровней логарифмической шкалы.

[`LogL10toY`](#method-capi_a5bc24f63861b7ce)

## Практические примеры

- [Прочитать строку пикселей TIFF](#scenario-more_data_tiff_scanline)

## Примеры вызовов

[`LogL16toY`](#worked-capi_4fca2cdd7ed0edba) · [`TIFFDataWidth`](#worked-capi_b8fc4b2cb6320a09) · [`TIFFFileno`](#worked-capi_8529c80af56ed092) · [`TIFFFlush`](#worked-capi_f6195af5dbe83e48)

[`TIFFGetSeekProc`](#worked-capi_c19e78d8cd579d7f) · [`TIFFGetStrileByteCount`](#worked-capi_415a7315472816f7) · [`TIFFGetStrileOffset`](#worked-capi_7875a8ce1a075a56) · [`TIFFGetTagListCount`](#worked-capi_1b9d32b0a518e2f2)

[`TIFFGetVersion`](#worked-capi_e431c40c18f4fcd4) · [`TIFFGetWriteProc`](#worked-capi_d7db1f3e93a3fddb) · [`TIFFIsTiled`](#worked-capi_79772dcd77b41f63) · [`TIFFRasterScanlineSize`](#worked-capi_3d3392e9d73b2725)

[`TIFFReadDirectory`](#worked-capi_e9f0444ab9f7c29e) · [`TIFFReadRGBAStrip`](#worked-capi_4c9231f42126911b) · [`TIFFReadRawStrip`](#worked-capi_0a2a4603f90c33ba) · [`TIFFTileSize64`](#worked-capi_1f5dab2d7c1602eb)

[`TIFFWriteDirectory`](#worked-capi_a919531025ef3d06) · [`TIFFWriteRawStrip`](#worked-capi_dcf0dd20aa8c5a8c) · [`TIFFWriteRawTile`](#worked-capi_9c328cc646a8e45b) · [`uv_decode`](#worked-capi_1487229d27c7dc59)

[`uv_encode`](#worked-capi_1d060f56690b4b9b)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_eeec952f04222238"></a>
## `LogL10fromY`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `double` | Линейное значение яркости для кодирования в логарифмической форме. † |
| `arg2` | `int` | Метод кодирования SGILOG, выбирающий квантование с дизерингом или без него. † |

**Тип результата LMX:** `int`.

```c
extern int LogL10fromY ( double , int )
```

**Нативный результат:** `int`.

**Форма вызова [`LogL10fromY`](../image.lm2#L79511):**

```lm2
image\tiff\libtiff\LogL10fromY(input_arg1 input_arg2)
```

**Реализация C:** [tif_luv.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-888)

Источник: [tiffio.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-630) · [Адаптер LMX: image.lm2:79504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79504) · [tif_luv.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-888)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a5bc24f63861b7ce"></a>
## `LogL10toY`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | 10-битный код логарифмической яркости для декодирования. † |

**Тип результата LMX:** `double`.

```c
extern double LogL10toY ( int )
```

**Нативный результат:** `double`.

**Пример LMX:**

```lm2
image\tiff\libtiff\LogL10toY(0)
```

Ожидаемый результат — `0.0`.

**Форма вызова [`LogL10toY`](../image.lm2#L79387):**

```lm2
image\tiff\libtiff\LogL10toY(input_arg1)
```

**Реализация C:** [tif_luv.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-878)

Источник: [tiffio.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:79382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79382) · [tif_luv.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-878)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6a8196a96eae671d"></a>
## `LogL16fromY`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `double` | Линейное значение яркости для кодирования в логарифмической форме. † |
| `arg2` | `int` | Метод кодирования SGILOG, выбирающий квантование с дизерингом или без него. † |

**Тип результата LMX:** `int`.

```c
extern int LogL16fromY ( double , int )
```

**Нативный результат:** `int`.

**Форма вызова [`LogL16fromY`](../image.lm2#L79517):**

```lm2
image\tiff\libtiff\LogL16fromY(input_arg1 input_arg2)
```

**Реализация C:** [tif_luv.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-810)

Источник: [tiffio.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-629) · [Адаптер LMX: image.lm2:79504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79504) · [tif_luv.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-810)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4fca2cdd7ed0edba"></a>
## `LogL16toY`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | 16-битный код логарифмической яркости для декодирования. † |

**Тип результата LMX:** `double`.

```c
extern double LogL16toY ( int )
```

**Нативный результат:** `double`.

**Форма вызова [`LogL16toY`](../image.lm2#L79392):**

```lm2
image\tiff\libtiff\LogL16toY(input_arg1)
```

<a id="worked-capi_4fca2cdd7ed0edba"></a>
**Пример на LMX · `LogL16toY`**

Измерим отклонение результата `LogL16toY` от опорного значения `reference`.

```lm2
double:
    observed := image\tiff\libtiff\LogL16toY(inputInt1)
    difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [tif_luv.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-796)

Источник: [tiffio.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:79382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79382) · [tif_luv.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-796)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5db8d9a7cc3299ac"></a>
## `LogLuv24fromXYZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@float` | Входные трёхкомпонентные значения CIE XYZ для кодирования в LogLuv. † |
| `arg2` | `int` | Метод кодирования SGILOG, выбирающий квантование с дизерингом или без него. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t LogLuv24fromXYZ ( float * , int )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`LogLuv24fromXYZ`](../image.lm2#L80577):**

```lm2
image\tiff\libtiff\LogLuv24fromXYZ(input_arg1 input_arg2)
```

**Реализация C:** [tif_luv.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1057)

Источник: [tiffio.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-632) · [Адаптер LMX: image.lm2:80570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80570) · [tif_luv.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1057)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_106d81dd4e0dadd6"></a>
## `LogLuv24toXYZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Упакованное цветовое значение LogLuv для декодирования. † |
| `arg2` | `@float` | Выходной массив трёх компонент CIE XYZ. † |

```c
extern void LogLuv24toXYZ ( uint32_t , float * )
```

**Нативный результат:** `void`.

**Форма вызова [`LogLuv24toXYZ`](../image.lm2#L80684):**

```lm2
image\tiff\libtiff\LogLuv24toXYZ(input_arg1 input_arg2)
```

**Реализация C:** [tif_luv.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1027)

Источник: [tiffio.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:80678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80678) · [tif_luv.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1027)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f4445094569745d7"></a>
## `LogLuv32fromXYZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@float` | Входные трёхкомпонентные значения CIE XYZ для кодирования в LogLuv. † |
| `arg2` | `int` | Метод кодирования SGILOG, выбирающий квантование с дизерингом или без него. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t LogLuv32fromXYZ ( float * , int )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`LogLuv32fromXYZ`](../image.lm2#L80583):**

```lm2
image\tiff\libtiff\LogLuv32fromXYZ(input_arg1 input_arg2)
```

**Реализация C:** [tif_luv.c:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1198)

Источник: [tiffio.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-633) · [Адаптер LMX: image.lm2:80570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80570) · [tif_luv.c:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1198)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5694797d6f607801"></a>
## `LogLuv32toXYZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Упакованное цветовое значение LogLuv для декодирования. † |
| `arg2` | `@float` | Выходной массив трёх компонент CIE XYZ. † |

```c
extern void LogLuv32toXYZ ( uint32_t , float * )
```

**Нативный результат:** `void`.

**Форма вызова [`LogLuv32toXYZ`](../image.lm2#L80690):**

```lm2
image\tiff\libtiff\LogLuv32toXYZ(input_arg1 input_arg2)
```

**Реализация C:** [tif_luv.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1173)

Источник: [tiffio.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-621) · [Адаптер LMX: image.lm2:80678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80678) · [tif_luv.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1173)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dca1c65fad6c17d4"></a>
## `TIFFAccessTagMethods`

* Это обеспечивает доступ для чтения/записи к TIFFTagMethods в structure TIFF * для кода приложения без предоставления доступа к частной * structure TIFF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `@TIFFTagMethods`.

```c
extern TIFFTagMethods * TIFFAccessTagMethods ( TIFF * )
```

**Нативный результат:** `TIFFTagMethods *`.

**Форма вызова [`TIFFAccessTagMethods`](../image.lm2#L80932):**

```lm2
image\tiff\libtiff\TIFFAccessTagMethods(input_arg1)
```

**Реализация C:** [tif_extension.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-58)

Источник: [tif_extension.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-53) · [tiffio.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-380) · [Адаптер LMX: image.lm2:80925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80925) · [tif_extension.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-58)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2a83eef3b8fde6e7"></a>
## `TIFFCIELabToRGBInit`

Выделите structure состояний преобразования и создайте таблицы look_up для преобразований Yr,Yb,Yg <=> r,g,b.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFCIELabToRGB` | Инициализируемое состояние преобразования CIELab/XYZ в RGB. † |
| `arg2` | `const: @TIFFDisplay` | Параметры цветопередачи и гаммы устройства, копируемые в состояние преобразования. † |
| `arg3` | `@float` | Компоненты CIE XYZ опорного белого. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCIELabToRGBInit ( TIFFCIELabToRGB * , const TIFFDisplay * , float * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFCIELabToRGBInit`](../image.lm2#L79578):**

```lm2
image\tiff\libtiff\TIFFCIELabToRGBInit(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_color.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-135)

Источник: [tif_color.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-131) · [tiffio.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-637) · [Адаптер LMX: image.lm2:79568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79568) · [tif_color.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_600338a7ca3e5721"></a>
## `TIFFCIELabToXYZ`

Преобразование значения цвета из пространства CIE L*a*b* 1976 в CIE XYZ..

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFCIELabToRGB` | Инициализированное состояние преобразования с опорным белым. † |
| `arg2` | `uint32_t` | Входная кодированная компонента светлоты CIELab. † |
| `arg3` | `int32_t` | Входная компонента цветности a пространства CIELab. † |
| `arg4` | `int32_t` | Входная компонента цветности b пространства CIELab. † |
| `arg5` | `@float` | Выходная компонента X пространства CIE XYZ. † |
| `arg6` | `@float` | Выходная компонента Y пространства CIE XYZ. † |
| `arg7` | `@float` | Выходная компонента Z пространства CIE XYZ. † |

```c
extern void TIFFCIELabToXYZ ( TIFFCIELabToRGB * , uint32_t , int32_t , int32_t , float * , float * , float * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFCIELabToXYZ`](../image.lm2#L79597):**

```lm2
image\tiff\libtiff\TIFFCIELabToXYZ(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [tif_color.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-43)

Источник: [tif_color.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-40) · [tiffio.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-639) · [Адаптер LMX: image.lm2:79583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79583) · [tif_color.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-43)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d7d9a70488e0fc69"></a>
## `TIFFCheckTile`

Проверьте координату (x,y,z,s) по границам изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `x` | `uint32_t` | Горизонтальная координата пикселя для выбора плитки. † |
| `y` | `uint32_t` | Вертикальная координата пикселя для выбора плитки. † |
| `z` | `uint32_t` | Координата глубины для выбора плитки объёмного изображения. † |
| `s` | `uint16_t` | Индекс плоскости отсчётов для изображения с раздельными плоскостями. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCheckTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFCheckTile`](../image.lm2#L80472):**

```lm2
image\tiff\libtiff\TIFFCheckTile(input_tif input_x input_y input_z input_s)
```

**Реализация C:** [tif_tile.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-109)

Источник: [tif_tile.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-105) · [tiffio.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:80460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80460)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5ee4b887845d9bf6"></a>
## `TIFFCheckpointDirectory`

Подобно TIFFWriteDirectory(), записывает каталог, но оставляет все structure данных в memory, чтобы их можно было записать снова. Это сделает частично записанный файл TIFF доступным для чтения до его успешного завершения/закрытия.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCheckpointDirectory ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFCheckpointDirectory`](../image.lm2#L80807):**

```lm2
image\tiff\libtiff\TIFFCheckpointDirectory(input_arg1)
```

**Реализация C:** [tif_dirwrite.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-292)

Источник: [tif_dirwrite.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-286) · [tiffio.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_dirwrite.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-292)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dbb674a8e648e521"></a>
## `TIFFCleanup`

Вспомогательная function для освобождения structure TIFF. Данная structure будет полностью освобождена, поэтому вам следует сохранить handle открытого файла и pointer на процедуру закрытия во внешних переменных перед вызовом _TIFFCleanup(), если они вам понадобятся для закрытия файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | pointer TIFF. |

```c
extern void TIFFCleanup ( TIFF * tif )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFCleanup`](../image.lm2#L81121):**

```lm2
image\tiff\libtiff\TIFFCleanup(input_tif)
```

**Реализация C:** [tif_close.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-44)

Источник: [tif_close.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-35) · [tiffio.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-384) · [Адаптер LMX: image.lm2:81114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81114)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_af73a2540ee87539"></a>
## `TIFFClientOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @char` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const: @char` | Режим открытия файла и специальные параметры режима TIFF. † |
| `arg3` | `thandle_t` | Клиентский дескриптор ввода-вывода, передаваемый функциям работы с потоком. † |
| `arg4` | `TIFFReadWriteProc` | Функция чтения байтов из клиентского потока. † |
| `arg5` | `TIFFReadWriteProc` | Функция записи байтов в клиентский поток. † |
| `arg6` | `TIFFSeekProc` | Функция изменения позиции в клиентском потоке. † |
| `arg7` | `TIFFCloseProc` | Функция закрытия клиентского потока. † |
| `arg8` | `TIFFSizeProc` | Функция получения размера клиентского потока. † |
| `arg9` | `TIFFMapFileProc` | Функция отображения клиентского файла в память. † |
| `arg10` | `TIFFUnmapFileProc` | Функция освобождения отображения клиентского файла в памяти. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFClientOpen ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFClientOpen`](../image.lm2#L79431):**

```lm2
image\tiff\libtiff\TIFFClientOpen(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10)
```

**Реализация C:** [tif_open.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-289)

Источник: [tiffio.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:79410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79410) · [tif_open.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-289)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3ef190a6aebffb71"></a>
## `TIFFClientOpenExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @char` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const: @char` | Режим открытия файла и специальные параметры режима TIFF. † |
| `arg3` | `thandle_t` | Клиентский дескриптор ввода-вывода, передаваемый функциям работы с потоком. † |
| `arg4` | `TIFFReadWriteProc` | Функция чтения байтов из клиентского потока. † |
| `arg5` | `TIFFReadWriteProc` | Функция записи байтов в клиентский поток. † |
| `arg6` | `TIFFSeekProc` | Функция изменения позиции в клиентском потоке. † |
| `arg7` | `TIFFCloseProc` | Функция закрытия клиентского потока. † |
| `arg8` | `TIFFSizeProc` | Функция получения размера клиентского потока. † |
| `arg9` | `TIFFMapFileProc` | Функция отображения клиентского файла в память. † |
| `arg10` | `TIFFUnmapFileProc` | Функция освобождения отображения клиентского файла в памяти. † |
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFClientOpenExt ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc , TIFFOpenOptions * opts )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFClientOpenExt`](../image.lm2#L79459):**

```lm2
image\tiff\libtiff\TIFFClientOpenExt(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_opts)
```

**Реализация C:** [tif_open.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-300)

Источник: [tiffio.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-551) · [Адаптер LMX: image.lm2:79436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79436) · [tif_open.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4cedcf31d41fe72"></a>
## `TIFFClientdata`

Вернуть клиентские данные открытого файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `thandle_t`.

```c
extern thandle_t TIFFClientdata ( TIFF * )
```

**Нативный результат:** `thandle_t`.

**Форма вызова [`TIFFClientdata`](../image.lm2#L80958):**

```lm2
image\tiff\libtiff\TIFFClientdata(input_arg1)
```

**Реализация C:** [tif_open.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-835)

Источник: [tif_open.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-832) · [tiffio.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-417) · [Адаптер LMX: image.lm2:80952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80952) · [tif_open.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-835)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_29dfd2be8f6a5fce"></a>
## `TIFFClose`

Закройте ранее открытый файл TIFF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | pointer TIFF. |

```c
extern void TIFFClose ( TIFF * tif )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFClose`](../image.lm2#L81127):**

```lm2
image\tiff\libtiff\TIFFClose(input_tif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

TIFFClose закрывает файл, который ранее был открыт с помощью TIFFOpen().
Все буферизованные данные сбрасываются в файл, включая содержимое текущего каталога (если оно изменено); и все ресурсы будут восстановлены.

</details>

**Реализация C:** [tif_close.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-155)

Источник: [tif_close.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-145) · [tiffio.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-385) · [Адаптер LMX: image.lm2:81114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81114)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_843d1824801f5d1f"></a>
## `TIFFComputeStrip`

Вычислите, в какой полосе находится значение (строка, выборка).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Строка изображения для выбора строки развёртки, полосы или плитки. † |
| `arg3` | `uint16_t` | Индекс плоскости отсчётов для изображения с раздельными плоскостями. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFComputeStrip ( TIFF * , uint32_t , uint16_t )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFComputeStrip`](../image.lm2#L80385):**

```lm2
image\tiff\libtiff\TIFFComputeStrip(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_strip.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-35)

Источник: [tif_strip.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-32) · [tiffio.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-566) · [Адаптер LMX: image.lm2:80375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80375) · [tif_strip.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-35)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e7ff8f0f575ff3c8"></a>
## `TIFFComputeTile`

Вычислите, в какой плитке находится значение (x,y,z,s).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `x` | `uint32_t` | Горизонтальная координата пикселя для выбора плитки. † |
| `y` | `uint32_t` | Вертикальная координата пикселя для выбора плитки. † |
| `z` | `uint32_t` | Координата глубины для выбора плитки объёмного изображения. † |
| `s` | `uint16_t` | Индекс плоскости отсчётов для изображения с раздельными плоскостями. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFComputeTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFComputeTile`](../image.lm2#L80488):**

```lm2
image\tiff\libtiff\TIFFComputeTile(input_tif input_x input_y input_z input_s)
```

**Реализация C:** [tif_tile.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-35)

Источник: [tif_tile.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-32) · [tiffio.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-557) · [Адаптер LMX: image.lm2:80476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80476)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6bf1c0aec1268038"></a>
## `TIFFCreateCustomDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const: @TIFFFieldArray` | Массив определений полей пользовательского каталога TIFF. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCreateCustomDirectory ( TIFF * , const TIFFFieldArray * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFCreateCustomDirectory`](../image.lm2#L79951):**

```lm2
image\tiff\libtiff\TIFFCreateCustomDirectory(input_arg1 input_arg2)
```

**Реализация C:** [tif_dir.c:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1742)

Источник: [tiffio.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:79944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79944) · [tif_dir.c:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1742)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_23b071c619d9eab0"></a>
## `TIFFCreateDirectory`

Настройка нового каталога. Должны ли мы автоматически вызывать TIFFWriteDirectory(), если текущий грязный?

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCreateDirectory ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFCreateDirectory`](../image.lm2#L80813):**

```lm2
image\tiff\libtiff\TIFFCreateDirectory(input_arg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вновь созданный каталог не будет существовать в файле до тех пор, пока не будет вызвана TIFFWriteDirectory(), TIFFFlush() или TIFFClose().

</details>

**Реализация C:** [tif_dir.c:1730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1730)

Источник: [tif_dir.c:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1723) · [tiffio.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-445) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_dir.c:1730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1730)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5a11271476b2fbd4"></a>
## `TIFFCreateEXIFDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCreateEXIFDirectory ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFCreateEXIFDirectory`](../image.lm2#L80818):**

```lm2
image\tiff\libtiff\TIFFCreateEXIFDirectory(input_arg1)
```

**Реализация C:** [tif_dir.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1767)

Источник: [tiffio.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_dir.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1767)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_38b3ee78405a08cc"></a>
## `TIFFCreateGPSDirectory`

Создает каталог EXIF GPS custom.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCreateGPSDirectory ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFCreateGPSDirectory`](../image.lm2#L80824):**

```lm2
image\tiff\libtiff\TIFFCreateGPSDirectory(input_arg1)
```

**Реализация C:** [tif_dir.c:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1777)

Источник: [tif_dir.c:1774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1774) · [tiffio.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-448) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_dir.c:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1777)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_20a04f8ee4e0230f"></a>
## `TIFFCurrentDirOffset`

Возвращает offset файла текущего каталога.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFCurrentDirOffset ( TIFF * )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFCurrentDirOffset`](../image.lm2#L80996):**

```lm2
image\tiff\libtiff\TIFFCurrentDirOffset(input_arg1)
```

**Реализация C:** [tif_dir.c:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2260)

Источник: [tif_dir.c:2257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2257) · [tiffio.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-437) · [Адаптер LMX: image.lm2:80990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80990) · [tif_dir.c:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2260)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_868688993e9bc2fe"></a>
## `TIFFCurrentDirectory`

Возвращает index текущего каталога.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tdir_t`.

```c
extern tdir_t TIFFCurrentDirectory ( TIFF * )
```

**Нативный результат:** `tdir_t`.

**Форма вызова [`TIFFCurrentDirectory`](../image.lm2#L80942):**

```lm2
image\tiff\libtiff\TIFFCurrentDirectory(input_arg1)
```

**Реализация C:** [tif_open.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-876)

Источник: [tif_open.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-873) · [tiffio.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-435) · [Адаптер LMX: image.lm2:80936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80936) · [tif_open.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-876)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7887e78c9af88c88"></a>
## `TIFFCurrentRow`

Возвращает текущую строку, читаемую/записываемую.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFCurrentRow ( TIFF * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFCurrentRow`](../image.lm2#L80968):**

```lm2
image\tiff\libtiff\TIFFCurrentRow(input_arg1)
```

**Реализация C:** [tif_open.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-871)

Источник: [tif_open.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-868) · [tiffio.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:80962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80962) · [tif_open.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-871)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_30d158839436359e"></a>
## `TIFFCurrentStrip`

Возвратная токовая полоса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFCurrentStrip ( TIFF * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFCurrentStrip`](../image.lm2#L80974):**

```lm2
image\tiff\libtiff\TIFFCurrentStrip(input_arg1)
```

**Реализация C:** [tif_open.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-881)

Источник: [tif_open.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-878) · [tiffio.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:80962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80962) · [tif_open.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-881)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_271b4d4a42e5ff5b"></a>
## `TIFFCurrentTile`

Вернуть текущую плитку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFCurrentTile ( TIFF * tif )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFCurrentTile`](../image.lm2#L81067):**

```lm2
image\tiff\libtiff\TIFFCurrentTile(input_tif)
```

**Реализация C:** [tif_open.c:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-886)

Источник: [tif_open.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-883) · [tiffio.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-439) · [Адаптер LMX: image.lm2:81061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81061)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b8fc4b2cb6320a09"></a>
## `TIFFDataWidth`

таблица ширины datatype тегов в файле TIFF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `TIFFDataType` | Тип данных TIFF, размер хранения которого запрашивается. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFDataWidth ( TIFFDataType )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFDataWidth`](../image.lm2#L79100):**

```lm2
image\tiff\libtiff\TIFFDataWidth(input_arg1)
```

<a id="worked-capi_b8fc4b2cb6320a09"></a>
**Пример на LMX · `TIFFDataWidth`**

Сравним результат `TIFFDataWidth` с порогом 16, включая саму границу.

```lm2
int:
    measured := image\tiff\libtiff\TIFFDataWidth(inputTIFFDataType1)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращаемый размер TIFFDataType в файле TIFF в byte

</details>

**Реализация C:** [tif_dirinfo.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-695)

Источник: [tif_dirinfo.c:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-692) · [tiffio.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:79094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79094) · [tif_dirinfo.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-695)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7f9680242e78a362"></a>
## `TIFFDefaultStripSize`

Вычислите размер полосы по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то размер полосы выбираем согласно определенной эвристике.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `request` | `uint32_t` | Запрашиваемое число строк в полосе; ноль выбирает значение библиотеки по умолчанию. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFDefaultStripSize ( TIFF * tif , uint32_t request )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFDefaultStripSize`](../image.lm2#L80131):**

```lm2
image\tiff\libtiff\TIFFDefaultStripSize(input_tif input_request)
```

**Реализация C:** [tif_strip.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-252)

Источник: [tif_strip.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-246) · [tiffio.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-413) · [Адаптер LMX: image.lm2:80122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80122)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b1cf2f88c39b7d4e"></a>
## `TIFFDefaultTileSize`

Вычислите размер плитки по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то мы выбираем размер согласно определенной эвристике.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@uint32_t` | Запрашиваемая ширина плитки на входе и скорректированная ширина или значение по умолчанию на выходе. † |
| `arg3` | `@uint32_t` | Запрашиваемая высота плитки на входе и скорректированная высота или значение по умолчанию на выходе. † |

```c
extern void TIFFDefaultTileSize ( TIFF * , uint32_t * , uint32_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFDefaultTileSize`](../image.lm2#L79965):**

```lm2
image\tiff\libtiff\TIFFDefaultTileSize(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_tile.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-260)

Источник: [tif_tile.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-254) · [tiffio.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-414) · [Адаптер LMX: image.lm2:79956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79956) · [tif_tile.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-260)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3f451298305ee3fb"></a>
## `TIFFDeferStrileArrayWriting`

Это расширенная function записи, которую необходимо использовать в определенной последовательности и обычно вместе с TIFFForceStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — изменить расположение array [Strip/Tile][Offsets/ByteCounts] в файле. Точнее, при вызове TIFFWriteCheck() записи тегов для этих array будут записаны с type = count = offset = 0 в качестве временного значения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFDeferStrileArrayWriting ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFDeferStrileArrayWriting`](../image.lm2#L80833):**

```lm2
image\tiff\libtiff\TIFFDeferStrileArrayWriting(input_arg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его эффект действителен только для текущего каталога и до первого вызова TIFFWriteDirectory() и будет сброшен при смене каталога.

Типичная последовательность вызовов:
TIFFOpen() [ TIFFCreateDirectory(tif) ] Установить field с вызовами TIFFSetField(tif, ...) TIFFDeferStrileArrayWriting(tif) TIFFWriteCheck(tif, ...) TIFFWriteDirectory(tif) ... потенциально создать другие каталоги и вернуться в указанный выше каталог TIFFForceStrileArrayWriting(tif): создать array в конце файла

Возвращает 1 в случае успеха и 0 в противном случае.

</details>

**Реализация C:** [tif_dirwrite.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-268)

Источник: [tif_dirwrite.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-243) · [tiffio.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_dirwrite.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-268)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e592f8646a758913"></a>
## `TIFFError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @char` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg2` | `const: @char` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFError ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_error.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-46)

Источник: [tiffio.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-498) · [Описание LMX: knowledge_extra_libtiff.lmx:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-89) · [tif_error.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-46)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_44446e60d02774c0"></a>
## `TIFFErrorExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `thandle_t` | Клиентский дескриптор, передаваемый расширенному обработчику диагностики. † |
| `arg2` | `const: @char` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg3` | `const: @char` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFErrorExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFErrorExt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_error.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-63)

Источник: [tiffio.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-500) · [Описание LMX: knowledge_extra_libtiff.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-90) · [tif_error.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-63)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_41497ac628389a63"></a>
## `TIFFErrorExtR`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const: @char` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg3` | `const: @char` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFErrorExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFErrorExtR`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_error.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-107)

Источник: [tiffio.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-513) · [Описание LMX: knowledge_extra_libtiff.lmx:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-91) · [tif_error.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b679ebb18f145e9c"></a>
## `TIFFFdOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Уже открытый файловый дескриптор для ввода и вывода TIFF. † |
| `arg2` | `const: @char` | Имя файла, сохраняемое для диагностики TIFF. † |
| `arg3` | `const: @char` | Режим доступа к файлу и специальные параметры открытия TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFFdOpen ( int , const char * , const char * )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFFdOpen`](../image.lm2#L79530):**

```lm2
image\tiff\libtiff\TIFFFdOpen(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [tif_unix.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-210) · [tif_win32.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-209)

Источник: [tiffio.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:79522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79522)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_409086e7d13acead"></a>
## `TIFFFdOpenExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Уже открытый файловый дескриптор для ввода и вывода TIFF. † |
| `arg2` | `const: @char` | Имя файла, сохраняемое для диагностики TIFF. † |
| `arg3` | `const: @char` | Режим доступа к файлу и специальные параметры открытия TIFF. † |
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFFdOpenExt ( int , const char * , const char * , TIFFOpenOptions * opts )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFFdOpenExt`](../image.lm2#L79545):**

```lm2
image\tiff\libtiff\TIFFFdOpenExt(input_arg1 input_arg2 input_arg3 input_opts)
```

**Реализация C — варианты исходников:** [tif_unix.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-215) · [tif_win32.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-214)

Источник: [tiffio.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-545) · [Адаптер LMX: image.lm2:79535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79535)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5b670b232d17c9f4"></a>
## `TIFFFieldDataType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `TIFFDataType`.

```c
extern TIFFDataType TIFFFieldDataType ( const TIFFField * )
```

**Нативный результат:** `TIFFDataType`.

**Форма вызова [`TIFFFieldDataType`](../image.lm2#L81164):**

```lm2
image\tiff\libtiff\TIFFFieldDataType(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-959)

Источник: [tiffio.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:81159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81159) · [tif_dirinfo.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-959)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_23a61b4e5c0db6ca"></a>
## `TIFFFieldIsAnonymous`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldIsAnonymous ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldIsAnonymous`](../image.lm2#L81182):**

```lm2
image\tiff\libtiff\TIFFFieldIsAnonymous(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-967)

Источник: [tiffio.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-367) · [Адаптер LMX: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81177) · [tif_dirinfo.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-967)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_913e1579e5066dd2"></a>
## `TIFFFieldName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * TIFFFieldName ( const TIFFField * )
```

**Нативный результат:** `const char *`.

**Форма вызова [`TIFFFieldName`](../image.lm2#L81173):**

```lm2
image\tiff\libtiff\TIFFFieldName(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-957)

Источник: [tiffio.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-356) · [Адаптер LMX: image.lm2:81168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81168) · [tif_dirinfo.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-957)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8489bb758c25b9d5"></a>
## `TIFFFieldPassCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldPassCount ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldPassCount`](../image.lm2#L81187):**

```lm2
image\tiff\libtiff\TIFFFieldPassCount(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-961)

Источник: [tiffio.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81177) · [tif_dirinfo.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-961)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0c2100868675643c"></a>
## `TIFFFieldReadCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldReadCount ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldReadCount`](../image.lm2#L81192):**

```lm2
image\tiff\libtiff\TIFFFieldReadCount(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-963)

Источник: [tiffio.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81177) · [tif_dirinfo.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-963)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5230f1cf4da420d7"></a>
## `TIFFFieldSetGetCountSize`

Возвращает размер parameter count функций TIFFSetField() и TIFFGetField(), а также, если это необходимо: 0=none, 2=uint16_t, 4=uint32_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldSetGetCountSize ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldSetGetCountSize`](../image.lm2#L81199):**

```lm2
image\tiff\libtiff\TIFFFieldSetGetCountSize(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-815)

Источник: [tif_dirinfo.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-811) · [tiffio.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-364) · [Адаптер LMX: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81177) · [tif_dirinfo.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-815)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e14f409ed493cebb"></a>
## `TIFFFieldSetGetSize`

Возвращает размер внутренней памяти TIFFSetGetFieldType в byte. TIFFSetField() и TIFFGetField() должны предоставить соответствующий parameter. Заменяет внутренние function _TIFFDataSize() и _TIFFSetGetFieldSize() на доступную теперь внешнюю function TIFFFieldSetGetSize().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldSetGetSize ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldSetGetSize`](../image.lm2#L81207):**

```lm2
image\tiff\libtiff\TIFFFieldSetGetSize(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-731)

Источник: [tif_dirinfo.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-725) · [tiffio.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-362) · [Адаптер LMX: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81177) · [tif_dirinfo.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-731)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a32cf226c4f86d2c"></a>
## `TIFFFieldTag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFFieldTag ( const TIFFField * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFFieldTag`](../image.lm2#L81221):**

```lm2
image\tiff\libtiff\TIFFFieldTag(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-955)

Источник: [tiffio.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-355) · [Адаптер LMX: image.lm2:81216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81216) · [tif_dirinfo.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-955)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2fc87dccb6479729"></a>
## `TIFFFieldWithName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const: @char` | Имя зарегистрированного поля TIFF для поиска. † |

**Тип результата LMX:** `const: @TIFFField`.

```c
extern const TIFFField * TIFFFieldWithName ( TIFF * , const char * )
```

**Нативный результат:** `const TIFFField *`.

**Форма вызова [`TIFFFieldWithName`](../image.lm2#L79786):**

```lm2
image\tiff\libtiff\TIFFFieldWithName(input_arg1 input_arg2)
```

**Реализация C:** [tif_dirinfo.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-944)

Источник: [tiffio.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-353) · [Адаптер LMX: image.lm2:79779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79779) · [tif_dirinfo.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-944)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1945b6f1842bfd18"></a>
## `TIFFFieldWithTag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |

**Тип результата LMX:** `const: @TIFFField`.

```c
extern const TIFFField * TIFFFieldWithTag ( TIFF * , uint32_t )
```

**Нативный результат:** `const TIFFField *`.

**Форма вызова [`TIFFFieldWithTag`](../image.lm2#L80082):**

```lm2
image\tiff\libtiff\TIFFFieldWithTag(input_arg1 input_arg2)
```

**Реализация C:** [tif_dirinfo.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-933)

Источник: [tiffio.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-352) · [Адаптер LMX: image.lm2:80075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80075) · [tif_dirinfo.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-933)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_08a1474bca012659"></a>
## `TIFFFieldWriteCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldWriteCount ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldWriteCount`](../image.lm2#L81212):**

```lm2
image\tiff\libtiff\TIFFFieldWriteCount(input_arg1)
```

**Реализация C:** [tif_dirinfo.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-965)

Источник: [tiffio.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-360) · [Адаптер LMX: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81177) · [tif_dirinfo.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-965)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_90a5af98a126e695"></a>
## `TIFFFileName`

Вернуть имя открытого файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * TIFFFileName ( TIFF * )
```

**Нативный результат:** `const char *`.

**Форма вызова [`TIFFFileName`](../image.lm2#L80795):**

```lm2
image\tiff\libtiff\TIFFFileName(input_arg1)
```

**Реализация C:** [tif_open.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-805)

Источник: [tif_open.c:802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-802) · [tiffio.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:80789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80789) · [tif_open.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-805)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8529c80af56ed092"></a>
## `TIFFFileno`

Возвращает descriptor ввода-вывода открытого файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFileno ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFileno`](../image.lm2#L80839):**

```lm2
image\tiff\libtiff\TIFFFileno(input_arg1)
```

<a id="worked-capi_8529c80af56ed092"></a>
**Пример на LMX · `TIFFFileno`**

Файл TIFF открыт через файловый дескриптор `original`. Проверим, какой дескриптор связан с объектом `tiff`.

```lm2
int:
    descriptor := image\tiff\libtiff\TIFFFileno(tiff)
    sameFileDescriptor := descriptor = original
```

Если после открытия дескриптор не меняли, получим исходный номер и `sameFileDescriptor` будет равно 1.

**Реализация C:** [tif_open.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-820)

Источник: [tif_open.c:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-817) · [tiffio.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-415) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_open.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-820)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_76e0c4e696c94d70"></a>
## `TIFFFindCODEC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Идентификатор схемы сжатия TIFF. † |

**Тип результата LMX:** `const: @TIFFCodec`.

```c
extern const TIFFCodec * TIFFFindCODEC ( uint16_t )
```

**Нативный результат:** `const TIFFCodec *`.

**Форма вызова [`TIFFFindCODEC`](../image.lm2#L81336):**

```lm2
image\tiff\libtiff\TIFFFindCODEC(input_arg1)
```

**Реализация C:** [tif_compress.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-214)

Источник: [tiffio.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-316) · [Адаптер LMX: image.lm2:81331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81331) · [tif_compress.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-214)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_bf185ab1a2612a30"></a>
## `TIFFFindField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |
| `arg3` | `TIFFDataType` | Требуемый тип данных поля TIFF либо TIFF_ANY для любого типа. † |

**Тип результата LMX:** `const: @TIFFField`.

```c
extern const TIFFField * TIFFFindField ( TIFF * , uint32_t , TIFFDataType )
```

**Нативный результат:** `const TIFFField *`.

**Форма вызова [`TIFFFindField`](../image.lm2#L80187):**

```lm2
image\tiff\libtiff\TIFFFindField(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_dirinfo.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-881)

Источник: [tiffio.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:80178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80178) · [tif_dirinfo.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-881)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f6195af5dbe83e48"></a>
## `TIFFFlush`

Библиотека TIFF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFlush ( TIFF * tif )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFlush`](../image.lm2#L81015):**

```lm2
image\tiff\libtiff\TIFFFlush(input_tif)
```

<a id="worked-capi_f6195af5dbe83e48"></a>
**Пример на LMX · `TIFFFlush`**

Сверим ответ `TIFFFlush` с контрольным значением `expected` того же типа.

```lm2
int: observed := image\tiff\libtiff\TIFFFlush(tif), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tif_flush.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-30)

Источник: [tif_flush.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-25) · [tiffio.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-386) · [Адаптер LMX: image.lm2:81009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81009)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_559f8fa69fd607f2"></a>
## `TIFFFlushData`

Сбросить буферизованные данные в файл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFlushData ( TIFF * tif )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFlushData`](../image.lm2#L81021):**

```lm2
image\tiff\libtiff\TIFFFlushData(input_tif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Фрэнк Вармердам'2000: Я изменил это, чтобы возвращать 1, если TIFF_BEENWRITING не установлен, так что TIFFFlush() продолжит запись каталога.
В документации говорится, что возврат 1 является индикатором ошибки, но отсутствие записи не является ошибкой.  Надеюсь, это не создаст проблем для других людей.

</details>

**Реализация C:** [tif_flush.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-146)

Источник: [tif_flush.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-137) · [tiffio.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-387) · [Адаптер LMX: image.lm2:81009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81009)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b15fa1d0e83e876a"></a>
## `TIFFForceStrileArrayWriting`

Это расширенная function записи, которую необходимо использовать в определенной последовательности и вместе с TIFFDeferStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — принудительно записать array [Strip/Tile][Offsets/ByteCounts] в конец файла, когда они еще не были перезаписаны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFForceStrileArrayWriting ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFForceStrileArrayWriting`](../image.lm2#L80847):**

```lm2
image\tiff\libtiff\TIFFForceStrileArrayWriting(input_arg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Типичная последовательность вызовов:
TIFFOpen() [ TIFFCreateDirectory(tif) ] Установить field с вызовами TIFFSetField(tif, ...) TIFFDeferStrileArrayWriting(tif) TIFFWriteCheck(tif, ...) TIFFWriteDirectory(tif) ... потенциально создать другие каталоги и вернуться в указанный выше каталог TIFFForceStrileArrayWriting(tif)

Возвращает 1 в случае успеха и 0 в противном случае.

</details>

**Реализация C:** [tif_flush.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-76)

Источник: [tif_flush.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-57) · [tiffio.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_flush.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-76)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8689ece2a64e6379"></a>
## `TIFFFreeDirectory`

Освободите storage, связанное с каталогом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

```c
extern void TIFFFreeDirectory ( TIFF * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFFreeDirectory`](../image.lm2#L81005):**

```lm2
image\tiff\libtiff\TIFFFreeDirectory(input_arg1)
```

**Реализация C:** [tif_dir.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1659)

Источник: [tif_dir.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1656) · [tiffio.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-444) · [Адаптер LMX: image.lm2:81000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81000) · [tif_dir.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1659)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4cf7b52b520f4da9"></a>
## `TIFFGetBitRevTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Ненулевое значение выбирает таблицу обращения порядка битов; ноль выбирает тождественную таблицу. † |

**Тип результата LMX:** `const: @uchar`.

```c
extern const unsigned char * TIFFGetBitRevTable ( int )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`TIFFGetBitRevTable`](../image.lm2#L79378):**

```lm2
image\tiff\libtiff\TIFFGetBitRevTable(input_arg1)
```

**Реализация C:** [tif_swab.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-305)

Источник: [tiffio.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-603) · [Адаптер LMX: image.lm2:79373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79373) · [tif_swab.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-305)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2086fcb9db45882b"></a>
## `TIFFGetClientInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const: @char` | Имя записи клиентских данных данного дескриптора TIFF. † |

**Тип результата LMX:** `@`.

```c
extern void * TIFFGetClientInfo ( TIFF * , const char * )
```

**Нативный результат:** `void *`.

**Форма вызова [`TIFFGetClientInfo`](../image.lm2#L79775):**

```lm2
image\tiff\libtiff\TIFFGetClientInfo(input_arg1 input_arg2)
```

**Реализация C:** [tif_extension.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-64)

Источник: [tiffio.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-381) · [Адаптер LMX: image.lm2:79768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79768) · [tif_extension.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-64)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_187370964aacabcd"></a>
## `TIFFGetCloseProc`

Возвращает pointer на method закрытия файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFCloseProc`.

```c
extern TIFFCloseProc TIFFGetCloseProc ( TIFF * )
```

**Нативный результат:** `TIFFCloseProc`.

**Форма вызова [`TIFFGetCloseProc`](../image.lm2#L80729):**

```lm2
image\tiff\libtiff\TIFFGetCloseProc(input_arg1)
```

**Реализация C:** [tif_open.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-934)

Источник: [tif_open.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-931) · [tiffio.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-430) · [Адаптер LMX: image.lm2:80723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80723) · [tif_open.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-934)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_581ba05e313b9013"></a>
## `TIFFGetConfiguredCODECs`

Получить список настроенных кодеков, как встроенных, так и зарегистрированных пользователем. Вызывающая сторона несет ответственность за освобождение этой structure.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@TIFFCodec`.

```c
extern TIFFCodec * TIFFGetConfiguredCODECs ( void )
```

**Результат:** возвращает array record TIFFCodec (последняя record должна быть NULL) или NULL, если function не удалась.

**Форма вызова [`TIFFGetConfiguredCODECs`](../image.lm2#L80710):**

```lm2
image\tiff\libtiff\TIFFGetConfiguredCODECs()
```

**Реализация C:** [tif_compress.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-285)

Источник: [tif_compress.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-277) · [tiffio.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-320) · [Адаптер LMX: image.lm2:80702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80702)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2b008a5394fb44b1"></a>
## `TIFFGetField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tag` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
extern int TIFFGetField ( TIFF * tif , uint32_t tag , ... )
```

**Нативный результат:** `int`.

**Форма вызова `TIFFGetField`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_dir.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1607)

Источник: [tiffio.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-388) · [Описание LMX: knowledge_extra_libtiff.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-123)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4fcd502ccb905ce"></a>
## `TIFFGetFieldDefaulted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tag` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
extern int TIFFGetFieldDefaulted ( TIFF * tif , uint32_t tag , ... )
```

**Нативный результат:** `int`.

**Форма вызова `TIFFGetFieldDefaulted`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_aux.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=ru#line-477)

Источник: [tiffio.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-390) · [Описание LMX: knowledge_extra_libtiff.lmx:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-124)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_137116ccc523adf8"></a>
## `TIFFGetMapFileProc`

Возвращает pointer на method отображения memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFMapFileProc`.

```c
extern TIFFMapFileProc TIFFGetMapFileProc ( TIFF * )
```

**Нативный результат:** `TIFFMapFileProc`.

**Форма вызова [`TIFFGetMapFileProc`](../image.lm2#L80739):**

```lm2
image\tiff\libtiff\TIFFGetMapFileProc(input_arg1)
```

**Реализация C:** [tif_open.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-944)

Источник: [tif_open.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-941) · [tiffio.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-432) · [Адаптер LMX: image.lm2:80733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80733) · [tif_open.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-944)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d3fb917aa6d28da6"></a>
## `TIFFGetMaxCompressionRatio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFGetMaxCompressionRatio ( TIFF * tif )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetMaxCompressionRatio`](../image.lm2#L81076):**

```lm2
image\tiff\libtiff\TIFFGetMaxCompressionRatio(input_tif)
```

**Реализация C:** [tif_compress.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-195)

Источник: [tiffio.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81071)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2ddc4c296b2d696d"></a>
## `TIFFGetMode`

Вернитесь в режим чтения/записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFGetMode ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFGetMode`](../image.lm2#L80853):**

```lm2
image\tiff\libtiff\TIFFGetMode(input_arg1)
```

**Реализация C:** [tif_open.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-850)

Источник: [tif_open.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-847) · [tiffio.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-419) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_open.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-850)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cdc2701fa9b2720b"></a>
## `TIFFGetReadProc`

Возвращает pointer на method чтения файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFReadWriteProc`.

```c
extern TIFFReadWriteProc TIFFGetReadProc ( TIFF * )
```

**Нативный результат:** `TIFFReadWriteProc`.

**Форма вызова [`TIFFGetReadProc`](../image.lm2#L80749):**

```lm2
image\tiff\libtiff\TIFFGetReadProc(input_arg1)
```

**Реализация C:** [tif_open.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-919)

Источник: [tif_open.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-916) · [tiffio.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-427) · [Адаптер LMX: image.lm2:80743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80743) · [tif_open.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-919)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c19e78d8cd579d7f"></a>
## `TIFFGetSeekProc`

Возвращает pointer на method поиска файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFSeekProc`.

```c
extern TIFFSeekProc TIFFGetSeekProc ( TIFF * )
```

**Нативный результат:** `TIFFSeekProc`.

**Форма вызова [`TIFFGetSeekProc`](../image.lm2#L80765):**

```lm2
image\tiff\libtiff\TIFFGetSeekProc(input_arg1)
```

<a id="worked-capi_c19e78d8cd579d7f"></a>
**Пример на LMX · `TIFFGetSeekProc`**

Соберём входные данные для `TIFFGetSeekProc` в одном описании метода.

```lm2
ReadTIFFGetSeekProc:
    @image\tiff\libtiff\TIFF: inputTIFF1
    return: image\tiff\libtiff\TIFFSeekProc
    run:
        return: image\tiff\libtiff\TIFFGetSeekProc(inputTIFF1)
```

При вызове `run` получим значение типа `TIFFSeekProc`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [tif_open.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-929)

Источник: [tif_open.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-926) · [tiffio.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-429) · [Адаптер LMX: image.lm2:80759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80759) · [tif_open.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-929)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_792bd1bd025a65c6"></a>
## `TIFFGetSizeProc`

Возвращает pointer на method запроса размера файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFSizeProc`.

```c
extern TIFFSizeProc TIFFGetSizeProc ( TIFF * )
```

**Нативный результат:** `TIFFSizeProc`.

**Форма вызова [`TIFFGetSizeProc`](../image.lm2#L80775):**

```lm2
image\tiff\libtiff\TIFFGetSizeProc(input_arg1)
```

**Реализация C:** [tif_open.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-939)

Источник: [tif_open.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-936) · [tiffio.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-431) · [Адаптер LMX: image.lm2:80769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80769) · [tif_open.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-939)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_415a7315472816f7"></a>
## `TIFFGetStrileByteCount`

Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strile` | `uint32_t` | Индекс полосы или плитки, для которой запрашивается число байтов или смещение в файле. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileByteCount ( TIFF * tif , uint32_t strile )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetStrileByteCount`](../image.lm2#L80143):**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCount(input_tif input_strile)
```

<a id="worked-capi_415a7315472816f7"></a>
**Пример на LMX · `TIFFGetStrileByteCount`**

Сравним результат `TIFFGetStrileByteCount` с порогом 16, включая саму границу.

```lm2
uint64_t: measured := image\tiff\libtiff\TIFFGetStrileByteCount(tif strile)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [tif_dirread.c:8524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8524)

Источник: [tif_dirread.c:8522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8522) · [tiffio.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-606) · [Адаптер LMX: image.lm2:80135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4f686f54d79ca21"></a>
## `TIFFGetStrileByteCountWithErr`

Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strile` | `uint32_t` | Индекс полосы или плитки, для которой запрашивается число байтов или смещение в файле. † |
| `pbErr` | `@int` | Выходной признак ошибки чтения метаданных полосы или плитки. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileByteCountWithErr ( TIFF * tif , uint32_t strile , int * pbErr )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetStrileByteCountWithErr`](../image.lm2#L80329):**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCountWithErr(input_tif input_strile input_pbErr)
```

**Реализация C:** [tif_dirread.c:8531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8531)

Источник: [tif_dirread.c:8529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8529) · [tiffio.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-609) · [Адаптер LMX: image.lm2:80319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80319)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7875a8ce1a075a56"></a>
## `TIFFGetStrileOffset`

Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strile` | `uint32_t` | Индекс полосы или плитки, для которой запрашивается число байтов или смещение в файле. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileOffset ( TIFF * tif , uint32_t strile )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetStrileOffset`](../image.lm2#L80150):**

```lm2
image\tiff\libtiff\TIFFGetStrileOffset(input_tif input_strile)
```

<a id="worked-capi_7875a8ce1a075a56"></a>
**Пример на LMX · `TIFFGetStrileOffset`**

Сверим ответ `TIFFGetStrileOffset` с контрольным значением `expected` того же типа.

```lm2
uint64_t: observed := image\tiff\libtiff\TIFFGetStrileOffset(tif strile)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tif_dirread.c:8507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8507)

Источник: [tif_dirread.c:8505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8505) · [tiffio.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-605) · [Адаптер LMX: image.lm2:80135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4d8378c3f655c3c"></a>
## `TIFFGetStrileOffsetWithErr`

Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strile` | `uint32_t` | Индекс полосы или плитки, для которой запрашивается число байтов или смещение в файле. † |
| `pbErr` | `@int` | Выходной признак ошибки чтения метаданных полосы или плитки. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileOffsetWithErr ( TIFF * tif , uint32_t strile , int * pbErr )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetStrileOffsetWithErr`](../image.lm2#L80337):**

```lm2
image\tiff\libtiff\TIFFGetStrileOffsetWithErr(input_tif input_strile input_pbErr)
```

**Реализация C:** [tif_dirread.c:8514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8514)

Источник: [tif_dirread.c:8512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8512) · [tiffio.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-607) · [Адаптер LMX: image.lm2:80319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80319)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1b9d32b0a518e2f2"></a>
## `TIFFGetTagListCount`

* Материалы, связанные с обработкой тегов и созданием пользовательских тегов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFGetTagListCount ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFGetTagListCount`](../image.lm2#L80859):**

```lm2
image\tiff\libtiff\TIFFGetTagListCount(input_arg1)
```

<a id="worked-capi_1b9d32b0a518e2f2"></a>
**Пример на LMX · `TIFFGetTagListCount`**

Сравним результат `TIFFGetTagListCount` с порогом 16, включая саму границу.

```lm2
int:
    measured := image\tiff\libtiff\TIFFGetTagListCount(inputTIFF1)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Библиотека TIFF.

Различные процедуры поддерживают внешнее расширение набора тегов и другие возможности расширения приложения.

</details>

**Реализация C:** [tif_extension.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-34)

Источник: [tif_extension.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-25) · [tiffio.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-335) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tiffio.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-338) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_extension.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-34)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6e8a6abc74f90ea2"></a>
## `TIFFGetTagListEntry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tag_index` | `int` | Индекс записи тега в списке тегов каталога. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFGetTagListEntry ( TIFF * , int tag_index )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFGetTagListEntry`](../image.lm2#L79817):**

```lm2
image\tiff\libtiff\TIFFGetTagListEntry(input_arg1 input_tag_index)
```

**Реализация C:** [tif_extension.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-42)

Источник: [tiffio.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-339) · [Адаптер LMX: image.lm2:79810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79810) · [tif_extension.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-42)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f9b37096c068f4b2"></a>
## `TIFFGetUnmapFileProc`

Возвращает pointer на method разображения memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFUnmapFileProc`.

```c
extern TIFFUnmapFileProc TIFFGetUnmapFileProc ( TIFF * )
```

**Нативный результат:** `TIFFUnmapFileProc`.

**Форма вызова [`TIFFGetUnmapFileProc`](../image.lm2#L80785):**

```lm2
image\tiff\libtiff\TIFFGetUnmapFileProc(input_arg1)
```

**Реализация C:** [tif_open.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-949)

Источник: [tif_open.c:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-946) · [tiffio.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-433) · [Адаптер LMX: image.lm2:80779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80779) · [tif_open.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-949)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e431c40c18f4fcd4"></a>
## `TIFFGetVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
extern const char * TIFFGetVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`TIFFGetVersion`](../image.lm2#L80699):**

```lm2
image\tiff\libtiff\TIFFGetVersion()
```

<a id="worked-capi_e431c40c18f4fcd4"></a>
**Пример на LMX · `TIFFGetVersion`**

Сохраним адрес, возвращённый `TIFFGetVersion`, и проверим его перед обращением к данным.

```lm2
const: @char: address := image\tiff\libtiff\TIFFGetVersion()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [tif_version.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_version.c&lang=ru#line-28)

Источник: [tiffio.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-314) · [Адаптер LMX: image.lm2:80694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80694)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d7db1f3e93a3fddb"></a>
## `TIFFGetWriteProc`

Возвращает pointer на method записи файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFReadWriteProc`.

```c
extern TIFFReadWriteProc TIFFGetWriteProc ( TIFF * )
```

**Нативный результат:** `TIFFReadWriteProc`.

**Форма вызова [`TIFFGetWriteProc`](../image.lm2#L80755):**

```lm2
image\tiff\libtiff\TIFFGetWriteProc(input_arg1)
```

<a id="worked-capi_d7db1f3e93a3fddb"></a>
**Пример на LMX · `TIFFGetWriteProc`**

Соберём входные данные для `TIFFGetWriteProc` в одном описании метода.

```lm2
ReadTIFFGetWriteProc:
    @image\tiff\libtiff\TIFF: inputTIFF1
    return: image\tiff\libtiff\TIFFReadWriteProc
    run:
        return: image\tiff\libtiff\TIFFGetWriteProc(inputTIFF1)
```

При вызове `run` получим значение типа `TIFFReadWriteProc`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [tif_open.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-924)

Источник: [tif_open.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-921) · [tiffio.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-428) · [Адаптер LMX: image.lm2:80743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80743) · [tif_open.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-924)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_afdb2f613c7e81d6"></a>
## `TIFFIsBigEndian`

Возвращает ненулевое значение, если данный файл был записан в порядке обратного байта.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsBigEndian ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsBigEndian`](../image.lm2#L80865):**

```lm2
image\tiff\libtiff\TIFFIsBigEndian(input_arg1)
```

**Реализация C:** [tif_open.c:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-906)

Источник: [tif_open.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-903) · [tiffio.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-425) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_open.c:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-906)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_155e1eadb483a51f"></a>
## `TIFFIsBigTIFF`

Возвращает ненулевое значение, если данный файл имеет стиль BigTIFF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsBigTIFF ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsBigTIFF`](../image.lm2#L80871):**

```lm2
image\tiff\libtiff\TIFFIsBigTIFF(input_arg1)
```

**Реализация C:** [tif_open.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-914)

Источник: [tif_open.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-911) · [tiffio.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-426) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_open.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-914)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c64e1b49f4c3aff0"></a>
## `TIFFIsByteSwapped`

Возвращайте ненулевое значение, если в файле есть данные с перестановкой byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsByteSwapped ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsByteSwapped`](../image.lm2#L80877):**

```lm2
image\tiff\libtiff\TIFFIsByteSwapped(input_arg1)
```

**Реализация C:** [tif_open.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-891)

Источник: [tif_open.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-888) · [tiffio.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-422) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_open.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-891)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f0701bb764382ae6"></a>
## `TIFFIsCODECConfigured`

Проверяем, есть ли у нас рабочий кодек для конкретной схемы кодирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Идентификатор схемы сжатия TIFF. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsCODECConfigured ( uint16_t )
```

**Результат:** возвращает 1, если кодек настроен и работает. В противном случае будет возвращен 0.

**Форма вызова [`TIFFIsCODECConfigured`](../image.lm2#L81327):**

```lm2
image\tiff\libtiff\TIFFIsCODECConfigured(input_arg1)
```

**Реализация C:** [tif_codec.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=ru#line-146)

Источник: [tif_codec.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=ru#line-139) · [tiffio.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-319) · [Адаптер LMX: image.lm2:81320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81320) · [tif_codec.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=ru#line-146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c92fe91053e52bbf"></a>
## `TIFFIsMSB2LSB`

Возвращает ненулевое значение, если данные возвращаются в порядке bit от MSB до LSB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsMSB2LSB ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsMSB2LSB`](../image.lm2#L80883):**

```lm2
image\tiff\libtiff\TIFFIsMSB2LSB(input_arg1)
```

**Реализация C:** [tif_open.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-901)

Источник: [tif_open.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-898) · [tiffio.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-424) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_open.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-901)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_79772dcd77b41f63"></a>
## `TIFFIsTiled`

Возвращает ненулевое значение, если файл организован в виде плиток; ноль, если они организованы в виде полос.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsTiled ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsTiled`](../image.lm2#L80889):**

```lm2
image\tiff\libtiff\TIFFIsTiled(input_arg1)
```

<a id="worked-capi_79772dcd77b41f63"></a>
**Пример на LMX · `TIFFIsTiled`**

Сохраним ответ `TIFFIsTiled` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0, flag := image\tiff\libtiff\TIFFIsTiled(inputTIFF1)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [tif_open.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-866)

Источник: [tif_open.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-862) · [tiffio.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-421) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_open.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-866)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_acbd6252251b79e4"></a>
## `TIFFIsUpSampled`

Возвращайте ненулевое значение, если данные возвращаются с повышенной выборкой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsUpSampled ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsUpSampled`](../image.lm2#L80895):**

```lm2
image\tiff\libtiff\TIFFIsUpSampled(input_arg1)
```

**Реализация C:** [tif_open.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-896)

Источник: [tif_open.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-893) · [tiffio.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-423) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_open.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-896)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_86ece1600e0f5b9e"></a>
## `TIFFLastDirectory`

Возвращает указание того, находимся ли мы в последнем каталоге файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFLastDirectory ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFLastDirectory`](../image.lm2#L80901):**

```lm2
image\tiff\libtiff\TIFFLastDirectory(input_arg1)
```

**Реализация C:** [tif_dir.c:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2266)

Источник: [tif_dir.c:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2262) · [tiffio.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-449) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_dir.c:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2266)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ecc289faeb7dc23e"></a>
## `TIFFMergeFieldInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const: @[]TIFFFieldInfo` | Массив дополнительных определений полей TIFF для регистрации. † |
| `arg3` | `uint32_t` | Количество определений полей в info. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFMergeFieldInfo ( TIFF * , const TIFFFieldInfo [ ] , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFMergeFieldInfo`](../image.lm2#L79751):**

```lm2
image\tiff\libtiff\TIFFMergeFieldInfo(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_dirinfo.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-1244)

Источник: [tiffio.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-666) · [Адаптер LMX: image.lm2:79742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79742) · [tif_dirinfo.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-1244)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c3255f8fc70ac1b8"></a>
## `TIFFNumberOfDirectories`

Подсчитайте количество каталогов в файле.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tdir_t`.

```c
extern tdir_t TIFFNumberOfDirectories ( TIFF * )
```

**Нативный результат:** `tdir_t`.

**Форма вызова [`TIFFNumberOfDirectories`](../image.lm2#L80948):**

```lm2
image\tiff\libtiff\TIFFNumberOfDirectories(input_arg1)
```

**Реализация C:** [tif_dir.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2069)

Источник: [tif_dir.c:2066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2066) · [tiffio.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:80936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80936) · [tif_dir.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2069)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d4b9df1ecb67ba36"></a>
## `TIFFNumberOfStrips`

Вычислите, сколько полосок в изображении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFNumberOfStrips ( TIFF * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFNumberOfStrips`](../image.lm2#L80980):**

```lm2
image\tiff\libtiff\TIFFNumberOfStrips(input_arg1)
```

**Реализация C:** [tif_strip.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-76)

Источник: [tif_strip.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-73) · [tiffio.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-567) · [Адаптер LMX: image.lm2:80962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80962) · [tif_strip.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-76)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_fe0f060a176adfa4"></a>
## `TIFFNumberOfTiles`

Вычислите, сколько плиток в изображении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFNumberOfTiles ( TIFF * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFNumberOfTiles`](../image.lm2#L80986):**

```lm2
image\tiff\libtiff\TIFFNumberOfTiles(input_arg1)
```

**Реализация C:** [tif_tile.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-146)

Источник: [tif_tile.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-143) · [tiffio.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:80962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80962) · [tif_tile.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_14f3b07949f990f4"></a>
## `TIFFOpen`

Откройте файл TIFF для чтения/записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @char` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const: @char` | Режим открытия файла и специальные параметры режима TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFOpen ( const char * , const char * )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFOpen`](../image.lm2#L79368):**

```lm2
image\tiff\libtiff\TIFFOpen(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [tif_unix.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-233) · [tif_win32.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-246)

Источник: [tif_unix.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-230) · [tiffio.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-537) · [Адаптер LMX: image.lm2:79361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79361) · [tif_unix.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e1a1dc5ee55ded25"></a>
## `TIFFOpenExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @char` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const: @char` | Режим открытия файла и специальные параметры режима TIFF. † |
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFOpenExt ( const char * , const char * , TIFFOpenOptions * opts )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFOpenExt`](../image.lm2#L79405):**

```lm2
image\tiff\libtiff\TIFFOpenExt(input_arg1 input_arg2 input_opts)
```

**Реализация C — варианты исходников:** [tif_unix.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-238) · [tif_win32.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-251)

Источник: [tiffio.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-538) · [Адаптер LMX: image.lm2:79397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79397) · [tif_unix.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-238)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cc2c2737f00f8acd"></a>
## `TIFFOpenOptionsAlloc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@TIFFOpenOptions`.

```c
extern TIFFOpenOptions * TIFFOpenOptionsAlloc ( void )
```

**Нативный результат:** `TIFFOpenOptions *`.

**Форма вызова [`TIFFOpenOptionsAlloc`](../image.lm2#L80718):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsAlloc()
```

**Реализация C:** [tif_open.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-80)

Источник: [tiffio.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:80713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80713)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0d93ccd814d07697"></a>
## `TIFFOpenOptionsFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |

```c
extern void TIFFOpenOptionsFree ( TIFFOpenOptions * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsFree`](../image.lm2#L81145):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsFree(input_arg1)
```

**Реализация C:** [tif_open.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-87)

Источник: [tiffio.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-518) · [Адаптер LMX: image.lm2:81141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81141) · [tif_open.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-87)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b6ed0ba09abd0ae8"></a>
## `TIFFOpenOptionsSetErrorHandlerExtR`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |
| `handler` | `TIFFErrorHandlerExtR` | Функция обработки ошибок или предупреждений отдельного дескриптора в параметрах открытия. † |
| `errorhandler_user_data` | `@` | Пользовательский контекст настроенного обработчика ошибок. † |

```c
extern void TIFFOpenOptionsSetErrorHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * errorhandler_user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsSetErrorHandlerExtR`](../image.lm2#L79610):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(input_opts input_handler input_errorhandler_user_data)
```

**Реализация C:** [tif_open.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-121)

Источник: [tiffio.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-529) · [Адаптер LMX: image.lm2:79602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79602)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_50f31fb7d12463c3"></a>
## `TIFFOpenOptionsSetMaxCumulatedMemAlloc`

Определите ограничение в byte для совокупного выделения memory, выполняемого libtiff для данного handle TIFF. Если для max_cumulated_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxSingleMemAlloc() не будут применяться.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |
| `max_cumulated_mem_alloc` | `tmsize_t` | Максимальный суммарный размер выделенной памяти в байтах для дескриптора TIFF. † |

```c
extern void TIFFOpenOptionsSetMaxCumulatedMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_cumulated_mem_alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../image.lm2#L79648):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(input_opts input_max_cumulated_mem_alloc)
```

**Реализация C:** [tif_open.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-106)

Источник: [tif_open.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-100) · [tiffio.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:79639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79639)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_70f4c4f33f29ecea"></a>
## `TIFFOpenOptionsSetMaxSingleMemAlloc`

Определите ограничение в byte для одного memory allocation, выполняемого libtiff. Если для max_single_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxCumulatedMemAlloc() применяться не будут.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |
| `max_single_mem_alloc` | `tmsize_t` | Максимально допустимый размер в байтах одного выделения памяти через дескриптор TIFF. † |

```c
extern void TIFFOpenOptionsSetMaxSingleMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_single_mem_alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsSetMaxSingleMemAlloc`](../image.lm2#L79662):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(input_opts input_max_single_mem_alloc)
```

**Реализация C:** [tif_open.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-94)

Источник: [tif_open.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-89) · [tiffio.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:79652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79652)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a6bef27d58dc8fcf"></a>
## `TIFFOpenOptionsSetWarnAboutUnknownTags`

Должно ли выдаваться предупреждение при обнаружении неизвестного тега. По умолчанию — FALSE, поскольку libtiff 4.7.1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |
| `warn_about_unknown_tags` | `int` | Признак выдачи предупреждений о неизвестных тегах TIFF. † |

```c
extern void TIFFOpenOptionsSetWarnAboutUnknownTags ( TIFFOpenOptions * opts , int warn_about_unknown_tags )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsSetWarnAboutUnknownTags`](../image.lm2#L79634):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(input_opts input_warn_about_unknown_tags)
```

**Реализация C:** [tif_open.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-115)

Источник: [tif_open.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-112) · [tiffio.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:79627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79627)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_df072e46746d1476"></a>
## `TIFFOpenOptionsSetWarningHandlerExtR`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |
| `handler` | `TIFFErrorHandlerExtR` | Функция обработки ошибок или предупреждений отдельного дескриптора в параметрах открытия. † |
| `warnhandler_user_data` | `@` | Пользовательский контекст настроенного обработчика предупреждений. † |

```c
extern void TIFFOpenOptionsSetWarningHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * warnhandler_user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsSetWarningHandlerExtR`](../image.lm2#L79622):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(input_opts input_handler input_warnhandler_user_data)
```

**Реализация C:** [tif_open.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-129)

Источник: [tiffio.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:79614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0995f39b4a2e6f7d"></a>
## `TIFFOpenW`

Откройте файл TIFF с именем файла в Юникоде для чтения/записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @wchar_t` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const: @char` | Режим открытия файла и специальные параметры режима TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFOpenW ( const wchar_t * , const char * )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFOpenW`](../image.lm2#L79472):**

```lm2
image\tiff\libtiff\TIFFOpenW(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [tif_unix.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-279) · [tif_win32.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-302)

Источник: [tif_unix.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-276) · [tiffio.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-540) · [Адаптер LMX: image.lm2:79464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79464) · [tif_unix.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-279)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7c022437737fc613"></a>
## `TIFFOpenWExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @wchar_t` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const: @char` | Режим открытия файла и специальные параметры режима TIFF. † |
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFOpenWExt ( const wchar_t * , const char * , TIFFOpenOptions * opts )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFOpenWExt`](../image.lm2#L79486):**

```lm2
image\tiff\libtiff\TIFFOpenWExt(input_arg1 input_arg2 input_opts)
```

**Реализация C — варианты исходников:** [tif_unix.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-283) · [tif_win32.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-307)

Источник: [tiffio.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:79477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79477) · [tif_unix.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-283)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f9e78e8d853eec90"></a>
## `TIFFPrintDirectory`

Распечатайте содержимое текущего каталога в указанный файловый stream stdio.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@FILE` | Файловый поток C, используемый операцией. † |
| `arg3` | `long` | Флаги дополнительных сведений о каталоге для печати. † |

```c
extern void TIFFPrintDirectory ( TIFF * , FILE * , long )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFPrintDirectory`](../image.lm2#L79847):**

```lm2
image\tiff\libtiff\TIFFPrintDirectory(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_print.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=ru#line-248)

Источник: [tif_print.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=ru#line-244) · [tiffio.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:79838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79838) · [tif_print.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=ru#line-248)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_42836e305fd73d7b"></a>
## `TIFFRGBAImageBegin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFRGBAImage` | Состояние преобразования RGBA, инициализированное из TIFF-изображения. † |
| `arg2` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg3` | `int` | Признак прекращения декодирования при обнаружении ошибки. † |
| `arg4` | `@[]char` | Предоставленный вызывающей стороной буфер на 1024 символа для диагностики при ошибке. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFRGBAImageBegin ( TIFFRGBAImage * , TIFF * , int , char [ 1024 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFRGBAImageBegin`](../image.lm2#L79678):**

```lm2
image\tiff\libtiff\TIFFRGBAImageBegin(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [tif_getimage.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-311)

Источник: [tiffio.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:79667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79667) · [tif_getimage.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-311)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2372a73a4af01b09"></a>
## `TIFFRGBAImageEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFRGBAImage` | Состояние преобразования RGBA, инициализированное из TIFF-изображения. † |

```c
extern void TIFFRGBAImageEnd ( TIFFRGBAImage * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFRGBAImageEnd`](../image.lm2#L81154):**

```lm2
image\tiff\libtiff\TIFFRGBAImageEnd(input_arg1)
```

**Реализация C:** [tif_getimage.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-254)

Источник: [tiffio.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:81150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81150) · [tif_getimage.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-254)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_327d51e00922fa33"></a>
## `TIFFRGBAImageGet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFRGBAImage` | Состояние преобразования RGBA, инициализированное из TIFF-изображения. † |
| `arg2` | `@uint32_t` | Выходной растр упакованных 32-битных пикселей RGBA. † |
| `arg3` | `uint32_t` | Ширина запрашиваемого растра RGBA в пикселях. † |
| `arg4` | `uint32_t` | Высота запрашиваемого растра RGBA в пикселях. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFRGBAImageGet ( TIFFRGBAImage * , uint32_t * , uint32_t , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFRGBAImageGet`](../image.lm2#L79693):**

```lm2
image\tiff\libtiff\TIFFRGBAImageGet(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [tif_getimage.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-590)

Источник: [tiffio.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:79683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79683) · [tif_getimage.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-590)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c3b86d9dcf1f64f7"></a>
## `TIFFRGBAImageOK`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@[]char` | Предоставленный вызывающей стороной буфер на 1024 символа для диагностики при ошибке. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFRGBAImageOK ( TIFF * , char [ 1024 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFRGBAImageOK`](../image.lm2#L79737):**

```lm2
image\tiff\libtiff\TIFFRGBAImageOK(input_arg1 input_arg2)
```

**Реализация C:** [tif_getimage.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-84)

Источник: [tiffio.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:79730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79730) · [tif_getimage.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-84)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3d3392e9d73b2725"></a>
## `TIFFRasterScanlineSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFRasterScanlineSize ( TIFF * tif )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFRasterScanlineSize`](../image.lm2#L81037):**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize(input_tif)
```

<a id="worked-capi_3d3392e9d73b2725"></a>
**Пример на LMX · `TIFFRasterScanlineSize`**

Соберём входные данные для `TIFFRasterScanlineSize` в одном описании метода.

```lm2
ReadTIFFRasterScanlineSize:
    @image\tiff\libtiff\TIFF: tif
    return: image\tiff\libtiff\tmsize_t
    run:
        return: image\tiff\libtiff\TIFFRasterScanlineSize(tif)
```

При вызове `run` получим значение типа `tmsize_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [tif_strip.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-409)

Источник: [tiffio.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-400) · [Адаптер LMX: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81032)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_11dfc8b0ba97efd3"></a>
## `TIFFRasterScanlineSize64`

Возвращает количество byte, необходимое для хранения полной декодированной и упакованной растровой строки (в отличие от размера ввода-вывода, возвращаемого TIFFScanlineSize, который может быть меньше, если данные хранятся в отдельных плоскостях).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFRasterScanlineSize64 ( TIFF * tif )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFRasterScanlineSize64`](../image.lm2#L81083):**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize64(input_tif)
```

**Реализация C:** [tif_strip.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-391)

Источник: [tif_strip.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-385) · [tiffio.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-399) · [Адаптер LMX: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81071)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3eac30a68537a58c"></a>
## `TIFFRawStripSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strip` | `uint32_t` | Индекс полосы изображения, к которой выполняется обращение. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFRawStripSize ( TIFF * tif , uint32_t strip )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFRawStripSize`](../image.lm2#L80161):**

```lm2
image\tiff\libtiff\TIFFRawStripSize(input_tif input_strip)
```

**Реализация C:** [tif_strip.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-202)

Источник: [tiffio.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-404) · [Адаптер LMX: image.lm2:80154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80154)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_953253e1220d3ca5"></a>
## `TIFFRawStripSize64`

Вычислите # byte в необработанной полосе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strip` | `uint32_t` | Индекс полосы изображения, к которой выполняется обращение. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFRawStripSize64 ( TIFF * tif , uint32_t strip )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFRawStripSize64`](../image.lm2#L80173):**

```lm2
image\tiff\libtiff\TIFFRawStripSize64(input_tif input_strip)
```

**Реализация C:** [tif_strip.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-187)

Источник: [tif_strip.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-184) · [tiffio.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-403) · [Адаптер LMX: image.lm2:80165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80165)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4ffc73dad62de61"></a>
## `TIFFReadBufferSetup`

Настройте buffer необработанных данных для подготовки к чтению полосы необработанных данных. Если buffer указан как ноль, то библиотека выделяет buffer соответствующего размера. В противном случае клиент должен гарантировать, что buffer достаточно велик для хранения любой отдельной полосы необработанных данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `bp` | `@` | Предоставленный вызывающей стороной буфер сырых данных либо нулевой указатель для выделения буфера библиотекой. † |
| `size` | `tmsize_t` | Размер буфера сырых данных в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadBufferSetup ( TIFF * tif , void * bp , tmsize_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadBufferSetup`](../image.lm2#L79877):**

```lm2
image\tiff\libtiff\TIFFReadBufferSetup(input_tif input_bp input_size)
```

**Реализация C:** [tif_read.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1486)

Источник: [tif_read.c:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1477) · [tiffio.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:79865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79865)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4cde705b661748e6"></a>
## `TIFFReadCustomDirectory`

Считайте пользовательский каталог по произвольному offset. Код очень похож на TIFFReadDirectory().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `diroff` | `toff_t` | Байтовое смещение в файле каталога, который нужно прочитать или выбрать. † |
| `infoarray` | `const: @TIFFFieldArray` | Массив определений полей пользовательского каталога TIFF. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadCustomDirectory ( TIFF * tif , toff_t diroff , const TIFFFieldArray * infoarray )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadCustomDirectory`](../image.lm2#L80058):**

```lm2
image\tiff\libtiff\TIFFReadCustomDirectory(input_tif input_diroff input_infoarray)
```

**Реализация C:** [tif_dirread.c:5374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5374)

Источник: [tif_dirread.c:5370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5370) · [tiffio.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-393) · [Адаптер LMX: image.lm2:80048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80048)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e9f0444ab9f7c29e"></a>
## `TIFFReadDirectory`

Считайте следующий каталог TIFF из файла и преобразуйте его во внутренний format. Читаем каталоги последовательно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadDirectory ( TIFF * tif )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadDirectory`](../image.lm2#L81028):**

```lm2
image\tiff\libtiff\TIFFReadDirectory(input_tif)
```

<a id="worked-capi_e9f0444ab9f7c29e"></a>
**Пример на LMX · `TIFFReadDirectory`**

Сверим ответ `TIFFReadDirectory` с контрольным значением `expected` того же типа.

```lm2
int: observed := image\tiff\libtiff\TIFFReadDirectory(tif), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tif_dirread.c:4328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-4328)

Источник: [tif_dirread.c:4324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-4324) · [tiffio.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-392) · [Адаптер LMX: image.lm2:81009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81009)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ec3b982d4dd93cb4"></a>
## `TIFFReadEXIFDirectory`

EXIF — это важный частный случай пользовательского IFD, поэтому у нас есть специальная function для его чтения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `diroff` | `toff_t` | Байтовое смещение в файле каталога, который нужно прочитать или выбрать. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadEXIFDirectory ( TIFF * tif , toff_t diroff )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadEXIFDirectory`](../image.lm2#L80024):**

```lm2
image\tiff\libtiff\TIFFReadEXIFDirectory(input_tif input_diroff)
```

**Реализация C:** [tif_dirread.c:5560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5560)

Источник: [tif_dirread.c:5556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5556) · [tiffio.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-395) · [Адаптер LMX: image.lm2:80016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80016)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4ca06bd01fc79f91"></a>
## `TIFFReadEncodedStrip`

Считайте полосу данных и распакуйте указанный объем в предоставленный пользователем buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strip` | `uint32_t` | Индекс полосы изображения, к которой выполняется обращение. † |
| `buf` | `@` | Целевой буфер для данных запрошенной полосы или плитки. † |
| `size` | `tmsize_t` | Максимальное число считываемых или декодируемых байтов; -1 запрашивает всю полосу или плитку. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFReadEncodedStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadEncodedStrip`](../image.lm2#L80204):**

```lm2
image\tiff\libtiff\TIFFReadEncodedStrip(input_tif input_strip input_buf input_size)
```

**Реализация C:** [tif_read.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-570)

Источник: [tif_read.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-566) · [tiffio.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-568) · [Адаптер LMX: image.lm2:80192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_319fbd1a381ed05a"></a>
## `TIFFReadEncodedTile`

Считайте фрагмент данных и распакуйте указанный объем в предоставленный пользователем buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tile` | `uint32_t` | Индекс плитки изображения, к которой выполняется обращение. † |
| `buf` | `@` | Целевой буфер для данных запрошенной полосы или плитки. † |
| `size` | `tmsize_t` | Максимальное число считываемых или декодируемых байтов; -1 запрашивает всю полосу или плитку. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFReadEncodedTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadEncodedTile`](../image.lm2#L80254):**

```lm2
image\tiff\libtiff\TIFFReadEncodedTile(input_tif input_tile input_buf input_size)
```

**Реализация C:** [tif_read.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1039)

Источник: [tif_read.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1035) · [tiffio.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:80242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80242)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0aa823f358536136"></a>
## `TIFFReadFromUserBuffer`

Используйте предоставленный input buffer (inbuf, insize) и распакуйте его в (outbuf, outsize). Эта function заменяет использование TIFFReadEncodedStrip()/TIFFReadEncodedTile(), когда пользователь может предоставить buffer для входных данных, например, когда он хочет избежать чтения libtiff значений offset/счета строк из array [Strip|Tile][Offsets/ByteCounts]. Содержимое inbuf должно быть доступно для записи (если требуется перестановка bit). Возвращает 1 в случае успеха, 0 в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strile` | `uint32_t` | Индекс полосы или плитки, состояние декодера которой используется. † |
| `inbuf` | `@` | Буфер закодированных входных данных; его байты должны допускать запись для возможного обращения порядка битов. † |
| `insize` | `tmsize_t` | Размер буфера закодированных входных данных в байтах. † |
| `outbuf` | `@` | Целевой буфер распакованной полосы или плитки. † |
| `outsize` | `tmsize_t` | Запрашиваемый размер распакованных выходных данных в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadFromUserBuffer ( TIFF * tif , uint32_t strile , void * inbuf , tmsize_t insize , void * outbuf , tmsize_t outsize )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadFromUserBuffer`](../image.lm2#L80314):**

```lm2
image\tiff\libtiff\TIFFReadFromUserBuffer(input_tif input_strile input_inbuf input_insize input_outbuf input_outsize)
```

**Реализация C:** [tif_read.c:1661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1661)

Источник: [tif_read.c:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1652) · [tiffio.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:80296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80296)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f3a1383a41b42dc3"></a>
## `TIFFReadGPSDirectory`

--: EXIF-GPS Чтение пользовательского каталога как еще один частный случай пользовательского IFD.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `diroff` | `toff_t` | Байтовое смещение в файле каталога, который нужно прочитать или выбрать. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadGPSDirectory ( TIFF * tif , toff_t diroff )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadGPSDirectory`](../image.lm2#L80031):**

```lm2
image\tiff\libtiff\TIFFReadGPSDirectory(input_tif input_diroff)
```

**Реализация C:** [tif_dirread.c:5568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5568)

Источник: [tif_dirread.c:5565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5565) · [tiffio.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-396) · [Адаптер LMX: image.lm2:80016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80016)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ba6873cef6396084"></a>
## `TIFFReadRGBAImage`

Считайте указанное изображение в растр format ABGR. По умолчанию используйте нижнее левое начало координат для растра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Ширина запрашиваемого растра RGBA в пикселях. † |
| `arg3` | `uint32_t` | Высота запрашиваемого растра RGBA в пикселях. † |
| `arg4` | `@uint32_t` | Выходной растр упакованных 32-битных пикселей RGBA. † |
| `arg5` | `int` | Признак прекращения декодирования при обнаружении ошибки. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadRGBAImage ( TIFF * , uint32_t , uint32_t , uint32_t * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBAImage`](../image.lm2#L80420):**

```lm2
image\tiff\libtiff\TIFFReadRGBAImage(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [tif_getimage.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-659)

Источник: [tif_getimage.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-655) · [tiffio.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:80407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80407) · [tif_getimage.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-659)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_863e3bba3696bc69"></a>
## `TIFFReadRGBAImageOriented`

Считайте указанное изображение в растр format ABGR с учетом указанной ориентации.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Ширина запрашиваемого растра RGBA в пикселях. † |
| `arg3` | `uint32_t` | Высота запрашиваемого растра RGBA в пикселях. † |
| `arg4` | `@uint32_t` | Выходной растр упакованных 32-битных пикселей RGBA. † |
| `arg5` | `int` | Запрашиваемая ориентация TIFF выходного растра. † |
| `arg6` | `int` | Признак прекращения декодирования при обнаружении ошибки. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadRGBAImageOriented ( TIFF * , uint32_t , uint32_t , uint32_t * , int , int )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBAImageOriented`](../image.lm2#L80455):**

```lm2
image\tiff\libtiff\TIFFReadRGBAImageOriented(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [tif_getimage.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-634)

Источник: [tif_getimage.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-630) · [tiffio.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:80441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80441) · [tif_getimage.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4c9231f42126911b"></a>
## `TIFFReadRGBAStrip`

Считайте все данные из файла и преобразуйте их в форму RGBA. Если это последняя полоса, то она будет содержать только ту часть полосы, которая фактически находится в пространстве изображения. Результат организован снизу вверх.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Строка изображения для выбора строки развёртки, полосы или плитки. † |
| `arg3` | `@uint32_t` | Выходной растр упакованных 32-битных пикселей RGBA. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadRGBAStrip ( TIFF * , uint32_t , uint32_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBAStrip`](../image.lm2#L80354):**

```lm2
image\tiff\libtiff\TIFFReadRGBAStrip(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_4c9231f42126911b"></a>
**Пример на LMX · `TIFFReadRGBAStrip`**

Сверим ответ `TIFFReadRGBAStrip` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\tiff\libtiff\TIFFReadRGBAStrip(inputTIFF1 inputUint32T2 inputUint32T3)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tif_getimage.c:3426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3426)

Источник: [tif_getimage.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3419) · [tiffio.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:80342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80342) · [tif_getimage.c:3426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3426)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cd8b457c903fdcb0"></a>
## `TIFFReadRGBAStripExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Строка изображения для выбора строки развёртки, полосы или плитки. † |
| `arg3` | `@uint32_t` | Выходной растр упакованных 32-битных пикселей RGBA. † |
| `stop_on_error` | `int` | Признак прекращения декодирования при обнаружении ошибки. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadRGBAStripExt ( TIFF * , uint32_t , uint32_t * , int stop_on_error )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBAStripExt`](../image.lm2#L80370):**

```lm2
image\tiff\libtiff\TIFFReadRGBAStripExt(input_arg1 input_arg2 input_arg3 input_stop_on_error)
```

**Реализация C:** [tif_getimage.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3432)

Источник: [tiffio.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:80359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80359) · [tif_getimage.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ff4e3f3b2ecfd4ce"></a>
## `TIFFReadRGBATile`

Считайте данные из файла целиком и преобразуйте их в форму RGBA. Возвращенные данные RGBA организованы снизу вверх по плитке и могут включать обнуленные области, если плитка выходит за пределы изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Столбец изображения для выбора плитки. † |
| `arg3` | `uint32_t` | Строка изображения для выбора строки развёртки, полосы или плитки. † |
| `arg4` | `@uint32_t` | Выходной растр упакованных 32-битных пикселей RGBA. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadRGBATile ( TIFF * , uint32_t , uint32_t , uint32_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBATile`](../image.lm2#L80402):**

```lm2
image\tiff\libtiff\TIFFReadRGBATile(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [tif_getimage.c:3501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3501)

Источник: [tif_getimage.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3495) · [tiffio.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:80390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80390) · [tif_getimage.c:3501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3501)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8e58091c671188f5"></a>
## `TIFFReadRGBATileExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Столбец изображения для выбора плитки. † |
| `arg3` | `uint32_t` | Строка изображения для выбора строки развёртки, полосы или плитки. † |
| `arg4` | `@uint32_t` | Выходной растр упакованных 32-битных пикселей RGBA. † |
| `stop_on_error` | `int` | Признак прекращения декодирования при обнаружении ошибки. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadRGBATileExt ( TIFF * , uint32_t , uint32_t , uint32_t * , int stop_on_error )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBATileExt`](../image.lm2#L80436):**

```lm2
image\tiff\libtiff\TIFFReadRGBATileExt(input_arg1 input_arg2 input_arg3 input_arg4 input_stop_on_error)
```

**Реализация C:** [tif_getimage.c:3507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3507)

Источник: [tiffio.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:80424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80424) · [tif_getimage.c:3507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3507)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0a2a4603f90c33ba"></a>
## `TIFFReadRawStrip`

Прочитайте полосу данных из файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strip` | `uint32_t` | Индекс полосы изображения, к которой выполняется обращение. † |
| `buf` | `@` | Целевой буфер для данных запрошенной полосы или плитки. † |
| `size` | `tmsize_t` | Максимальное число считываемых или декодируемых байтов; -1 запрашивает всю полосу или плитку. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFReadRawStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadRawStrip`](../image.lm2#L80213):**

```lm2
image\tiff\libtiff\TIFFReadRawStrip(input_tif input_strip input_buf input_size)
```

<a id="worked-capi_0a2a4603f90c33ba"></a>
**Пример на LMX · `TIFFReadRawStrip`**

Соберём входные данные для `TIFFReadRawStrip` в одном описании метода.

```lm2
ReadTIFFReadRawStrip:
    @image\tiff\libtiff\TIFF: tif
    uint32_t: strip
    @: buf
    image\tiff\libtiff\tmsize_t: size
    return: image\tiff\libtiff\tmsize_t
    run:
        return: image\tiff\libtiff\TIFFReadRawStrip(tif strip buf size)
```

При вызове `run` получим значение типа `tmsize_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [tif_read.c:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-775)

Источник: [tif_read.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-772) · [tiffio.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-570) · [Адаптер LMX: image.lm2:80192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f27dedd1d73e13c9"></a>
## `TIFFReadRawTile`

Считайте фрагмент данных из файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tile` | `uint32_t` | Индекс плитки изображения, к которой выполняется обращение. † |
| `buf` | `@` | Целевой буфер для данных запрошенной полосы или плитки. † |
| `size` | `tmsize_t` | Максимальное число считываемых или декодируемых байтов; -1 запрашивает всю полосу или плитку. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFReadRawTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadRawTile`](../image.lm2#L80263):**

```lm2
image\tiff\libtiff\TIFFReadRawTile(input_tif input_tile input_buf input_size)
```

**Реализация C:** [tif_read.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1260)

Источник: [tif_read.c:1257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1257) · [tiffio.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-574) · [Адаптер LMX: image.lm2:80242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80242)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_532880442c2a0dc9"></a>
## `TIFFReadScanline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `buf` | `@` | Целевой буфер декодированной строки развёртки или плитки. † |
| `row` | `uint32_t` | Строка изображения для выбора строки развёртки, полосы или плитки. † |
| `sample` | `uint16_t` | Индекс плоскости отсчётов для изображения с раздельными плоскостями. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadScanline`](../image.lm2#L79901):**

```lm2
image\tiff\libtiff\TIFFReadScanline(input_tif input_buf input_row input_sample)
```

**Реализация C:** [tif_read.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-489)

Источник: [tiffio.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:79890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79890)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="scenario-more_data_tiff_scanline"></a>
**Прочитать строку пикселей TIFF**

Запишем минимальный встроенный TIFF с двумя оттенками серого и прочитаем его строку пикселей. Размер строки запросим у декодера до чтения в фиксированный буфер.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_data_tiff_scanline.lm3"

TiffScanline:
    return: int
    run:
        @Standard\File: file := Standard\fopen("pixels.tif", "wb")
        Standard\assert(file != 0 && Standard\fwrite(@TiffScanlineFixture\bytes[0], 1, 124, file) = 124)
        Standard\assert(Standard\fclose(file) = 0)
        @image\tiff\libtiff\TIFF: tiffImage := image\tiff\TIFFOpen("pixels.tif", "r")
        [2]uint8_t: pixels
        Standard\assert(tiffImage != 0 && image\tiff\TIFFScanlineSize(tiffImage) = 2)
        Standard\assert(image\tiff\TIFFReadScanline(tiffImage, @pixels[0], 0, 0) = 1)
        Standard\assert(pixels[0] = 0 && pixels[1] = 255)
        image\tiff\TIFFClose(tiffImage)
        Standard\assert(Standard\remove("pixels.tif") = 0)
        Standard\puts("TIFF grayscale row: 0, 255")
        return: 0
```

Проверим, что строка занимает два байта и содержит чёрный 0 и белый 255. Закроем изображение и удалим временный файл.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tiff_scanline.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tiff_scanline.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_84e6ffeda825c37a"></a>
## `TIFFReadTile`

Прочитайте и распакуйте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `buf` | `@` | Целевой буфер декодированной строки развёртки или плитки. † |
| `x` | `uint32_t` | Горизонтальная координата пикселя для выбора плитки. † |
| `y` | `uint32_t` | Вертикальная координата пикселя для выбора плитки. † |
| `z` | `uint32_t` | Координата глубины для выбора плитки объёмного изображения. † |
| `s` | `uint16_t` | Индекс плоскости отсчётов для изображения с раздельными плоскостями. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFReadTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadTile`](../image.lm2#L79928):**

```lm2
image\tiff\libtiff\TIFFReadTile(input_tif input_buf input_x input_y input_z input_s)
```

**Реализация C:** [tif_read.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1026)

Источник: [tif_read.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1022) · [tiffio.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:79914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79914)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0835b957c51240b4"></a>
## `TIFFRegisterCODEC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Идентификатор схемы сжатия TIFF. † |
| `arg2` | `const: @char` | Читаемое имя регистрируемого кодека сжатия. † |
| `arg3` | `TIFFInitMethod` | Функция инициализации кодека. † |

**Тип результата LMX:** `@TIFFCodec`.

```c
extern TIFFCodec * TIFFRegisterCODEC ( uint16_t , const char * , TIFFInitMethod )
```

**Нативный результат:** `TIFFCodec *`.

**Форма вызова [`TIFFRegisterCODEC`](../image.lm2#L80673):**

```lm2
image\tiff\libtiff\TIFFRegisterCODEC(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_compress.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-228)

Источник: [tiffio.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-317) · [Адаптер LMX: image.lm2:80664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80664) · [tif_compress.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-228)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_141fc35b342c54e2"></a>
## `TIFFReverseBits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `@uint8_t` | Байтовый буфер, в каждом байте которого порядок битов меняется на месте. † |
| `n` | `tmsize_t` | Количество обрабатываемых байтов. † |

```c
extern void TIFFReverseBits ( uint8_t * cp , tmsize_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFReverseBits`](../image.lm2#L80649):**

```lm2
image\tiff\libtiff\TIFFReverseBits(input_cp input_n)
```

**Реализация C:** [tif_swab.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-310)

Источник: [tiffio.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:80643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80643)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5f569faf90aca047"></a>
## `TIFFRewriteDirectory`

Аналогично TIFFWriteDirectory(), но если каталог уже был записан один раз, он перемещается в конец файла, если его размер изменился. Обратите внимание, что это приведет к потере ранее использованного пространства каталога.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFRewriteDirectory ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFRewriteDirectory`](../image.lm2#L80909):**

```lm2
image\tiff\libtiff\TIFFRewriteDirectory(input_arg1)
```

**Реализация C:** [tif_dirwrite.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-482)

Источник: [tif_dirwrite.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-476) · [tiffio.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-459) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_dirwrite.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-482)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_041f379714864404"></a>
## `TIFFScanlineSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFScanlineSize ( TIFF * tif )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFScanlineSize`](../image.lm2#L81042):**

```lm2
image\tiff\libtiff\TIFFScanlineSize(input_tif)
```

**Реализация C:** [tif_strip.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-377)

Источник: [tiffio.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-398) · [Адаптер LMX: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81032)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1a6ec3c9113a2c9e"></a>
## `TIFFScanlineSize64`

Возвращает количество byte для чтения/записи при вызове одной из процедур ввода-вывода, ориентированных на строку сканирования. Обратите внимание, что это число может быть 1/выборок на пиксель, если данные хранятся в виде отдельных плоскостей. ScanlineSize в случае YCbCrSubsampling определяется как размер полосы, разделенный на высоту полосы, т. е. размер пакета вертикальных строк подвыборки, разделенный на вертикальную подвыборку. Таким образом, это должно иметь смысл при умножении на кратное значение вертикальной подвыборки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFScanlineSize64 ( TIFF * tif )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFScanlineSize64`](../image.lm2#L81092):**

```lm2
image\tiff\libtiff\TIFFScanlineSize64(input_tif)
```

**Реализация C:** [tif_strip.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-291)

Источник: [tif_strip.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-281) · [tiffio.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-397) · [Адаптер LMX: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81071)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_be2bc553eb1ac087"></a>
## `TIFFSetClientInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@` | Указатель приложения, сохраняемый в именованной записи клиентских данных. † |
| `arg3` | `const: @char` | Имя записи клиентских данных данного дескриптора TIFF. † |

```c
extern void TIFFSetClientInfo ( TIFF * , void * , const char * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSetClientInfo`](../image.lm2#L79860):**

```lm2
image\tiff\libtiff\TIFFSetClientInfo(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_extension.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-78)

Источник: [tiffio.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-382) · [Адаптер LMX: image.lm2:79852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79852) · [tif_extension.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-78)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_93c995472fb61b11"></a>
## `TIFFSetClientdata`

Установите клиентские данные открытого файла и верните предыдущее значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `thandle_t` | Новый клиентский дескриптор ввода-вывода, сохраняемый в объекте TIFF. † |

**Тип результата LMX:** `thandle_t`.

```c
extern thandle_t TIFFSetClientdata ( TIFF * , thandle_t )
```

**Нативный результат:** `thandle_t`.

**Форма вызова [`TIFFSetClientdata`](../image.lm2#L80011):**

```lm2
image\tiff\libtiff\TIFFSetClientdata(input_arg1 input_arg2)
```

**Реализация C:** [tif_open.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-840)

Источник: [tif_open.c:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-837) · [tiffio.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-418) · [Адаптер LMX: image.lm2:80003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80003) · [tif_open.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-840)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ab883e94cc4792b6"></a>
## `TIFFSetDirectory`

Установите n-й каталог в качестве текущего каталога. NB: Номера каталогов начинаются с 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `tdir_t` | Индекс каталога, который требуется сделать текущим; нумерация начинается с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetDirectory ( TIFF * , tdir_t )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetDirectory`](../image.lm2#L79990):**

```lm2
image\tiff\libtiff\TIFFSetDirectory(input_arg1 input_arg2)
```

**Реализация C:** [tif_dir.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2094)

Источник: [tif_dir.c:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2090) · [tiffio.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:79982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79982) · [tif_dir.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2094)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ee236d3c225a9e82"></a>
## `TIFFSetErrorHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `TIFFErrorHandler` | Устанавливаемая функция обработки ошибок или предупреждений; нулевой указатель отключает этот обработчик. † |

**Тип результата LMX:** `TIFFErrorHandler`.

```c
extern TIFFErrorHandler TIFFSetErrorHandler ( TIFFErrorHandler )
```

**Нативный результат:** `TIFFErrorHandler`.

**Форма вызова [`TIFFSetErrorHandler`](../image.lm2#L79173):**

```lm2
image\tiff\libtiff\TIFFSetErrorHandler(input_arg1)
```

**Реализация C:** [tif_error.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-32)

Источник: [tiffio.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-506) · [Адаптер LMX: image.lm2:79168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79168) · [tif_error.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-32)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dc3f46e3ee5abb15"></a>
## `TIFFSetErrorHandlerExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `TIFFErrorHandlerExt` | Устанавливаемая функция обработки ошибок или предупреждений; нулевой указатель отключает этот обработчик. † |

**Тип результата LMX:** `TIFFErrorHandlerExt`.

```c
extern TIFFErrorHandlerExt TIFFSetErrorHandlerExt ( TIFFErrorHandlerExt )
```

**Нативный результат:** `TIFFErrorHandlerExt`.

**Форма вызова [`TIFFSetErrorHandlerExt`](../image.lm2#L79158):**

```lm2
image\tiff\libtiff\TIFFSetErrorHandlerExt(input_arg1)
```

**Реализация C:** [tif_error.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-39)

Источник: [tiffio.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:79153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79153) · [tif_error.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ab3690704a5f8f8a"></a>
## `TIFFSetField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
extern int TIFFSetField ( TIFF * , uint32_t , ... )
```

**Нативный результат:** `int`.

**Форма вызова `TIFFSetField`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_dir.c:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1167)

Источник: [tiffio.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-453) · [Описание LMX: knowledge_extra_libtiff.lmx:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-207) · [tif_dir.c:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1167)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c99669b805e2d0d7"></a>
## `TIFFSetFileName`

Установите имя файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const: @char` | Новое имя файла, используемое дескриптором TIFF. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * TIFFSetFileName ( TIFF * , const char * )
```

**Нативный результат:** `const char *`.

**Форма вызова [`TIFFSetFileName`](../image.lm2#L79764):**

```lm2
image\tiff\libtiff\TIFFSetFileName(input_arg1 input_arg2)
```

**Реализация C:** [tif_open.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-810)

Источник: [tif_open.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-807) · [tiffio.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:79756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79756) · [tif_open.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-810)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_53024d794b1ce445"></a>
## `TIFFSetFileno`

Установите descriptor ввода-вывода открытого файла и верните предыдущее значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `int` | Новый файловый дескриптор, сохраняемый в дескрипторе TIFF. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetFileno ( TIFF * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetFileno`](../image.lm2#L79799):**

```lm2
image\tiff\libtiff\TIFFSetFileno(input_arg1 input_arg2)
```

**Реализация C:** [tif_open.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-825)

Источник: [tif_open.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-822) · [tiffio.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-416) · [Адаптер LMX: image.lm2:79791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79791) · [tif_open.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-825)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e5328a2d35478bd7"></a>
## `TIFFSetMode`

Вернитесь в режим чтения/записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `int` | Новый низкоуровневый режим доступа к файлу. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetMode ( TIFF * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetMode`](../image.lm2#L79806):**

```lm2
image\tiff\libtiff\TIFFSetMode(input_arg1 input_arg2)
```

**Реализация C:** [tif_open.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-855)

Источник: [tif_open.c:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-852) · [tiffio.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-420) · [Адаптер LMX: image.lm2:79791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79791) · [tif_open.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-855)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f7611985755f4d20"></a>
## `TIFFSetSubDirectory`

Установите текущий каталог как каталог, расположенный по указанному offset файла. Этот интерфейс используется в основном для доступа к каталогам, связанным с тегом SubIFD (например, миниатюрам изображений).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint64_t` | Байтовое смещение в файле каталога, который нужно прочитать или выбрать. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetSubDirectory ( TIFF * , uint64_t )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetSubDirectory`](../image.lm2#L80541):**

```lm2
image\tiff\libtiff\TIFFSetSubDirectory(input_arg1 input_arg2)
```

**Реализация C:** [tif_dir.c:2190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2190)

Источник: [tif_dir.c:2184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2184) · [tiffio.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-451) · [Адаптер LMX: image.lm2:80532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80532) · [tif_dir.c:2190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0e36a2e402132539"></a>
## `TIFFSetTagExtender`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `TIFFExtendProc` | Функция регистрации дополнительных полей TIFF при инициализации каталога. † |

**Тип результата LMX:** `TIFFExtendProc`.

```c
extern TIFFExtendProc TIFFSetTagExtender ( TIFFExtendProc )
```

**Нативный результат:** `TIFFExtendProc`.

**Форма вызова [`TIFFSetTagExtender`](../image.lm2#L79200):**

```lm2
image\tiff\libtiff\TIFFSetTagExtender(input_arg1)
```

**Реализация C:** [tif_dir.c:1716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1716)

Источник: [tiffio.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:79195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79195) · [tif_dir.c:1716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1716)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_687c3e87744108ea"></a>
## `TIFFSetWarningHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `TIFFErrorHandler` | Устанавливаемая функция обработки ошибок или предупреждений; нулевой указатель отключает этот обработчик. † |

**Тип результата LMX:** `TIFFErrorHandler`.

```c
extern TIFFErrorHandler TIFFSetWarningHandler ( TIFFErrorHandler )
```

**Нативный результат:** `TIFFErrorHandler`.

**Форма вызова [`TIFFSetWarningHandler`](../image.lm2#L79178):**

```lm2
image\tiff\libtiff\TIFFSetWarningHandler(input_arg1)
```

**Реализация C:** [tif_warning.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-32)

Источник: [tiffio.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:79168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79168) · [tif_warning.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-32)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_98db305019e654b9"></a>
## `TIFFSetWarningHandlerExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `TIFFErrorHandlerExt` | Устанавливаемая функция обработки ошибок или предупреждений; нулевой указатель отключает этот обработчик. † |

**Тип результата LMX:** `TIFFErrorHandlerExt`.

```c
extern TIFFErrorHandlerExt TIFFSetWarningHandlerExt ( TIFFErrorHandlerExt )
```

**Нативный результат:** `TIFFErrorHandlerExt`.

**Форма вызова [`TIFFSetWarningHandlerExt`](../image.lm2#L79163):**

```lm2
image\tiff\libtiff\TIFFSetWarningHandlerExt(input_arg1)
```

**Реализация C:** [tif_warning.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-39)

Источник: [tiffio.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-509) · [Адаптер LMX: image.lm2:79153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79153) · [tif_warning.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_faa83f12d3a96423"></a>
## `TIFFSetWriteOffset`

Установите текущее offset записи. Это следует использовать только для установки offset к известному предыдущему местоположению (очень осторожно) или к 0, чтобы следующая запись добавлялась в конец файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `off` | `toff_t` | Байтовое смещение в файле для последующей записи закодированных данных. † |

```c
extern void TIFFSetWriteOffset ( TIFF * tif , toff_t off )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSetWriteOffset`](../image.lm2#L80043):**

```lm2
image\tiff\libtiff\TIFFSetWriteOffset(input_tif input_off)
```

**Реализация C:** [tif_write.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-1022)

Источник: [tif_write.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-1016) · [tiffio.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:80035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80035)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0a27f26c3b2c3576"></a>
## `TIFFSetupStrips`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetupStrips ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetupStrips`](../image.lm2#L80914):**

```lm2
image\tiff\libtiff\TIFFSetupStrips(input_arg1)
```

**Реализация C:** [tif_write.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-587)

Источник: [tiffio.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-442) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_41e4d8a19c0c0dc0"></a>
## `TIFFStripSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFStripSize ( TIFF * tif )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFStripSize`](../image.lm2#L81047):**

```lm2
image\tiff\libtiff\TIFFStripSize(input_tif)
```

**Реализация C:** [tif_strip.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-238)

Источник: [tiffio.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-402) · [Адаптер LMX: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81032)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_aae128034e23d557"></a>
## `TIFFStripSize64`

Вычислите # byte в полосе (выровненной по строкам).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFStripSize64 ( TIFF * tif )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFStripSize64`](../image.lm2#L81098):**

```lm2
image\tiff\libtiff\TIFFStripSize64(input_tif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание: если RowsPerStrip больше, чем записанное ImageLength, размер полосы усекается, чтобы отразить фактическое пространство, необходимое для хранения полосы.

</details>

**Реализация C:** [tif_strip.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-230)

Источник: [tif_strip.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-222) · [tiffio.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-401) · [Адаптер LMX: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81071)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c75172a049f460f0"></a>
## `TIFFSwabArrayOfDouble`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@double` | Значение или массив, порядок байтов которого меняется на месте. † |
| `n` | `tmsize_t` | Количество элементов массива, порядок байтов которых изменяется. † |

```c
extern void TIFFSwabArrayOfDouble ( double * dp , tmsize_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabArrayOfDouble`](../image.lm2#L80565):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfDouble(input_dp input_n)
```

**Реализация C:** [tif_swab.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-222)

Источник: [tiffio.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:80559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80559)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_484c1f4b618834e4"></a>
## `TIFFSwabArrayOfFloat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@float` | Значение или массив, порядок байтов которого меняется на месте. † |
| `n` | `tmsize_t` | Количество элементов массива, порядок байтов которых изменяется. † |

```c
extern void TIFFSwabArrayOfFloat ( float * fp , tmsize_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabArrayOfFloat`](../image.lm2#L80605):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfFloat(input_fp input_n)
```

**Реализация C:** [tif_swab.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-180)

Источник: [tiffio.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-600) · [Адаптер LMX: image.lm2:80599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80599)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e4ee8b9e92d256d7"></a>
## `TIFFSwabArrayOfLong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lp` | `@uint32_t` | Значение или массив, порядок байтов которого меняется на месте. † |
| `n` | `tmsize_t` | Количество элементов массива, порядок байтов которых изменяется. † |

```c
extern void TIFFSwabArrayOfLong ( uint32_t * lp , tmsize_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabArrayOfLong`](../image.lm2#L80627):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong(input_lp input_n)
```

**Реализация C:** [tif_swab.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-117)

Источник: [tiffio.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:80621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80621)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_516882ab55283a80"></a>
## `TIFFSwabArrayOfLong8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lp` | `@uint64_t` | Значение или массив, порядок байтов которого меняется на месте. † |
| `n` | `tmsize_t` | Количество элементов массива, порядок байтов которых изменяется. † |

```c
extern void TIFFSwabArrayOfLong8 ( uint64_t * lp , tmsize_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabArrayOfLong8`](../image.lm2#L80638):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong8(input_lp input_n)
```

**Реализация C:** [tif_swab.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-138)

Источник: [tiffio.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:80632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80632)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_9d52ebecbf3326b4"></a>
## `TIFFSwabArrayOfShort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wp` | `@uint16_t` | Значение или массив, порядок байтов которого меняется на месте. † |
| `n` | `tmsize_t` | Количество элементов массива, порядок байтов которых изменяется. † |

```c
extern void TIFFSwabArrayOfShort ( uint16_t * wp , tmsize_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabArrayOfShort`](../image.lm2#L80616):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfShort(input_wp input_n)
```

**Реализация C:** [tif_swab.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-81)

Источник: [tiffio.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:80610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80610)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_227d656ebd7432f7"></a>
## `TIFFSwabArrayOfTriples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tp` | `@uint8_t` | Значение или массив, порядок байтов которого меняется на месте. † |
| `n` | `tmsize_t` | Количество трёхбайтовых элементов, в которых меняются местами первый и третий байты. † |

```c
extern void TIFFSwabArrayOfTriples ( uint8_t * tp , tmsize_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabArrayOfTriples`](../image.lm2#L80659):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfTriples(input_tp input_n)
```

**Реализация C:** [tif_swab.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-99)

Источник: [tiffio.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-597) · [Адаптер LMX: image.lm2:80653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80653) · [tif_swab.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-99)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cf72dd17e4edf009"></a>
## `TIFFSwabDouble`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@double` | Значение или массив, порядок байтов которого меняется на месте. † |

```c
extern void TIFFSwabDouble ( double * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabDouble`](../image.lm2#L81230):**

```lm2
image\tiff\libtiff\TIFFSwabDouble(input_arg1)
```

**Реализация C:** [tif_swab.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-201)

Источник: [tiffio.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:81226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81226) · [tif_swab.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-201)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e2b5499b719023a9"></a>
## `TIFFSwabFloat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@float` | Значение или массив, порядок байтов которого меняется на месте. † |

```c
extern void TIFFSwabFloat ( float * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabFloat`](../image.lm2#L81239):**

```lm2
image\tiff\libtiff\TIFFSwabFloat(input_arg1)
```

**Реализация C:** [tif_swab.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-165)

Источник: [tiffio.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:81235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81235) · [tif_swab.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-165)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0b8054fd0565a9de"></a>
## `TIFFSwabLong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@uint32_t` | Значение или массив, порядок байтов которого меняется на месте. † |

```c
extern void TIFFSwabLong ( uint32_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabLong`](../image.lm2#L81258):**

```lm2
image\tiff\libtiff\TIFFSwabLong(input_arg1)
```

**Реализация C:** [tif_swab.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-45)

Источник: [tiffio.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-592) · [Адаптер LMX: image.lm2:81254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81254) · [tif_swab.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-45)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4173a3c9b4de31e9"></a>
## `TIFFSwabLong8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@uint64_t` | Значение или массив, порядок байтов которого меняется на месте. † |

```c
extern void TIFFSwabLong8 ( uint64_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabLong8`](../image.lm2#L81267):**

```lm2
image\tiff\libtiff\TIFFSwabLong8(input_arg1)
```

**Реализация C:** [tif_swab.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-60)

Источник: [tiffio.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:81263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81263) · [tif_swab.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_734fa8948d2118f0"></a>
## `TIFFSwabShort`

TIFF Поддержка замены bit и byte библиотеки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@uint16_t` | Значение или массив, порядок байтов которого меняется на месте. † |

```c
extern void TIFFSwabShort ( uint16_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabShort`](../image.lm2#L81249):**

```lm2
image\tiff\libtiff\TIFFSwabShort(input_arg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

XXX Предположим, короткие = 16-bit и длинные = 32-bit XXX.

</details>

**Реализация C:** [tif_swab.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-33)

Источник: [tif_swab.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-25) · [tiffio.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-591) · [Адаптер LMX: image.lm2:81244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81244) · [tif_swab.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-33)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8b7337419c298b30"></a>
## `TIFFTileRowSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFTileRowSize ( TIFF * tif )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFTileRowSize`](../image.lm2#L81052):**

```lm2
image\tiff\libtiff\TIFFTileRowSize(input_tif)
```

**Реализация C:** [tif_tile.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-215)

Источник: [tiffio.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-408) · [Адаптер LMX: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81032)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8196b5263367e9b0"></a>
## `TIFFTileRowSize64`

Вычислите # byte в каждой строке плитки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFTileRowSize64 ( TIFF * tif )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFTileRowSize64`](../image.lm2#L81104):**

```lm2
image\tiff\libtiff\TIFFTileRowSize64(input_tif)
```

**Реализация C:** [tif_tile.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-178)

Источник: [tif_tile.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-175) · [tiffio.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-407) · [Адаптер LMX: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81071)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f3d03e38144f0933"></a>
## `TIFFTileSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFTileSize ( TIFF * tif )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFTileSize`](../image.lm2#L81057):**

```lm2
image\tiff\libtiff\TIFFTileSize(input_tif)
```

**Реализация C:** [tif_tile.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-246)

Источник: [tiffio.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81032)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1f5dab2d7c1602eb"></a>
## `TIFFTileSize64`

Вычислите # byte в плитке, выровненной по строкам.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFTileSize64 ( TIFF * tif )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFTileSize64`](../image.lm2#L81110):**

```lm2
image\tiff\libtiff\TIFFTileSize64(input_tif)
```

<a id="worked-capi_1f5dab2d7c1602eb"></a>
**Пример на LMX · `TIFFTileSize64`**

Сравним результат `TIFFTileSize64` с порогом 16, включая саму границу.

```lm2
uint64_t: measured := image\tiff\libtiff\TIFFTileSize64(tif)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [tif_tile.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-242)

Источник: [tif_tile.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-239) · [tiffio.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-409) · [Адаптер LMX: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81071)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_465110cddc65ee67"></a>
## `TIFFUnRegisterCODEC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFCodec` | Запись кодека, полученная от TIFFRegisterCODEC и теперь удаляемая. † |

```c
extern void TIFFUnRegisterCODEC ( TIFFCodec * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFUnRegisterCODEC`](../image.lm2#L81136):**

```lm2
image\tiff\libtiff\TIFFUnRegisterCODEC(input_arg1)
```

**Реализация C:** [tif_compress.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-256)

Источник: [tiffio.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-318) · [Адаптер LMX: image.lm2:81132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-81132) · [tif_compress.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-256)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8eda840c1ac7f599"></a>
## `TIFFUnlinkDirectory`

Отсоедините указанный каталог от цепочки каталогов. Примечание. Первый каталог начинается с номера dirn=1. Это отличается от TIFFSetDirectory(), где первый каталог начинается с нуля.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `tdir_t` | Номер удаляемого каталога в основной цепочке; нумерация начинается с единицы. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFUnlinkDirectory ( TIFF * , tdir_t )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFUnlinkDirectory`](../image.lm2#L79998):**

```lm2
image\tiff\libtiff\TIFFUnlinkDirectory(input_arg1 input_arg2)
```

**Реализация C:** [tif_dir.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2274)

Источник: [tif_dir.c:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2268) · [tiffio.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:79982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79982) · [tif_dir.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2274)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_80116722000e87e3"></a>
## `TIFFUnsetField`

Очистите содержимое field во внутренней structure.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFUnsetField ( TIFF * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFUnsetField`](../image.lm2#L80071):**

```lm2
image\tiff\libtiff\TIFFUnsetField(input_arg1 input_arg2)
```

**Реализация C:** [tif_dir.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1181)

Источник: [tif_dir.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1178) · [tiffio.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:80063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80063) · [tif_dir.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1181)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6e9f2e354f94add4"></a>
## `TIFFVGetField`

Как TIFFGetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tag` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFVGetField ( TIFF * tif , uint32_t tag , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFVGetField`](../image.lm2#L80519):**

```lm2
image\tiff\libtiff\TIFFVGetField(input_tif input_tag input_ap)
```

**Реализация C:** [tif_dir.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1624)

Источник: [tif_dir.c:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1618) · [tiffio.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-389) · [Адаптер LMX: image.lm2:80508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80508)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c10f304ef092d5dd"></a>
## `TIFFVGetFieldDefaulted`

Аналогично TIFFGetField, но возвращает любое значение по умолчанию, если тег отсутствует в каталоге.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tag` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFVGetFieldDefaulted ( TIFF * tif , uint32_t tag , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFVGetFieldDefaulted`](../image.lm2#L80527):**

```lm2
image\tiff\libtiff\TIFFVGetFieldDefaulted(input_tif input_tag input_ap)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NB: Мы используем значение в каталоге, а не явные значения, поэтому значения по умолчанию существуют только в одном месте в библиотеке — в TIFFDefaultDirectory.

</details>

**Реализация C:** [tif_aux.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=ru#line-308)

Источник: [tif_aux.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=ru#line-300) · [tiffio.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-391) · [Адаптер LMX: image.lm2:80508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80508)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e0de4c18a277a747"></a>
## `TIFFVSetField`

Подобно TIFFSetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |
| `arg3` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFVSetField ( TIFF * , uint32_t , va_list )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFVSetField`](../image.lm2#L80504):**

```lm2
image\tiff\libtiff\TIFFVSetField(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_dir.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1226)

Источник: [tif_dir.c:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1220) · [tiffio.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-454) · [Адаптер LMX: image.lm2:80493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80493) · [tif_dir.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1226)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_58e8ca0381008125"></a>
## `TIFFVStripSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `nrows` | `uint32_t` | Количество строк изображения для вычисления размера полосы или плитки в байтах. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFVStripSize ( TIFF * tif , uint32_t nrows )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFVStripSize`](../image.lm2#L80093):**

```lm2
image\tiff\libtiff\TIFFVStripSize(input_tif input_nrows)
```

**Реализация C:** [tif_strip.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-176)

Источник: [tiffio.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-406) · [Адаптер LMX: image.lm2:80086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80086)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ca5bede6ba017b51"></a>
## `TIFFVStripSize64`

Вычислите # byte в полосе переменной высоты с выравниванием по строкам.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `nrows` | `uint32_t` | Количество строк изображения для вычисления размера полосы или плитки в байтах. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFVStripSize64 ( TIFF * tif , uint32_t nrows )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFVStripSize64`](../image.lm2#L80111):**

```lm2
image\tiff\libtiff\TIFFVStripSize64(input_tif input_nrows)
```

**Реализация C:** [tif_strip.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-171)

Источник: [tif_strip.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-168) · [tiffio.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-405) · [Адаптер LMX: image.lm2:80103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80103)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c80a3d2af5e14b65"></a>
## `TIFFVTileSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `nrows` | `uint32_t` | Количество строк изображения для вычисления размера полосы или плитки в байтах. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFVTileSize ( TIFF * tif , uint32_t nrows )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFVTileSize`](../image.lm2#L80099):**

```lm2
image\tiff\libtiff\TIFFVTileSize(input_tif input_nrows)
```

**Реализация C:** [tif_tile.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-231)

Источник: [tiffio.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-412) · [Адаптер LMX: image.lm2:80086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80086)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c8578504c8149dad"></a>
## `TIFFVTileSize64`

Вычислите # byte в плитке переменной длины с выравниванием по строкам.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `nrows` | `uint32_t` | Количество строк изображения для вычисления размера полосы или плитки в байтах. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFVTileSize64 ( TIFF * tif , uint32_t nrows )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFVTileSize64`](../image.lm2#L80118):**

```lm2
image\tiff\libtiff\TIFFVTileSize64(input_tif input_nrows)
```

**Реализация C:** [tif_tile.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-226)

Источник: [tif_tile.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-223) · [tiffio.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:80103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80103)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_fed3a927e75c05ae"></a>
## `TIFFWarning`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @char` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg2` | `const: @char` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFWarning ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFWarning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_warning.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-46)

Источник: [tiffio.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-502) · [Описание LMX: knowledge_extra_libtiff.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-248) · [tif_warning.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-46)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5b4acd641e597672"></a>
## `TIFFWarningExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `thandle_t` | Клиентский дескриптор, передаваемый расширенному обработчику диагностики. † |
| `arg2` | `const: @char` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg3` | `const: @char` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFWarningExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFWarningExt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_warning.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-63)

Источник: [tiffio.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-504) · [Описание LMX: knowledge_extra_libtiff.lmx:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-249) · [tif_warning.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-63)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3800512ee49a1863"></a>
## `TIFFWarningExtR`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const: @char` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg3` | `const: @char` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFWarningExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFWarningExtR`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_warning.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-80)

Источник: [tiffio.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-511) · [Описание LMX: knowledge_extra_libtiff.lmx:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-250) · [tif_warning.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-80)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_96404151f108f5b0"></a>
## `TIFFWriteBufferSetup`

Настройте buffer необработанных данных, используемый для кодирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `bp` | `@` | Предоставленный вызывающей стороной буфер сырых данных либо нулевой указатель для выделения буфера библиотекой. † |
| `size` | `tmsize_t` | Размер буфера сырых данных в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFWriteBufferSetup ( TIFF * tif , void * bp , tmsize_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFWriteBufferSetup`](../image.lm2#L79885):**

```lm2
image\tiff\libtiff\TIFFWriteBufferSetup(input_tif input_bp input_size)
```

**Реализация C:** [tif_write.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-713)

Источник: [tif_write.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-710) · [tiffio.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-441) · [Адаптер LMX: image.lm2:79865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79865)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8a2ec1a9c73af85f"></a>
## `TIFFWriteCheck`

Убедитесь, что файл доступен для записи и что информация о каталоге настроена правильно. При выполнении последнего мы также "freeze" состояние каталога, чтобы важная информация не менялась.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `int` | Признак записи плиток вместо полос или строк развёртки. † |
| `arg3` | `const: @char` | Имя вызывающего модуля для сообщений об ошибках проверки. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFWriteCheck ( TIFF * , int , const char * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFWriteCheck`](../image.lm2#L79833):**

```lm2
image\tiff\libtiff\TIFFWriteCheck(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [tif_write.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-641)

Источник: [tif_write.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-635) · [tiffio.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:79822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79822) · [tif_write.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-641)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4d69ea5273519ed3"></a>
## `TIFFWriteCustomDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@uint64_t` | Место возврата байтового смещения записанного каталога в файле. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFWriteCustomDirectory ( TIFF * , uint64_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFWriteCustomDirectory`](../image.lm2#L79977):**

```lm2
image\tiff\libtiff\TIFFWriteCustomDirectory(input_arg1 input_arg2)
```

**Реализация C:** [tif_dirwrite.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-303)

Источник: [tiffio.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-457) · [Адаптер LMX: image.lm2:79970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79970) · [tif_dirwrite.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a919531025ef3d06"></a>
## `TIFFWriteDirectory`

Записать содержимое текущего каталога в указанный файл. Эта процедура не обрабатывает перезапись каталога с измененной дополнительной памятью.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFWriteDirectory ( TIFF * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFWriteDirectory`](../image.lm2#L80921):**

```lm2
image\tiff\libtiff\TIFFWriteDirectory(input_arg1)
```

<a id="worked-capi_a919531025ef3d06"></a>
**Пример на LMX · `TIFFWriteDirectory`**

Сверим ответ `TIFFWriteDirectory` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\tiff\libtiff\TIFFWriteDirectory(inputTIFF1)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tif_dirwrite.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-238)

Источник: [tif_dirwrite.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-232) · [tiffio.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-456) · [Адаптер LMX: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80799) · [tif_dirwrite.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-238)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6b16e2d9fe14ac5b"></a>
## `TIFFWriteEncodedStrip`

Закодируйте предоставленные данные и запишите их в указанную полосу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strip` | `uint32_t` | Индекс полосы изображения, к которой выполняется обращение. † |
| `data` | `@` | Буфер данных полосы или плитки для записи; функции WriteEncoded сжимают эти входные данные. † |
| `cc` | `tmsize_t` | Количество входных байтов для записи или кодирования. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteEncodedStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteEncodedStrip`](../image.lm2#L80229):**

```lm2
image\tiff\libtiff\TIFFWriteEncodedStrip(input_tif input_strip input_data input_cc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NB: длину изображения необходимо настроить перед записью.

</details>

**Реализация C:** [tif_write.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-249)

Источник: [tif_write.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-243) · [tiffio.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:80217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_617db38a761fd4a2"></a>
## `TIFFWriteEncodedTile`

Закодируйте предоставленные данные и запишите их в указанную плитку. Должно быть место для данных. function ограничивает отдельные записи в плитку размером плитки, но не проверяет (и не может) проверить, что множественные записи в одну и ту же плитку не записывают больше данных, чем размер плитки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tile` | `uint32_t` | Индекс плитки изображения, к которой выполняется обращение. † |
| `data` | `@` | Буфер данных полосы или плитки для записи; функции WriteEncoded сжимают эти входные данные. † |
| `cc` | `tmsize_t` | Количество входных байтов для записи или кодирования. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteEncodedTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteEncodedTile`](../image.lm2#L80281):**

```lm2
image\tiff\libtiff\TIFFWriteEncodedTile(input_tif input_tile input_data input_cc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NB: длина изображения должна быть установлена перед записью; этот интерфейс не поддерживает автоматическое увеличение изображения при каждой записи (как это делает TIFFWriteScanline).

</details>

**Реализация C:** [tif_write.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-448)

Источник: [tif_write.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-436) · [tiffio.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-583) · [Адаптер LMX: image.lm2:80267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80267)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dcf0dd20aa8c5a8c"></a>
## `TIFFWriteRawStrip`

Запишите предоставленные данные в указанную полосу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strip` | `uint32_t` | Индекс полосы изображения, к которой выполняется обращение. † |
| `data` | `@` | Буфер данных полосы или плитки для записи; функции WriteEncoded сжимают эти входные данные. † |
| `cc` | `tmsize_t` | Количество входных байтов для записи или кодирования. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteRawStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteRawStrip`](../image.lm2#L80238):**

```lm2
image\tiff\libtiff\TIFFWriteRawStrip(input_tif input_strip input_data input_cc)
```

<a id="worked-capi_dcf0dd20aa8c5a8c"></a>
**Пример на LMX · `TIFFWriteRawStrip`**

Соберём входные данные для `TIFFWriteRawStrip` в одном описании метода.

```lm2
ReadTIFFWriteRawStrip:
    @image\tiff\libtiff\TIFF: tif
    uint32_t: strip
    @: data
    image\tiff\libtiff\tmsize_t: cc
    return: image\tiff\libtiff\tmsize_t
    run:
        return: image\tiff\libtiff\TIFFWriteRawStrip(tif strip data cc)
```

При вызове `run` получим значение типа `tmsize_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

NB: длину изображения необходимо настроить перед записью.

</details>

**Реализация C:** [tif_write.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-362)

Источник: [tif_write.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-357) · [tiffio.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-581) · [Адаптер LMX: image.lm2:80217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_9c328cc646a8e45b"></a>
## `TIFFWriteRawTile`

Запишите предоставленные данные в указанную полосу. Должно быть место для данных; мы не проверяем, перекрываются ли полосы!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `tile` | `uint32_t` | Индекс плитки изображения, к которой выполняется обращение. † |
| `data` | `@` | Буфер данных полосы или плитки для записи; функции WriteEncoded сжимают эти входные данные. † |
| `cc` | `tmsize_t` | Количество входных байтов для записи или кодирования. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteRawTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteRawTile`](../image.lm2#L80291):**

```lm2
image\tiff\libtiff\TIFFWriteRawTile(input_tif input_tile input_data input_cc)
```

<a id="worked-capi_9c328cc646a8e45b"></a>
**Пример на LMX · `TIFFWriteRawTile`**

Соберём входные данные для `TIFFWriteRawTile` в одном описании метода.

```lm2
ReadTIFFWriteRawTile:
    @image\tiff\libtiff\TIFF: tif
    uint32_t: tile
    @: data
    image\tiff\libtiff\tmsize_t: cc
    return: image\tiff\libtiff\tmsize_t
    run:
        return: image\tiff\libtiff\TIFFWriteRawTile(tif tile data cc)
```

При вызове `run` получим значение типа `tmsize_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

NB: длина изображения должна быть установлена перед записью; этот интерфейс не поддерживает автоматическое увеличение изображения при каждой записи (как это делает TIFFWriteScanline).

</details>

**Реализация C:** [tif_write.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-567)

Источник: [tif_write.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-558) · [tiffio.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-585) · [Адаптер LMX: image.lm2:80267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80267)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_9ebf776d5177c96c"></a>
## `TIFFWriteScanline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `buf` | `@` | Буфер пикселей строки развёртки или плитки для кодирования и записи. † |
| `row` | `uint32_t` | Строка изображения для выбора строки развёртки, полосы или плитки. † |
| `sample` | `uint16_t` | Индекс плоскости отсчётов для изображения с раздельными плоскостями. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFWriteScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFWriteScanline`](../image.lm2#L79909):**

```lm2
image\tiff\libtiff\TIFFWriteScanline(input_tif input_buf input_row input_sample)
```

**Реализация C:** [tif_write.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-47)

Источник: [tiffio.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:79890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79890)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_19ec7bf35183aa91"></a>
## `TIFFWriteTile`

Запишите и сжимайте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `buf` | `@` | Буфер пикселей строки развёртки или плитки для кодирования и записи. † |
| `x` | `uint32_t` | Горизонтальная координата пикселя для выбора плитки. † |
| `y` | `uint32_t` | Вертикальная координата пикселя для выбора плитки. † |
| `z` | `uint32_t` | Координата глубины для выбора плитки объёмного изображения. † |
| `s` | `uint16_t` | Индекс плоскости отсчётов для изображения с раздельными плоскостями. † |

**Тип результата LMX:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteTile`](../image.lm2#L79939):**

```lm2
image\tiff\libtiff\TIFFWriteTile(input_tif input_buf input_x input_y input_z input_s)
```

**Реализация C:** [tif_write.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-421)

Источник: [tif_write.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-417) · [tiffio.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:79914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79914)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b89f3b03741355b3"></a>
## `TIFFXYZToRGB`

Преобразуйте значение цвета из пространства XYZ в RGB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFCIELabToRGB` | Инициализированное состояние преобразования XYZ в RGB устройства. † |
| `arg2` | `float` | Входная компонента X пространства CIE XYZ. † |
| `arg3` | `float` | Входная компонента Y пространства CIE XYZ. † |
| `arg4` | `float` | Входная компонента Z пространства CIE XYZ. † |
| `arg5` | `@uint32_t` | Место возврата красной компоненты. † |
| `arg6` | `@uint32_t` | Место возврата зелёной компоненты. † |
| `arg7` | `@uint32_t` | Место возврата синей компоненты. † |

```c
extern void TIFFXYZToRGB ( TIFFCIELabToRGB * , float , float , float , uint32_t * , uint32_t * , uint32_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFXYZToRGB`](../image.lm2#L79563):**

```lm2
image\tiff\libtiff\TIFFXYZToRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [tif_color.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-89)

Источник: [tif_color.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-86) · [tiffio.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-641) · [Адаптер LMX: image.lm2:79550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79550) · [tif_color.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-89)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_64f7e6315e64ab2c"></a>
## `TIFFYCbCrToRGBInit`

Инициализируйте таблицы преобразования YCbCr->RGB. Преобразование производится согласно спецификации 6.0:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFYCbCrToRGB` | Инициализируемое состояние преобразования с памятью таблиц, предоставленное вызывающей стороной. † |
| `arg2` | `@float` | Коэффициенты яркости красной, зелёной и синей компонент для преобразования YCbCr. † |
| `arg3` | `@float` | Опорные чёрные и белые значения для Y, Cb и Cr. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFYCbCrToRGBInit ( TIFFYCbCrToRGB * , float * , float * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFYCbCrToRGBInit`](../image.lm2#L79707):**

```lm2
image\tiff\libtiff\TIFFYCbCrToRGBInit(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Подробности из документации библиотеки</summary>

R = Y + Cr*(2 - 2*LumaRed) B = Y + Cb*(2 - 2*LumaBlue) G = Y
- LumaBlue*Cb*(2-2*LumaBlue)/LumaGreen
- LumaRed*Cr*(2-2*LumaRed)/LumaGreen

Чтобы избежать арифметики с плавающей запятой, дробные константы, выходящие из уравнений, представлены в виде значений с фиксированной запятой в диапазоне 0...2^16.  Мы также устраняем умножения, предварительно вычисляя возможные значения, индексированные Cb и Cr (в этом коде предполагается, что преобразование выполняется для выборок bit 8).

</details>

**Реализация C:** [tif_color.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-251)

Источник: [tif_color.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-235) · [tiffio.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-644) · [Адаптер LMX: image.lm2:79698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79698) · [tif_color.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_03f7623eee27e85d"></a>
## `TIFFYCbCrtoRGB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFYCbCrToRGB` | Инициализированное состояние преобразования YCbCr в RGB. † |
| `arg2` | `uint32_t` | Входной отсчёт яркости Y. † |
| `arg3` | `int32_t` | Входной цветоразностный отсчёт Cb. † |
| `arg4` | `int32_t` | Входной цветоразностный отсчёт Cr. † |
| `arg5` | `@uint32_t` | Место возврата красной компоненты. † |
| `arg6` | `@uint32_t` | Место возврата зелёной компоненты. † |
| `arg7` | `@uint32_t` | Место возврата синей компоненты. † |

```c
extern void TIFFYCbCrtoRGB ( TIFFYCbCrToRGB * , uint32_t , int32_t , int32_t , uint32_t * , uint32_t * , uint32_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFYCbCrtoRGB`](../image.lm2#L79725):**

```lm2
image\tiff\libtiff\TIFFYCbCrtoRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [tif_color.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-199)

Источник: [tiffio.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-645) · [Адаптер LMX: image.lm2:79712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79712) · [tif_color.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-199)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_34f84cf4f4f0c972"></a>
## `XYZtoRGB24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@float` | Входной массив трёх компонент CIE XYZ. † |
| `arg2` | `@uint8_t` | Выходной массив трёх 8-битных компонент RGB. † |

```c
extern void XYZtoRGB24 ( float * , uint8_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`XYZtoRGB24`](../image.lm2#L80594):**

```lm2
image\tiff\libtiff\XYZtoRGB24(input_arg1 input_arg2)
```

**Реализация C:** [tif_luv.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-858)

Источник: [tiffio.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:80588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80588) · [tif_luv.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-858)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1487229d27c7dc59"></a>
## `uv_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@double` | Место возврата декодированной координаты цветности u′. † |
| `arg2` | `@double` | Место возврата декодированной координаты цветности v′. † |
| `arg3` | `int` | Квантованный индекс цветности для декодирования. † |

**Тип результата LMX:** `int`.

```c
extern int uv_decode ( double * , double * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`uv_decode`](../image.lm2#L80554):**

```lm2
image\tiff\libtiff\uv_decode(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_1487229d27c7dc59"></a>
**Пример на LMX · `uv_decode`**

Сверим ответ `uv_decode` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\tiff\libtiff\uv_decode(inputDouble1 inputDouble2 inputInt3)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tif_luv.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-993)

Источник: [tiffio.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:80546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-80546) · [tif_luv.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-993)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1d060f56690b4b9b"></a>
## `uv_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `double` | Входная координата цветности CIE u′ для кодирования. † |
| `arg2` | `double` | Входная координата цветности CIE v′ для кодирования. † |
| `arg3` | `int` | Метод кодирования SGILOG, выбирающий квантование с дизерингом или без него. † |

**Тип результата LMX:** `int`.

```c
extern int uv_encode ( double , double , int )
```

**Нативный результат:** `int`.

**Форма вызова [`uv_encode`](../image.lm2#L79499):**

```lm2
image\tiff\libtiff\uv_encode(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_1d060f56690b4b9b"></a>
**Пример на LMX · `uv_encode`**

Сверим ответ `uv_encode` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\tiff\libtiff\uv_encode(inputDouble1 inputDouble2 inputInt3)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tif_luv.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-962)

Источник: [tiffio.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-631) · [Адаптер LMX: image.lm2:79491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79491) · [tif_luv.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-962)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)
