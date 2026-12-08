# knowledge_extra:libtiff — справка по методам

Закреплённая версия исходников: `4.7.2`. Лицензия: Разрешительная лицензия TIFF и разрешительные уведомления Berkeley с требованием указания авторства LZW; port/getopt — BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

**Форма вызова [`LogL10fromY`](../image.lm2#L80873):**

```lm2
image\tiff\libtiff\LogL10fromY(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-888)

Источник: [tiffio.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L630) · [tif_luv.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L888)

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

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0.0. Пример не запускался (NOT_RUN).

**Форма вызова [`LogL10toY`](../image.lm2#L80743):**

```lm2
image\tiff\libtiff\LogL10toY(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-878)

Источник: [tiffio.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L617) · [tif_luv.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L878)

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

**Форма вызова [`LogL16fromY`](../image.lm2#L80879):**

```lm2
image\tiff\libtiff\LogL16fromY(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-810)

Источник: [tiffio.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L629) · [tif_luv.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L810)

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

**Форма вызова [`LogL16toY`](../image.lm2#L80748):**

```lm2
image\tiff\libtiff\LogL16toY(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-796)

Источник: [tiffio.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L616) · [tif_luv.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L796)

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

**Форма вызова [`LogLuv24fromXYZ`](../image.lm2#L81965):**

```lm2
image\tiff\libtiff\LogLuv24fromXYZ(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1057)

Источник: [tiffio.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L632) · [tif_luv.c:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1057)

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

**Форма вызова [`LogLuv24toXYZ`](../image.lm2#L82072):**

```lm2
image\tiff\libtiff\LogLuv24toXYZ(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1027)

Источник: [tiffio.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L620) · [tif_luv.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1027)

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

**Форма вызова [`LogLuv32fromXYZ`](../image.lm2#L81971):**

```lm2
image\tiff\libtiff\LogLuv32fromXYZ(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1198)

Источник: [tiffio.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L633) · [tif_luv.c:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1198)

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

**Форма вызова [`LogLuv32toXYZ`](../image.lm2#L82078):**

```lm2
image\tiff\libtiff\LogLuv32toXYZ(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1173)

Источник: [tiffio.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L621) · [tif_luv.c:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1173)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dca1c65fad6c17d4"></a>
## `TIFFAccessTagMethods`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `@TIFFTagMethods`.

```c
extern TIFFTagMethods * TIFFAccessTagMethods ( TIFF * )
```

* Это обеспечивает доступ для чтения/записи к TIFFTagMethods в structure TIFF * для кода приложения без предоставления доступа к частной * structure TIFF.

**Нативный результат:** `TIFFTagMethods *`.

**Форма вызова [`TIFFAccessTagMethods`](../image.lm2#L82320):**

```lm2
image\tiff\libtiff\TIFFAccessTagMethods(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_extension.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-58)

Источник: [tif_extension.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L53) · [tiffio.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L380) · [tif_extension.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L58)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2a83eef3b8fde6e7"></a>
## `TIFFCIELabToRGBInit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFCIELabToRGB` | Инициализируемое состояние преобразования CIELab/XYZ в RGB. † |
| `arg2` | `@const_TIFFDisplay` | Параметры цветопередачи и гаммы устройства, копируемые в состояние преобразования. † |
| `arg3` | `@float` | Компоненты CIE XYZ опорного белого. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCIELabToRGBInit ( TIFFCIELabToRGB * , const TIFFDisplay * , float * )
```

Выделите structure состояний преобразования и создайте таблицы look_up для преобразований Yr,Yb,Yg <=> r,g,b.

**Нативный результат:** `int`.

**Форма вызова [`TIFFCIELabToRGBInit`](../image.lm2#L80946):**

```lm2
image\tiff\libtiff\TIFFCIELabToRGBInit(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_color.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-135)

Источник: [tif_color.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L131) · [tiffio.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L637) · [tif_color.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_600338a7ca3e5721"></a>
## `TIFFCIELabToXYZ`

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

Преобразование значения цвета из пространства CIE L*a*b* 1976 в CIE XYZ..

**Нативный результат:** `void`.

**Форма вызова [`TIFFCIELabToXYZ`](../image.lm2#L80968):**

```lm2
image\tiff\libtiff\TIFFCIELabToXYZ(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_color.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-43)

Источник: [tif_color.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L40) · [tiffio.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L639) · [tif_color.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L43)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d7d9a70488e0fc69"></a>
## `TIFFCheckTile`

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

Проверьте координату (x,y,z,s) по границам изображения.

**Нативный результат:** `int`.

**Форма вызова [`TIFFCheckTile`](../image.lm2#L81857):**

```lm2
image\tiff\libtiff\TIFFCheckTile(input_tif input_x input_y input_z input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-109)

Источник: [tif_tile.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L105) · [tiffio.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L559)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5ee4b887845d9bf6"></a>
## `TIFFCheckpointDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCheckpointDirectory ( TIFF * )
```

Подобно TIFFWriteDirectory(), записывает каталог, но оставляет все structure данных в memory, чтобы их можно было записать снова. Это сделает частично записанный файл TIFF доступным для чтения до его успешного завершения/закрытия.

**Нативный результат:** `int`.

**Форма вызова [`TIFFCheckpointDirectory`](../image.lm2#L82195):**

```lm2
image\tiff\libtiff\TIFFCheckpointDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirwrite.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-292)

Источник: [tif_dirwrite.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L286) · [tiffio.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L458) · [tif_dirwrite.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L292)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dbb674a8e648e521"></a>
## `TIFFCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | pointer TIFF. |

```c
extern void TIFFCleanup ( TIFF * tif )
```

Вспомогательная function для освобождения structure TIFF. Данная structure будет полностью освобождена, поэтому вам следует сохранить handle открытого файла и pointer на процедуру закрытия во внешних переменных перед вызовом _TIFFCleanup(), если они вам понадобятся для закрытия файла.

**Нативный результат:** `void`.

**Форма вызова [`TIFFCleanup`](../image.lm2#L82509):**

```lm2
image\tiff\libtiff\TIFFCleanup(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_close.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-44)

Источник: [tif_close.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L35) · [tiffio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L384)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_af73a2540ee87539"></a>
## `TIFFClientOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const_char_ptr` | Режим открытия файла и специальные параметры режима TIFF. † |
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

**Форма вызова [`TIFFClientOpen`](../image.lm2#L80790):**

```lm2
image\tiff\libtiff\TIFFClientOpen(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-289)

Источник: [tiffio.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L547) · [tif_open.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L289)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3ef190a6aebffb71"></a>
## `TIFFClientOpenExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const_char_ptr` | Режим открытия файла и специальные параметры режима TIFF. † |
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

**Форма вызова [`TIFFClientOpenExt`](../image.lm2#L80820):**

```lm2
image\tiff\libtiff\TIFFClientOpenExt(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_opts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-300)

Источник: [tiffio.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L551) · [tif_open.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4cedcf31d41fe72"></a>
## `TIFFClientdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `thandle_t`.

```c
extern thandle_t TIFFClientdata ( TIFF * )
```

Вернуть клиентские данные открытого файла.

**Нативный результат:** `thandle_t`.

**Форма вызова [`TIFFClientdata`](../image.lm2#L82346):**

```lm2
image\tiff\libtiff\TIFFClientdata(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-835)

Источник: [tif_open.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L832) · [tiffio.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L417) · [tif_open.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L835)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_29dfd2be8f6a5fce"></a>
## `TIFFClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | pointer TIFF. |

```c
extern void TIFFClose ( TIFF * tif )
```

Закройте ранее открытый файл TIFF.

TIFFClose закрывает файл, который ранее был открыт с помощью TIFFOpen().
Все буферизованные данные сбрасываются в файл, включая содержимое текущего каталога (если оно изменено); и все ресурсы будут восстановлены.

**Нативный результат:** `void`.

**Форма вызова [`TIFFClose`](../image.lm2#L82515):**

```lm2
image\tiff\libtiff\TIFFClose(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_close.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-155)

Источник: [tif_close.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L145) · [tiffio.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L385)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_843d1824801f5d1f"></a>
## `TIFFComputeStrip`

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

Вычислите, в какой полосе находится значение (строка, выборка).

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFComputeStrip`](../image.lm2#L81763):**

```lm2
image\tiff\libtiff\TIFFComputeStrip(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-35)

Источник: [tif_strip.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L32) · [tiffio.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L566) · [tif_strip.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L35)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e7ff8f0f575ff3c8"></a>
## `TIFFComputeTile`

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

Вычислите, в какой плитке находится значение (x,y,z,s).

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFComputeTile`](../image.lm2#L81875):**

```lm2
image\tiff\libtiff\TIFFComputeTile(input_tif input_x input_y input_z input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-35)

Источник: [tif_tile.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L32) · [tiffio.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L557)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6bf1c0aec1268038"></a>
## `TIFFCreateCustomDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@const_TIFFFieldArray` | Массив определений полей пользовательского каталога TIFF. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCreateCustomDirectory ( TIFF * , const TIFFFieldArray * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFCreateCustomDirectory`](../image.lm2#L81328):**

```lm2
image\tiff\libtiff\TIFFCreateCustomDirectory(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1742)

Источник: [tiffio.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L446) · [tif_dir.c:1742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1742)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_23b071c619d9eab0"></a>
## `TIFFCreateDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCreateDirectory ( TIFF * )
```

Настройка нового каталога. Должны ли мы автоматически вызывать TIFFWriteDirectory(), если текущий грязный?

Вновь созданный каталог не будет существовать в файле до тех пор, пока не будет вызвана TIFFWriteDirectory(), TIFFFlush() или TIFFClose().

**Нативный результат:** `int`.

**Форма вызова [`TIFFCreateDirectory`](../image.lm2#L82201):**

```lm2
image\tiff\libtiff\TIFFCreateDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1730)

Источник: [tif_dir.c:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1723) · [tiffio.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L445) · [tif_dir.c:1730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1730)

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

**Форма вызова [`TIFFCreateEXIFDirectory`](../image.lm2#L82206):**

```lm2
image\tiff\libtiff\TIFFCreateEXIFDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1767)

Источник: [tiffio.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L447) · [tif_dir.c:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1767)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_38b3ee78405a08cc"></a>
## `TIFFCreateGPSDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFCreateGPSDirectory ( TIFF * )
```

Создает каталог EXIF GPS custom.

**Нативный результат:** `int`.

**Форма вызова [`TIFFCreateGPSDirectory`](../image.lm2#L82212):**

```lm2
image\tiff\libtiff\TIFFCreateGPSDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1777)

Источник: [tif_dir.c:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1774) · [tiffio.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L448) · [tif_dir.c:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1777)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_20a04f8ee4e0230f"></a>
## `TIFFCurrentDirOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFCurrentDirOffset ( TIFF * )
```

Возвращает offset файла текущего каталога.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFCurrentDirOffset`](../image.lm2#L82384):**

```lm2
image\tiff\libtiff\TIFFCurrentDirOffset(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2260)

Источник: [tif_dir.c:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2257) · [tiffio.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L437) · [tif_dir.c:2260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2260)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_868688993e9bc2fe"></a>
## `TIFFCurrentDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tdir_t`.

```c
extern tdir_t TIFFCurrentDirectory ( TIFF * )
```

Возвращает index текущего каталога.

**Нативный результат:** `tdir_t`.

**Форма вызова [`TIFFCurrentDirectory`](../image.lm2#L82330):**

```lm2
image\tiff\libtiff\TIFFCurrentDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-876)

Источник: [tif_open.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L873) · [tiffio.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L435) · [tif_open.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L876)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7887e78c9af88c88"></a>
## `TIFFCurrentRow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFCurrentRow ( TIFF * )
```

Возвращает текущую строку, читаемую/записываемую.

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFCurrentRow`](../image.lm2#L82356):**

```lm2
image\tiff\libtiff\TIFFCurrentRow(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-871)

Источник: [tif_open.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L868) · [tiffio.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L434) · [tif_open.c:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L871)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_30d158839436359e"></a>
## `TIFFCurrentStrip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFCurrentStrip ( TIFF * )
```

Возвратная токовая полоса.

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFCurrentStrip`](../image.lm2#L82362):**

```lm2
image\tiff\libtiff\TIFFCurrentStrip(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-881)

Источник: [tif_open.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L878) · [tiffio.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L438) · [tif_open.c:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L881)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_271b4d4a42e5ff5b"></a>
## `TIFFCurrentTile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFCurrentTile ( TIFF * tif )
```

Вернуть текущую плитку.

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFCurrentTile`](../image.lm2#L82455):**

```lm2
image\tiff\libtiff\TIFFCurrentTile(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-886)

Источник: [tif_open.c:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L883) · [tiffio.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b8fc4b2cb6320a09"></a>
## `TIFFDataWidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `TIFFDataType` | Тип данных TIFF, размер хранения которого запрашивается. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFDataWidth ( TIFFDataType )
```

таблица ширины datatype тегов в файле TIFF.

Возвращаемый размер TIFFDataType в файле TIFF в byte

**Нативный результат:** `int`.

**Форма вызова [`TIFFDataWidth`](../image.lm2#L80481):**

```lm2
image\tiff\libtiff\TIFFDataWidth(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-695)

Источник: [tif_dirinfo.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L692) · [tiffio.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588) · [tif_dirinfo.c:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L695)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7f9680242e78a362"></a>
## `TIFFDefaultStripSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `request` | `uint32_t` | Запрашиваемое число строк в полосе; ноль выбирает значение библиотеки по умолчанию. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFDefaultStripSize ( TIFF * tif , uint32_t request )
```

Вычислите размер полосы по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то размер полосы выбираем согласно определенной эвристике.

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFDefaultStripSize`](../image.lm2#L81509):**

```lm2
image\tiff\libtiff\TIFFDefaultStripSize(input_tif input_request)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-252)

Источник: [tif_strip.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L246) · [tiffio.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L413)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b1cf2f88c39b7d4e"></a>
## `TIFFDefaultTileSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@uint32_t` | Запрашиваемая ширина плитки на входе и скорректированная ширина или значение по умолчанию на выходе. † |
| `arg3` | `@uint32_t` | Запрашиваемая высота плитки на входе и скорректированная высота или значение по умолчанию на выходе. † |

```c
extern void TIFFDefaultTileSize ( TIFF * , uint32_t * , uint32_t * )
```

Вычислите размер плитки по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то мы выбираем размер согласно определенной эвристике.

**Нативный результат:** `void`.

**Форма вызова [`TIFFDefaultTileSize`](../image.lm2#L81343):**

```lm2
image\tiff\libtiff\TIFFDefaultTileSize(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-260)

Источник: [tif_tile.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L254) · [tiffio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L414) · [tif_tile.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L260)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3f451298305ee3fb"></a>
## `TIFFDeferStrileArrayWriting`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFDeferStrileArrayWriting ( TIFF * )
```

Это расширенная function записи, которую необходимо использовать в определенной последовательности и обычно вместе с TIFFForceStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — изменить расположение array [Strip/Tile][Offsets/ByteCounts] в файле. Точнее, при вызове TIFFWriteCheck() записи тегов для этих array будут записаны с type = count = offset = 0 в качестве временного значения.

Его эффект действителен только для текущего каталога и до первого вызова TIFFWriteDirectory() и будет сброшен при смене каталога.

Типичная последовательность вызовов:
TIFFOpen() [ TIFFCreateDirectory(tif) ] Установить field с вызовами TIFFSetField(tif, ...) TIFFDeferStrileArrayWriting(tif) TIFFWriteCheck(tif, ...) TIFFWriteDirectory(tif) ... потенциально создать другие каталоги и вернуться в указанный выше каталог TIFFForceStrileArrayWriting(tif): создать array в конце файла

Возвращает 1 в случае успеха и 0 в противном случае.

**Нативный результат:** `int`.

**Форма вызова [`TIFFDeferStrileArrayWriting`](../image.lm2#L82221):**

```lm2
image\tiff\libtiff\TIFFDeferStrileArrayWriting(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirwrite.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-268)

Источник: [tif_dirwrite.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L243) · [tiffio.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L460) · [tif_dirwrite.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L268)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e592f8646a758913"></a>
## `TIFFError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg2` | `const_char_ptr` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFError ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_error.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-46)

Источник: [tiffio.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L498) · [tif_error.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L46)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_44446e60d02774c0"></a>
## `TIFFErrorExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `thandle_t` | Клиентский дескриптор, передаваемый расширенному обработчику диагностики. † |
| `arg2` | `const_char_ptr` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg3` | `const_char_ptr` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFErrorExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFErrorExt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_error.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-63)

Источник: [tiffio.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L500) · [tif_error.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L63)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_41497ac628389a63"></a>
## `TIFFErrorExtR`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const_char_ptr` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg3` | `const_char_ptr` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFErrorExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFErrorExtR`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_error.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-107)

Источник: [tiffio.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L513) · [tif_error.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b679ebb18f145e9c"></a>
## `TIFFFdOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Уже открытый файловый дескриптор для ввода и вывода TIFF. † |
| `arg2` | `const_char_ptr` | Имя файла, сохраняемое для диагностики TIFF. † |
| `arg3` | `const_char_ptr` | Режим доступа к файлу и специальные параметры открытия TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFFdOpen ( int , const char * , const char * )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFFdOpen`](../image.lm2#L80893):**

```lm2
image\tiff\libtiff\TIFFFdOpen(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tif_unix.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-210) · [tif_win32.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-209)

Источник: [tiffio.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L544)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_409086e7d13acead"></a>
## `TIFFFdOpenExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Уже открытый файловый дескриптор для ввода и вывода TIFF. † |
| `arg2` | `const_char_ptr` | Имя файла, сохраняемое для диагностики TIFF. † |
| `arg3` | `const_char_ptr` | Режим доступа к файлу и специальные параметры открытия TIFF. † |
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFFdOpenExt ( int , const char * , const char * , TIFFOpenOptions * opts )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFFdOpenExt`](../image.lm2#L80909):**

```lm2
image\tiff\libtiff\TIFFFdOpenExt(input_arg1 input_arg2 input_arg3 input_opts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tif_unix.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-215) · [tif_win32.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-214)

Источник: [tiffio.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L545)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5b670b232d17c9f4"></a>
## `TIFFFieldDataType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `TIFFDataType`.

```c
extern TIFFDataType TIFFFieldDataType ( const TIFFField * )
```

**Нативный результат:** `TIFFDataType`.

**Форма вызова [`TIFFFieldDataType`](../image.lm2#L82552):**

```lm2
image\tiff\libtiff\TIFFFieldDataType(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-959)

Источник: [tiffio.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L357) · [tif_dirinfo.c:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L959)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_23a61b4e5c0db6ca"></a>
## `TIFFFieldIsAnonymous`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldIsAnonymous ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldIsAnonymous`](../image.lm2#L82570):**

```lm2
image\tiff\libtiff\TIFFFieldIsAnonymous(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-967)

Источник: [tiffio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L367) · [tif_dirinfo.c:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L967)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_913e1579e5066dd2"></a>
## `TIFFFieldName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * TIFFFieldName ( const TIFFField * )
```

**Нативный результат:** `const char *`.

**Форма вызова [`TIFFFieldName`](../image.lm2#L82561):**

```lm2
image\tiff\libtiff\TIFFFieldName(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-957)

Источник: [tiffio.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L356) · [tif_dirinfo.c:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L957)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8489bb758c25b9d5"></a>
## `TIFFFieldPassCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldPassCount ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldPassCount`](../image.lm2#L82575):**

```lm2
image\tiff\libtiff\TIFFFieldPassCount(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-961)

Источник: [tiffio.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L358) · [tif_dirinfo.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L961)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0c2100868675643c"></a>
## `TIFFFieldReadCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldReadCount ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldReadCount`](../image.lm2#L82580):**

```lm2
image\tiff\libtiff\TIFFFieldReadCount(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-963)

Источник: [tiffio.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L359) · [tif_dirinfo.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L963)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5230f1cf4da420d7"></a>
## `TIFFFieldSetGetCountSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldSetGetCountSize ( const TIFFField * )
```

Возвращает размер parameter count функций TIFFSetField() и TIFFGetField(), а также, если это необходимо: 0=none, 2=uint16_t, 4=uint32_t

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldSetGetCountSize`](../image.lm2#L82587):**

```lm2
image\tiff\libtiff\TIFFFieldSetGetCountSize(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-815)

Источник: [tif_dirinfo.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L811) · [tiffio.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L364) · [tif_dirinfo.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L815)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e14f409ed493cebb"></a>
## `TIFFFieldSetGetSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldSetGetSize ( const TIFFField * )
```

Возвращает размер внутренней памяти TIFFSetGetFieldType в byte. TIFFSetField() и TIFFGetField() должны предоставить соответствующий parameter. Заменяет внутренние function _TIFFDataSize() и _TIFFSetGetFieldSize() на доступную теперь внешнюю function TIFFFieldSetGetSize().

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldSetGetSize`](../image.lm2#L82595):**

```lm2
image\tiff\libtiff\TIFFFieldSetGetSize(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-731)

Источник: [tif_dirinfo.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L725) · [tiffio.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L362) · [tif_dirinfo.c:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L731)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a32cf226c4f86d2c"></a>
## `TIFFFieldTag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFFieldTag ( const TIFFField * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFFieldTag`](../image.lm2#L82609):**

```lm2
image\tiff\libtiff\TIFFFieldTag(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-955)

Источник: [tiffio.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L355) · [tif_dirinfo.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L955)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2fc87dccb6479729"></a>
## `TIFFFieldWithName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const_char_ptr` | Имя зарегистрированного поля TIFF для поиска. † |

**Тип результата LMX:** `@const_TIFFField`.

```c
extern const TIFFField * TIFFFieldWithName ( TIFF * , const char * )
```

**Нативный результат:** `const TIFFField *`.

**Форма вызова [`TIFFFieldWithName`](../image.lm2#L81161):**

```lm2
image\tiff\libtiff\TIFFFieldWithName(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-944)

Источник: [tiffio.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L353) · [tif_dirinfo.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L944)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1945b6f1842bfd18"></a>
## `TIFFFieldWithTag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |

**Тип результата LMX:** `@const_TIFFField`.

```c
extern const TIFFField * TIFFFieldWithTag ( TIFF * , uint32_t )
```

**Нативный результат:** `const TIFFField *`.

**Форма вызова [`TIFFFieldWithTag`](../image.lm2#L81460):**

```lm2
image\tiff\libtiff\TIFFFieldWithTag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-933)

Источник: [tiffio.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L352) · [tif_dirinfo.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L933)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_08a1474bca012659"></a>
## `TIFFFieldWriteCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_TIFFField` | Описание тега TIFF и представления его поля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFieldWriteCount ( const TIFFField * )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFFieldWriteCount`](../image.lm2#L82600):**

```lm2
image\tiff\libtiff\TIFFFieldWriteCount(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-965)

Источник: [tiffio.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L360) · [tif_dirinfo.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L965)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_90a5af98a126e695"></a>
## `TIFFFileName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * TIFFFileName ( TIFF * )
```

Вернуть имя открытого файла.

**Нативный результат:** `const char *`.

**Форма вызова [`TIFFFileName`](../image.lm2#L82183):**

```lm2
image\tiff\libtiff\TIFFFileName(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-805)

Источник: [tif_open.c:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L802) · [tiffio.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L496) · [tif_open.c:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L805)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8529c80af56ed092"></a>
## `TIFFFileno`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFileno ( TIFF * )
```

Возвращает descriptor ввода-вывода открытого файла.

**Нативный результат:** `int`.

**Форма вызова [`TIFFFileno`](../image.lm2#L82227):**

```lm2
image\tiff\libtiff\TIFFFileno(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-820)

Источник: [tif_open.c:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L817) · [tiffio.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L415) · [tif_open.c:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L820)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_76e0c4e696c94d70"></a>
## `TIFFFindCODEC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Идентификатор схемы сжатия TIFF. † |

**Тип результата LMX:** `@const_TIFFCodec`.

```c
extern const TIFFCodec * TIFFFindCODEC ( uint16_t )
```

**Нативный результат:** `const TIFFCodec *`.

**Форма вызова [`TIFFFindCODEC`](../image.lm2#L82716):**

```lm2
image\tiff\libtiff\TIFFFindCODEC(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_compress.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-214)

Источник: [tiffio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L316) · [tif_compress.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L214)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_bf185ab1a2612a30"></a>
## `TIFFFindField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |
| `arg3` | `TIFFDataType` | Требуемый тип данных поля TIFF либо TIFF_ANY для любого типа. † |

**Тип результата LMX:** `@const_TIFFField`.

```c
extern const TIFFField * TIFFFindField ( TIFF * , uint32_t , TIFFDataType )
```

**Нативный результат:** `const TIFFField *`.

**Форма вызова [`TIFFFindField`](../image.lm2#L81565):**

```lm2
image\tiff\libtiff\TIFFFindField(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-881)

Источник: [tiffio.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L351) · [tif_dirinfo.c:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L881)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f6195af5dbe83e48"></a>
## `TIFFFlush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFlush ( TIFF * tif )
```

Библиотека TIFF.

**Нативный результат:** `int`.

**Форма вызова [`TIFFFlush`](../image.lm2#L82403):**

```lm2
image\tiff\libtiff\TIFFFlush(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_flush.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-30)

Источник: [tif_flush.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L25) · [tiffio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L386)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_559f8fa69fd607f2"></a>
## `TIFFFlushData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFFlushData ( TIFF * tif )
```

Сбросить буферизованные данные в файл.

Фрэнк Вармердам'2000: Я изменил это, чтобы возвращать 1, если TIFF_BEENWRITING не установлен, так что TIFFFlush() продолжит запись каталога.
В документации говорится, что возврат 1 является индикатором ошибки, но отсутствие записи не является ошибкой.  Надеюсь, это не создаст проблем для других людей.

**Нативный результат:** `int`.

**Форма вызова [`TIFFFlushData`](../image.lm2#L82409):**

```lm2
image\tiff\libtiff\TIFFFlushData(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_flush.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-146)

Источник: [tif_flush.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L137) · [tiffio.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L387)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b15fa1d0e83e876a"></a>
## `TIFFForceStrileArrayWriting`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFForceStrileArrayWriting ( TIFF * )
```

Это расширенная function записи, которую необходимо использовать в определенной последовательности и вместе с TIFFDeferStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — принудительно записать array [Strip/Tile][Offsets/ByteCounts] в конец файла, когда они еще не были перезаписаны.

Типичная последовательность вызовов:
TIFFOpen() [ TIFFCreateDirectory(tif) ] Установить field с вызовами TIFFSetField(tif, ...) TIFFDeferStrileArrayWriting(tif) TIFFWriteCheck(tif, ...) TIFFWriteDirectory(tif) ... потенциально создать другие каталоги и вернуться в указанный выше каталог TIFFForceStrileArrayWriting(tif)

Возвращает 1 в случае успеха и 0 в противном случае.

**Нативный результат:** `int`.

**Форма вызова [`TIFFForceStrileArrayWriting`](../image.lm2#L82235):**

```lm2
image\tiff\libtiff\TIFFForceStrileArrayWriting(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_flush.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-76)

Источник: [tif_flush.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L57) · [tiffio.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L461) · [tif_flush.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L76)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8689ece2a64e6379"></a>
## `TIFFFreeDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

```c
extern void TIFFFreeDirectory ( TIFF * )
```

Освободите storage, связанное с каталогом.

**Нативный результат:** `void`.

**Форма вызова [`TIFFFreeDirectory`](../image.lm2#L82393):**

```lm2
image\tiff\libtiff\TIFFFreeDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1659)

Источник: [tif_dir.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1656) · [tiffio.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L444) · [tif_dir.c:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1659)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4cf7b52b520f4da9"></a>
## `TIFFGetBitRevTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Ненулевое значение выбирает таблицу обращения порядка битов; ноль выбирает тождественную таблицу. † |

**Тип результата LMX:** `const_uchar_ptr`.

```c
extern const unsigned char * TIFFGetBitRevTable ( int )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`TIFFGetBitRevTable`](../image.lm2#L80734):**

```lm2
image\tiff\libtiff\TIFFGetBitRevTable(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-305)

Источник: [tiffio.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L603) · [tif_swab.c:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L305)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2086fcb9db45882b"></a>
## `TIFFGetClientInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const_char_ptr` | Имя записи клиентских данных данного дескриптора TIFF. † |

**Тип результата LMX:** `@`.

```c
extern void * TIFFGetClientInfo ( TIFF * , const char * )
```

**Нативный результат:** `void *`.

**Форма вызова [`TIFFGetClientInfo`](../image.lm2#L81150):**

```lm2
image\tiff\libtiff\TIFFGetClientInfo(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_extension.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-64)

Источник: [tiffio.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L381) · [tif_extension.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L64)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_187370964aacabcd"></a>
## `TIFFGetCloseProc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFCloseProc`.

```c
extern TIFFCloseProc TIFFGetCloseProc ( TIFF * )
```

Возвращает pointer на method закрытия файла.

**Нативный результат:** `TIFFCloseProc`.

**Форма вызова [`TIFFGetCloseProc`](../image.lm2#L82117):**

```lm2
image\tiff\libtiff\TIFFGetCloseProc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-934)

Источник: [tif_open.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L931) · [tiffio.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L430) · [tif_open.c:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L934)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_581ba05e313b9013"></a>
## `TIFFGetConfiguredCODECs`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@TIFFCodec`.

```c
extern TIFFCodec * TIFFGetConfiguredCODECs ( void )
```

Получить список настроенных кодеков, как встроенных, так и зарегистрированных пользователем. Вызывающая сторона несет ответственность за освобождение этой structure.

**Результат:** возвращает array record TIFFCodec (последняя record должна быть NULL) или NULL, если function не удалась.

**Форма вызова [`TIFFGetConfiguredCODECs`](../image.lm2#L82098):**

```lm2
image\tiff\libtiff\TIFFGetConfiguredCODECs()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tif_compress.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-285)

Источник: [tif_compress.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L277) · [tiffio.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L320)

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

Источник: [tiffio.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L388)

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

Источник: [tiffio.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L390)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_137116ccc523adf8"></a>
## `TIFFGetMapFileProc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFMapFileProc`.

```c
extern TIFFMapFileProc TIFFGetMapFileProc ( TIFF * )
```

Возвращает pointer на method отображения memory.

**Нативный результат:** `TIFFMapFileProc`.

**Форма вызова [`TIFFGetMapFileProc`](../image.lm2#L82127):**

```lm2
image\tiff\libtiff\TIFFGetMapFileProc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-944)

Источник: [tif_open.c:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L941) · [tiffio.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L432) · [tif_open.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L944)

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

**Форма вызова [`TIFFGetMaxCompressionRatio`](../image.lm2#L82464):**

```lm2
image\tiff\libtiff\TIFFGetMaxCompressionRatio(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_compress.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-195)

Источник: [tiffio.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L587)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2ddc4c296b2d696d"></a>
## `TIFFGetMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFGetMode ( TIFF * )
```

Вернитесь в режим чтения/записи.

**Нативный результат:** `int`.

**Форма вызова [`TIFFGetMode`](../image.lm2#L82241):**

```lm2
image\tiff\libtiff\TIFFGetMode(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-850)

Источник: [tif_open.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L847) · [tiffio.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L419) · [tif_open.c:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L850)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cdc2701fa9b2720b"></a>
## `TIFFGetReadProc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFReadWriteProc`.

```c
extern TIFFReadWriteProc TIFFGetReadProc ( TIFF * )
```

Возвращает pointer на method чтения файла.

**Нативный результат:** `TIFFReadWriteProc`.

**Форма вызова [`TIFFGetReadProc`](../image.lm2#L82137):**

```lm2
image\tiff\libtiff\TIFFGetReadProc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-919)

Источник: [tif_open.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L916) · [tiffio.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L427) · [tif_open.c:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L919)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c19e78d8cd579d7f"></a>
## `TIFFGetSeekProc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFSeekProc`.

```c
extern TIFFSeekProc TIFFGetSeekProc ( TIFF * )
```

Возвращает pointer на method поиска файла.

**Нативный результат:** `TIFFSeekProc`.

**Форма вызова [`TIFFGetSeekProc`](../image.lm2#L82153):**

```lm2
image\tiff\libtiff\TIFFGetSeekProc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-929)

Источник: [tif_open.c:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L926) · [tiffio.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L429) · [tif_open.c:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L929)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_792bd1bd025a65c6"></a>
## `TIFFGetSizeProc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFSizeProc`.

```c
extern TIFFSizeProc TIFFGetSizeProc ( TIFF * )
```

Возвращает pointer на method запроса размера файла.

**Нативный результат:** `TIFFSizeProc`.

**Форма вызова [`TIFFGetSizeProc`](../image.lm2#L82163):**

```lm2
image\tiff\libtiff\TIFFGetSizeProc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-939)

Источник: [tif_open.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L936) · [tiffio.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L431) · [tif_open.c:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L939)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_415a7315472816f7"></a>
## `TIFFGetStrileByteCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strile` | `uint32_t` | Индекс полосы или плитки, для которой запрашивается число байтов или смещение в файле. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileByteCount ( TIFF * tif , uint32_t strile )
```

Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetStrileByteCount`](../image.lm2#L81521):**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCount(input_tif input_strile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirread.c:8524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8524)

Источник: [tif_dirread.c:8522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8522) · [tiffio.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L606)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4f686f54d79ca21"></a>
## `TIFFGetStrileByteCountWithErr`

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

Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetStrileByteCountWithErr`](../image.lm2#L81707):**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCountWithErr(input_tif input_strile input_pbErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirread.c:8531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8531)

Источник: [tif_dirread.c:8529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8529) · [tiffio.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L609)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7875a8ce1a075a56"></a>
## `TIFFGetStrileOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strile` | `uint32_t` | Индекс полосы или плитки, для которой запрашивается число байтов или смещение в файле. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileOffset ( TIFF * tif , uint32_t strile )
```

Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetStrileOffset`](../image.lm2#L81528):**

```lm2
image\tiff\libtiff\TIFFGetStrileOffset(input_tif input_strile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirread.c:8507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8507)

Источник: [tif_dirread.c:8505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8505) · [tiffio.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L605)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4d8378c3f655c3c"></a>
## `TIFFGetStrileOffsetWithErr`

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

Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFGetStrileOffsetWithErr`](../image.lm2#L81715):**

```lm2
image\tiff\libtiff\TIFFGetStrileOffsetWithErr(input_tif input_strile input_pbErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirread.c:8514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8514)

Источник: [tif_dirread.c:8512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8512) · [tiffio.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L607)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1b9d32b0a518e2f2"></a>
## `TIFFGetTagListCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFGetTagListCount ( TIFF * )
```

* Материалы, связанные с обработкой тегов и созданием пользовательских тегов.

Библиотека TIFF.

Различные процедуры поддерживают внешнее расширение набора тегов и другие возможности расширения приложения.

**Нативный результат:** `int`.

**Форма вызова [`TIFFGetTagListCount`](../image.lm2#L82247):**

```lm2
image\tiff\libtiff\TIFFGetTagListCount(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_extension.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-34)

Источник: [tif_extension.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L25) · [tiffio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L335) · [tiffio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L338) · [tif_extension.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L34)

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

**Форма вызова [`TIFFGetTagListEntry`](../image.lm2#L81192):**

```lm2
image\tiff\libtiff\TIFFGetTagListEntry(input_arg1 input_tag_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_extension.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-42)

Источник: [tiffio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L339) · [tif_extension.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L42)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f9b37096c068f4b2"></a>
## `TIFFGetUnmapFileProc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFUnmapFileProc`.

```c
extern TIFFUnmapFileProc TIFFGetUnmapFileProc ( TIFF * )
```

Возвращает pointer на method разображения memory.

**Нативный результат:** `TIFFUnmapFileProc`.

**Форма вызова [`TIFFGetUnmapFileProc`](../image.lm2#L82173):**

```lm2
image\tiff\libtiff\TIFFGetUnmapFileProc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-949)

Источник: [tif_open.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L946) · [tiffio.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L433) · [tif_open.c:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L949)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e431c40c18f4fcd4"></a>
## `TIFFGetVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * TIFFGetVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`TIFFGetVersion`](../image.lm2#L82087):**

```lm2
image\tiff\libtiff\TIFFGetVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tif_version.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_version.c&lang=ru#line-28)

Источник: [tiffio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d7db1f3e93a3fddb"></a>
## `TIFFGetWriteProc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `TIFFReadWriteProc`.

```c
extern TIFFReadWriteProc TIFFGetWriteProc ( TIFF * )
```

Возвращает pointer на method записи файла.

**Нативный результат:** `TIFFReadWriteProc`.

**Форма вызова [`TIFFGetWriteProc`](../image.lm2#L82143):**

```lm2
image\tiff\libtiff\TIFFGetWriteProc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-924)

Источник: [tif_open.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L921) · [tiffio.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L428) · [tif_open.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L924)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_afdb2f613c7e81d6"></a>
## `TIFFIsBigEndian`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsBigEndian ( TIFF * )
```

Возвращает ненулевое значение, если данный файл был записан в порядке обратного байта.

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsBigEndian`](../image.lm2#L82253):**

```lm2
image\tiff\libtiff\TIFFIsBigEndian(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-906)

Источник: [tif_open.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L903) · [tiffio.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L425) · [tif_open.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L906)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_155e1eadb483a51f"></a>
## `TIFFIsBigTIFF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsBigTIFF ( TIFF * )
```

Возвращает ненулевое значение, если данный файл имеет стиль BigTIFF.

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsBigTIFF`](../image.lm2#L82259):**

```lm2
image\tiff\libtiff\TIFFIsBigTIFF(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-914)

Источник: [tif_open.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L911) · [tiffio.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L426) · [tif_open.c:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L914)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c64e1b49f4c3aff0"></a>
## `TIFFIsByteSwapped`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsByteSwapped ( TIFF * )
```

Возвращайте ненулевое значение, если в файле есть данные с перестановкой byte.

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsByteSwapped`](../image.lm2#L82265):**

```lm2
image\tiff\libtiff\TIFFIsByteSwapped(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-891)

Источник: [tif_open.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L888) · [tiffio.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L422) · [tif_open.c:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L891)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f0701bb764382ae6"></a>
## `TIFFIsCODECConfigured`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Идентификатор схемы сжатия TIFF. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsCODECConfigured ( uint16_t )
```

Проверяем, есть ли у нас рабочий кодек для конкретной схемы кодирования.

**Результат:** возвращает 1, если кодек настроен и работает. В противном случае будет возвращен 0.

**Форма вызова [`TIFFIsCODECConfigured`](../image.lm2#L82707):**

```lm2
image\tiff\libtiff\TIFFIsCODECConfigured(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_codec.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=ru#line-146)

Источник: [tif_codec.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_codec.c#L139) · [tiffio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L319) · [tif_codec.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_codec.c#L146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c92fe91053e52bbf"></a>
## `TIFFIsMSB2LSB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsMSB2LSB ( TIFF * )
```

Возвращает ненулевое значение, если данные возвращаются в порядке bit от MSB до LSB.

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsMSB2LSB`](../image.lm2#L82271):**

```lm2
image\tiff\libtiff\TIFFIsMSB2LSB(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-901)

Источник: [tif_open.c:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L898) · [tiffio.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L424) · [tif_open.c:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L901)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_79772dcd77b41f63"></a>
## `TIFFIsTiled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsTiled ( TIFF * )
```

Возвращает ненулевое значение, если файл организован в виде плиток; ноль, если они организованы в виде полос.

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsTiled`](../image.lm2#L82277):**

```lm2
image\tiff\libtiff\TIFFIsTiled(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-866)

Источник: [tif_open.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L862) · [tiffio.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L421) · [tif_open.c:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L866)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_acbd6252251b79e4"></a>
## `TIFFIsUpSampled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFIsUpSampled ( TIFF * )
```

Возвращайте ненулевое значение, если данные возвращаются с повышенной выборкой.

**Нативный результат:** `int`.

**Форма вызова [`TIFFIsUpSampled`](../image.lm2#L82283):**

```lm2
image\tiff\libtiff\TIFFIsUpSampled(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-896)

Источник: [tif_open.c:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L893) · [tiffio.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L423) · [tif_open.c:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L896)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_86ece1600e0f5b9e"></a>
## `TIFFLastDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFLastDirectory ( TIFF * )
```

Возвращает указание того, находимся ли мы в последнем каталоге файла.

**Нативный результат:** `int`.

**Форма вызова [`TIFFLastDirectory`](../image.lm2#L82289):**

```lm2
image\tiff\libtiff\TIFFLastDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2266)

Источник: [tif_dir.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2262) · [tiffio.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L449) · [tif_dir.c:2266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2266)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ecc289faeb7dc23e"></a>
## `TIFFMergeFieldInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const_TIFFFieldInfo_array` | Массив дополнительных определений полей TIFF для регистрации. † |
| `arg3` | `uint32_t` | Количество определений полей в info. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFMergeFieldInfo ( TIFF * , const TIFFFieldInfo [ ] , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFMergeFieldInfo`](../image.lm2#L81126):**

```lm2
image\tiff\libtiff\TIFFMergeFieldInfo(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirinfo.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-1244)

Источник: [tiffio.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L666) · [tif_dirinfo.c:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L1244)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c3255f8fc70ac1b8"></a>
## `TIFFNumberOfDirectories`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `tdir_t`.

```c
extern tdir_t TIFFNumberOfDirectories ( TIFF * )
```

Подсчитайте количество каталогов в файле.

**Нативный результат:** `tdir_t`.

**Форма вызова [`TIFFNumberOfDirectories`](../image.lm2#L82336):**

```lm2
image\tiff\libtiff\TIFFNumberOfDirectories(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2069)

Источник: [tif_dir.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2066) · [tiffio.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L436) · [tif_dir.c:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2069)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d4b9df1ecb67ba36"></a>
## `TIFFNumberOfStrips`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFNumberOfStrips ( TIFF * )
```

Вычислите, сколько полосок в изображении.

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFNumberOfStrips`](../image.lm2#L82368):**

```lm2
image\tiff\libtiff\TIFFNumberOfStrips(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-76)

Источник: [tif_strip.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L73) · [tiffio.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L567) · [tif_strip.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L76)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_fe0f060a176adfa4"></a>
## `TIFFNumberOfTiles`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t TIFFNumberOfTiles ( TIFF * )
```

Вычислите, сколько плиток в изображении.

**Нативный результат:** `uint32_t`.

**Форма вызова [`TIFFNumberOfTiles`](../image.lm2#L82374):**

```lm2
image\tiff\libtiff\TIFFNumberOfTiles(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-146)

Источник: [tif_tile.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L143) · [tiffio.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L561) · [tif_tile.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_14f3b07949f990f4"></a>
## `TIFFOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const_char_ptr` | Режим открытия файла и специальные параметры режима TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFOpen ( const char * , const char * )
```

Откройте файл TIFF для чтения/записи.

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFOpen`](../image.lm2#L80724):**

```lm2
image\tiff\libtiff\TIFFOpen(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tif_unix.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-233) · [tif_win32.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-246)

Источник: [tif_unix.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L230) · [tiffio.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L537) · [tif_unix.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e1a1dc5ee55ded25"></a>
## `TIFFOpenExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const_char_ptr` | Режим открытия файла и специальные параметры режима TIFF. † |
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFOpenExt ( const char * , const char * , TIFFOpenOptions * opts )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFOpenExt`](../image.lm2#L80762):**

```lm2
image\tiff\libtiff\TIFFOpenExt(input_arg1 input_arg2 input_opts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tif_unix.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-238) · [tif_win32.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-251)

Источник: [tiffio.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L538) · [tif_unix.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L238)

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

**Форма вызова [`TIFFOpenOptionsAlloc`](../image.lm2#L82106):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsAlloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tif_open.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-80)

Источник: [tiffio.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

**Форма вызова [`TIFFOpenOptionsFree`](../image.lm2#L82533):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsFree(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-87)

Источник: [tiffio.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L518) · [tif_open.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L87)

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

**Форма вызова [`TIFFOpenOptionsSetErrorHandlerExtR`](../image.lm2#L80981):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(input_opts input_handler input_errorhandler_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-121)

Источник: [tiffio.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L529)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_50f31fb7d12463c3"></a>
## `TIFFOpenOptionsSetMaxCumulatedMemAlloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |
| `max_cumulated_mem_alloc` | `tmsize_t` | Максимальный суммарный размер выделенной памяти в байтах для дескриптора TIFF. † |

```c
extern void TIFFOpenOptionsSetMaxCumulatedMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_cumulated_mem_alloc )
```

Определите ограничение в byte для совокупного выделения memory, выполняемого libtiff для данного handle TIFF. Если для max_cumulated_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxSingleMemAlloc() не будут применяться.

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../image.lm2#L81019):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(input_opts input_max_cumulated_mem_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-106)

Источник: [tif_open.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L100) · [tiffio.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L523)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_70f4c4f33f29ecea"></a>
## `TIFFOpenOptionsSetMaxSingleMemAlloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |
| `max_single_mem_alloc` | `tmsize_t` | Максимально допустимый размер в байтах одного выделения памяти через дескриптор TIFF. † |

```c
extern void TIFFOpenOptionsSetMaxSingleMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_single_mem_alloc )
```

Определите ограничение в byte для одного memory allocation, выполняемого libtiff. Если для max_single_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxCumulatedMemAlloc() применяться не будут.

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsSetMaxSingleMemAlloc`](../image.lm2#L81032):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(input_opts input_max_single_mem_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-94)

Источник: [tif_open.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L89) · [tiffio.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L520)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a6bef27d58dc8fcf"></a>
## `TIFFOpenOptionsSetWarnAboutUnknownTags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |
| `warn_about_unknown_tags` | `int` | Признак выдачи предупреждений о неизвестных тегах TIFF. † |

```c
extern void TIFFOpenOptionsSetWarnAboutUnknownTags ( TIFFOpenOptions * opts , int warn_about_unknown_tags )
```

Должно ли выдаваться предупреждение при обнаружении неизвестного тега. По умолчанию — FALSE, поскольку libtiff 4.7.1.

**Нативный результат:** `void`.

**Форма вызова [`TIFFOpenOptionsSetWarnAboutUnknownTags`](../image.lm2#L81005):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(input_opts input_warn_about_unknown_tags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-115)

Источник: [tif_open.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L112) · [tiffio.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L526)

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

**Форма вызова [`TIFFOpenOptionsSetWarningHandlerExtR`](../image.lm2#L80993):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(input_opts input_handler input_warnhandler_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-129)

Источник: [tiffio.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L533)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0995f39b4a2e6f7d"></a>
## `TIFFOpenW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_wchar_t_ptr` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const_char_ptr` | Режим открытия файла и специальные параметры режима TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFOpenW ( const wchar_t * , const char * )
```

Откройте файл TIFF с именем файла в Юникоде для чтения/записи.

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFOpenW`](../image.lm2#L80833):**

```lm2
image\tiff\libtiff\TIFFOpenW(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tif_unix.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-279) · [tif_win32.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-302)

Источник: [tif_unix.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L276) · [tiffio.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L540) · [tif_unix.c:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L279)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7c022437737fc613"></a>
## `TIFFOpenWExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_wchar_t_ptr` | Имя TIFF-файла или клиентского потока, используемое также в диагностике. † |
| `arg2` | `const_char_ptr` | Режим открытия файла и специальные параметры режима TIFF. † |
| `opts` | `@TIFFOpenOptions` | Настройки открытия файла изображения TIFF. † |

**Тип результата LMX:** `@TIFF`.

```c
extern TIFF * TIFFOpenWExt ( const wchar_t * , const char * , TIFFOpenOptions * opts )
```

**Нативный результат:** `TIFF *`.

**Форма вызова [`TIFFOpenWExt`](../image.lm2#L80847):**

```lm2
image\tiff\libtiff\TIFFOpenWExt(input_arg1 input_arg2 input_opts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tif_unix.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-283) · [tif_win32.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-307)

Источник: [tiffio.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L541) · [tif_unix.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L283)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f9e78e8d853eec90"></a>
## `TIFFPrintDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@FILE` | Файловый поток C, используемый операцией. † |
| `arg3` | `long` | Флаги дополнительных сведений о каталоге для печати. † |

```c
extern void TIFFPrintDirectory ( TIFF * , FILE * , long )
```

Распечатайте содержимое текущего каталога в указанный файловый stream stdio.

**Нативный результат:** `void`.

**Форма вызова [`TIFFPrintDirectory`](../image.lm2#L81222):**

```lm2
image\tiff\libtiff\TIFFPrintDirectory(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_print.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=ru#line-248)

Источник: [tif_print.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_print.c#L244) · [tiffio.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L474) · [tif_print.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_print.c#L248)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_42836e305fd73d7b"></a>
## `TIFFRGBAImageBegin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFFRGBAImage` | Состояние преобразования RGBA, инициализированное из TIFF-изображения. † |
| `arg2` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg3` | `int` | Признак прекращения декодирования при обнаружении ошибки. † |
| `arg4` | `char_array_1024_parameter` | Предоставленный вызывающей стороной буфер на 1024 символа для диагностики при ошибке. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFRGBAImageBegin ( TIFFRGBAImage * , TIFF * , int , char [ 1024 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFRGBAImageBegin`](../image.lm2#L81048):**

```lm2
image\tiff\libtiff\TIFFRGBAImageBegin(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-311)

Источник: [tiffio.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L491) · [tif_getimage.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L311)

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

**Форма вызова [`TIFFRGBAImageEnd`](../image.lm2#L82542):**

```lm2
image\tiff\libtiff\TIFFRGBAImageEnd(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-254)

Источник: [tiffio.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L494) · [tif_getimage.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L254)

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

**Форма вызова [`TIFFRGBAImageGet`](../image.lm2#L81064):**

```lm2
image\tiff\libtiff\TIFFRGBAImageGet(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-590)

Источник: [tiffio.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L492) · [tif_getimage.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L590)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c3b86d9dcf1f64f7"></a>
## `TIFFRGBAImageOK`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `char_array_1024_parameter` | Предоставленный вызывающей стороной буфер на 1024 символа для диагностики при ошибке. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFRGBAImageOK ( TIFF * , char [ 1024 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`TIFFRGBAImageOK`](../image.lm2#L81112):**

```lm2
image\tiff\libtiff\TIFFRGBAImageOK(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-84)

Источник: [tiffio.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L490) · [tif_getimage.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L84)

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

**Форма вызова [`TIFFRasterScanlineSize`](../image.lm2#L82425):**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-409)

Источник: [tiffio.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_11dfc8b0ba97efd3"></a>
## `TIFFRasterScanlineSize64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFRasterScanlineSize64 ( TIFF * tif )
```

Возвращает количество byte, необходимое для хранения полной декодированной и упакованной растровой строки (в отличие от размера ввода-вывода, возвращаемого TIFFScanlineSize, который может быть меньше, если данные хранятся в отдельных плоскостях).

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFRasterScanlineSize64`](../image.lm2#L82471):**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize64(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-391)

Источник: [tif_strip.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L385) · [tiffio.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L399)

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

**Форма вызова [`TIFFRawStripSize`](../image.lm2#L81539):**

```lm2
image\tiff\libtiff\TIFFRawStripSize(input_tif input_strip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-202)

Источник: [tiffio.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L404)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_953253e1220d3ca5"></a>
## `TIFFRawStripSize64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `strip` | `uint32_t` | Индекс полосы изображения, к которой выполняется обращение. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFRawStripSize64 ( TIFF * tif , uint32_t strip )
```

Вычислите # byte в необработанной полосе.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFRawStripSize64`](../image.lm2#L81551):**

```lm2
image\tiff\libtiff\TIFFRawStripSize64(input_tif input_strip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-187)

Источник: [tif_strip.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L184) · [tiffio.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4ffc73dad62de61"></a>
## `TIFFReadBufferSetup`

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

Настройте buffer необработанных данных для подготовки к чтению полосы необработанных данных. Если buffer указан как ноль, то библиотека выделяет buffer соответствующего размера. В противном случае клиент должен гарантировать, что buffer достаточно велик для хранения любой отдельной полосы необработанных данных.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadBufferSetup`](../image.lm2#L81252):**

```lm2
image\tiff\libtiff\TIFFReadBufferSetup(input_tif input_bp input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_read.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1486)

Источник: [tif_read.c:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1477) · [tiffio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L440)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4cde705b661748e6"></a>
## `TIFFReadCustomDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `diroff` | `toff_t` | Байтовое смещение в файле каталога, который нужно прочитать или выбрать. † |
| `infoarray` | `@const_TIFFFieldArray` | Массив определений полей пользовательского каталога TIFF. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadCustomDirectory ( TIFF * tif , toff_t diroff , const TIFFFieldArray * infoarray )
```

Считайте пользовательский каталог по произвольному offset. Код очень похож на TIFFReadDirectory().

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadCustomDirectory`](../image.lm2#L81436):**

```lm2
image\tiff\libtiff\TIFFReadCustomDirectory(input_tif input_diroff input_infoarray)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirread.c:5374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5374)

Источник: [tif_dirread.c:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5370) · [tiffio.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L393)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e9f0444ab9f7c29e"></a>
## `TIFFReadDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadDirectory ( TIFF * tif )
```

Считайте следующий каталог TIFF из файла и преобразуйте его во внутренний format. Читаем каталоги последовательно.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadDirectory`](../image.lm2#L82416):**

```lm2
image\tiff\libtiff\TIFFReadDirectory(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirread.c:4328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-4328)

Источник: [tif_dirread.c:4324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L4324) · [tiffio.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L392)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ec3b982d4dd93cb4"></a>
## `TIFFReadEXIFDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `diroff` | `toff_t` | Байтовое смещение в файле каталога, который нужно прочитать или выбрать. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadEXIFDirectory ( TIFF * tif , toff_t diroff )
```

EXIF — это важный частный случай пользовательского IFD, поэтому у нас есть специальная function для его чтения.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadEXIFDirectory`](../image.lm2#L81402):**

```lm2
image\tiff\libtiff\TIFFReadEXIFDirectory(input_tif input_diroff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirread.c:5560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5560)

Источник: [tif_dirread.c:5556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5556) · [tiffio.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L395)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4ca06bd01fc79f91"></a>
## `TIFFReadEncodedStrip`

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

Считайте полосу данных и распакуйте указанный объем в предоставленный пользователем buffer.

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadEncodedStrip`](../image.lm2#L81582):**

```lm2
image\tiff\libtiff\TIFFReadEncodedStrip(input_tif input_strip input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_read.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-570)

Источник: [tif_read.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L566) · [tiffio.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L568)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_319fbd1a381ed05a"></a>
## `TIFFReadEncodedTile`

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

Считайте фрагмент данных и распакуйте указанный объем в предоставленный пользователем buffer.

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadEncodedTile`](../image.lm2#L81632):**

```lm2
image\tiff\libtiff\TIFFReadEncodedTile(input_tif input_tile input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_read.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1039)

Источник: [tif_read.c:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1035) · [tiffio.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L572)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0aa823f358536136"></a>
## `TIFFReadFromUserBuffer`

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

Используйте предоставленный input buffer (inbuf, insize) и распакуйте его в (outbuf, outsize). Эта function заменяет использование TIFFReadEncodedStrip()/TIFFReadEncodedTile(), когда пользователь может предоставить buffer для входных данных, например, когда он хочет избежать чтения libtiff значений offset/счета строк из array [Strip|Tile][Offsets/ByteCounts]. Содержимое inbuf должно быть доступно для записи (если требуется перестановка bit). Возвращает 1 в случае успеха, 0 в противном случае.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadFromUserBuffer`](../image.lm2#L81692):**

```lm2
image\tiff\libtiff\TIFFReadFromUserBuffer(input_tif input_strile input_inbuf input_insize input_outbuf input_outsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_read.c:1661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1661)

Источник: [tif_read.c:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1652) · [tiffio.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L576)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f3a1383a41b42dc3"></a>
## `TIFFReadGPSDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `diroff` | `toff_t` | Байтовое смещение в файле каталога, который нужно прочитать или выбрать. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFReadGPSDirectory ( TIFF * tif , toff_t diroff )
```

--: EXIF-GPS Чтение пользовательского каталога как еще один частный случай пользовательского IFD.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadGPSDirectory`](../image.lm2#L81409):**

```lm2
image\tiff\libtiff\TIFFReadGPSDirectory(input_tif input_diroff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirread.c:5568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5568)

Источник: [tif_dirread.c:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5565) · [tiffio.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L396)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ba6873cef6396084"></a>
## `TIFFReadRGBAImage`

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

Считайте указанное изображение в растр format ABGR. По умолчанию используйте нижнее левое начало координат для растра.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBAImage`](../image.lm2#L81800):**

```lm2
image\tiff\libtiff\TIFFReadRGBAImage(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-659)

Источник: [tif_getimage.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L655) · [tiffio.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L479) · [tif_getimage.c:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L659)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_863e3bba3696bc69"></a>
## `TIFFReadRGBAImageOriented`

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

Считайте указанное изображение в растр format ABGR с учетом указанной ориентации.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBAImageOriented`](../image.lm2#L81838):**

```lm2
image\tiff\libtiff\TIFFReadRGBAImageOriented(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-634)

Источник: [tif_getimage.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L630) · [tiffio.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L480) · [tif_getimage.c:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4c9231f42126911b"></a>
## `TIFFReadRGBAStrip`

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

Считайте все данные из файла и преобразуйте их в форму RGBA. Если это последняя полоса, то она будет содержать только ту часть полосы, которая фактически находится в пространстве изображения. Результат организован снизу вверх.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBAStrip`](../image.lm2#L81732):**

```lm2
image\tiff\libtiff\TIFFReadRGBAStrip(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:3426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3426)

Источник: [tif_getimage.c:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3419) · [tiffio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L484) · [tif_getimage.c:3426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3426)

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

**Форма вызова [`TIFFReadRGBAStripExt`](../image.lm2#L81748):**

```lm2
image\tiff\libtiff\TIFFReadRGBAStripExt(input_arg1 input_arg2 input_arg3 input_stop_on_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3432)

Источник: [tiffio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L486) · [tif_getimage.c:3432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ff4e3f3b2ecfd4ce"></a>
## `TIFFReadRGBATile`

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

Считайте данные из файла целиком и преобразуйте их в форму RGBA. Возвращенные данные RGBA организованы снизу вверх по плитке и могут включать обнуленные области, если плитка выходит за пределы изображения.

**Нативный результат:** `int`.

**Форма вызова [`TIFFReadRGBATile`](../image.lm2#L81781):**

```lm2
image\tiff\libtiff\TIFFReadRGBATile(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:3501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3501)

Источник: [tif_getimage.c:3495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3495) · [tiffio.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L485) · [tif_getimage.c:3501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3501)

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

**Форма вызова [`TIFFReadRGBATileExt`](../image.lm2#L81817):**

```lm2
image\tiff\libtiff\TIFFReadRGBATileExt(input_arg1 input_arg2 input_arg3 input_arg4 input_stop_on_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_getimage.c:3507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3507)

Источник: [tiffio.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L488) · [tif_getimage.c:3507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3507)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0a2a4603f90c33ba"></a>
## `TIFFReadRawStrip`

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

Прочитайте полосу данных из файла.

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadRawStrip`](../image.lm2#L81591):**

```lm2
image\tiff\libtiff\TIFFReadRawStrip(input_tif input_strip input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_read.c:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-775)

Источник: [tif_read.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L772) · [tiffio.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L570)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f27dedd1d73e13c9"></a>
## `TIFFReadRawTile`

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

Считайте фрагмент данных из файла.

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadRawTile`](../image.lm2#L81641):**

```lm2
image\tiff\libtiff\TIFFReadRawTile(input_tif input_tile input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_read.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1260)

Источник: [tif_read.c:1257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1257) · [tiffio.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L574)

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

**Форма вызова [`TIFFReadScanline`](../image.lm2#L81276):**

```lm2
image\tiff\libtiff\TIFFReadScanline(input_tif input_buf input_row input_sample)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_read.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-489)

Источник: [tiffio.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L475)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_84e6ffeda825c37a"></a>
## `TIFFReadTile`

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

Прочитайте и распакуйте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFReadTile`](../image.lm2#L81305):**

```lm2
image\tiff\libtiff\TIFFReadTile(input_tif input_buf input_x input_y input_z input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_read.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1026)

Источник: [tif_read.c:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1022) · [tiffio.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L562)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0835b957c51240b4"></a>
## `TIFFRegisterCODEC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Идентификатор схемы сжатия TIFF. † |
| `arg2` | `const_char_ptr` | Читаемое имя регистрируемого кодека сжатия. † |
| `arg3` | `TIFFInitMethod` | Функция инициализации кодека. † |

**Тип результата LMX:** `@TIFFCodec`.

```c
extern TIFFCodec * TIFFRegisterCODEC ( uint16_t , const char * , TIFFInitMethod )
```

**Нативный результат:** `TIFFCodec *`.

**Форма вызова [`TIFFRegisterCODEC`](../image.lm2#L82061):**

```lm2
image\tiff\libtiff\TIFFRegisterCODEC(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_compress.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-228)

Источник: [tiffio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L317) · [tif_compress.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L228)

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

**Форма вызова [`TIFFReverseBits`](../image.lm2#L82037):**

```lm2
image\tiff\libtiff\TIFFReverseBits(input_cp input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-310)

Источник: [tiffio.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L602)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5f569faf90aca047"></a>
## `TIFFRewriteDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFRewriteDirectory ( TIFF * )
```

Аналогично TIFFWriteDirectory(), но если каталог уже был записан один раз, он перемещается в конец файла, если его размер изменился. Обратите внимание, что это приведет к потере ранее использованного пространства каталога.

**Нативный результат:** `int`.

**Форма вызова [`TIFFRewriteDirectory`](../image.lm2#L82297):**

```lm2
image\tiff\libtiff\TIFFRewriteDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirwrite.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-482)

Источник: [tif_dirwrite.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L476) · [tiffio.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L459) · [tif_dirwrite.c:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L482)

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

**Форма вызова [`TIFFScanlineSize`](../image.lm2#L82430):**

```lm2
image\tiff\libtiff\TIFFScanlineSize(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-377)

Источник: [tiffio.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L398)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1a6ec3c9113a2c9e"></a>
## `TIFFScanlineSize64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFScanlineSize64 ( TIFF * tif )
```

Возвращает количество byte для чтения/записи при вызове одной из процедур ввода-вывода, ориентированных на строку сканирования. Обратите внимание, что это число может быть 1/выборок на пиксель, если данные хранятся в виде отдельных плоскостей. ScanlineSize в случае YCbCrSubsampling определяется как размер полосы, разделенный на высоту полосы, т. е. размер пакета вертикальных строк подвыборки, разделенный на вертикальную подвыборку. Таким образом, это должно иметь смысл при умножении на кратное значение вертикальной подвыборки.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFScanlineSize64`](../image.lm2#L82480):**

```lm2
image\tiff\libtiff\TIFFScanlineSize64(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-291)

Источник: [tif_strip.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L281) · [tiffio.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L397)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_be2bc553eb1ac087"></a>
## `TIFFSetClientInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `@` | Указатель приложения, сохраняемый в именованной записи клиентских данных. † |
| `arg3` | `const_char_ptr` | Имя записи клиентских данных данного дескриптора TIFF. † |

```c
extern void TIFFSetClientInfo ( TIFF * , void * , const char * )
```

**Нативный результат:** `void`.

**Форма вызова [`TIFFSetClientInfo`](../image.lm2#L81235):**

```lm2
image\tiff\libtiff\TIFFSetClientInfo(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_extension.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-78)

Источник: [tiffio.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L382) · [tif_extension.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L78)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_93c995472fb61b11"></a>
## `TIFFSetClientdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `thandle_t` | Новый клиентский дескриптор ввода-вывода, сохраняемый в объекте TIFF. † |

**Тип результата LMX:** `thandle_t`.

```c
extern thandle_t TIFFSetClientdata ( TIFF * , thandle_t )
```

Установите клиентские данные открытого файла и верните предыдущее значение.

**Нативный результат:** `thandle_t`.

**Форма вызова [`TIFFSetClientdata`](../image.lm2#L81389):**

```lm2
image\tiff\libtiff\TIFFSetClientdata(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-840)

Источник: [tif_open.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L837) · [tiffio.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L418) · [tif_open.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L840)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ab883e94cc4792b6"></a>
## `TIFFSetDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `tdir_t` | Индекс каталога, который требуется сделать текущим; нумерация начинается с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetDirectory ( TIFF * , tdir_t )
```

Установите n-й каталог в качестве текущего каталога. NB: Номера каталогов начинаются с 0.

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetDirectory`](../image.lm2#L81368):**

```lm2
image\tiff\libtiff\TIFFSetDirectory(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2094)

Источник: [tif_dir.c:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2090) · [tiffio.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L450) · [tif_dir.c:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2094)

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

**Форма вызова [`TIFFSetErrorHandler`](../image.lm2#L80536):**

```lm2
image\tiff\libtiff\TIFFSetErrorHandler(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_error.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-32)

Источник: [tiffio.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L506) · [tif_error.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L32)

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

**Форма вызова [`TIFFSetErrorHandlerExt`](../image.lm2#L80521):**

```lm2
image\tiff\libtiff\TIFFSetErrorHandlerExt(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_error.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-39)

Источник: [tiffio.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L507) · [tif_error.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L39)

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

Источник: [tiffio.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L453) · [tif_dir.c:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1167)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c99669b805e2d0d7"></a>
## `TIFFSetFileName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const_char_ptr` | Новое имя файла, используемое дескриптором TIFF. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * TIFFSetFileName ( TIFF * , const char * )
```

Установите имя файла.

**Нативный результат:** `const char *`.

**Форма вызова [`TIFFSetFileName`](../image.lm2#L81139):**

```lm2
image\tiff\libtiff\TIFFSetFileName(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-810)

Источник: [tif_open.c:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L807) · [tiffio.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L497) · [tif_open.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L810)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_53024d794b1ce445"></a>
## `TIFFSetFileno`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `int` | Новый файловый дескриптор, сохраняемый в дескрипторе TIFF. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetFileno ( TIFF * , int )
```

Установите descriptor ввода-вывода открытого файла и верните предыдущее значение.

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetFileno`](../image.lm2#L81174):**

```lm2
image\tiff\libtiff\TIFFSetFileno(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-825)

Источник: [tif_open.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L822) · [tiffio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L416) · [tif_open.c:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L825)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e5328a2d35478bd7"></a>
## `TIFFSetMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `int` | Новый низкоуровневый режим доступа к файлу. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetMode ( TIFF * , int )
```

Вернитесь в режим чтения/записи.

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetMode`](../image.lm2#L81181):**

```lm2
image\tiff\libtiff\TIFFSetMode(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_open.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-855)

Источник: [tif_open.c:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L852) · [tiffio.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L420) · [tif_open.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L855)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f7611985755f4d20"></a>
## `TIFFSetSubDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint64_t` | Байтовое смещение в файле каталога, который нужно прочитать или выбрать. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFSetSubDirectory ( TIFF * , uint64_t )
```

Установите текущий каталог как каталог, расположенный по указанному offset файла. Этот интерфейс используется в основном для доступа к каталогам, связанным с тегом SubIFD (например, миниатюрам изображений).

**Нативный результат:** `int`.

**Форма вызова [`TIFFSetSubDirectory`](../image.lm2#L81928):**

```lm2
image\tiff\libtiff\TIFFSetSubDirectory(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:2190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2190)

Источник: [tif_dir.c:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2184) · [tiffio.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L451) · [tif_dir.c:2190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2190)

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

**Форма вызова [`TIFFSetTagExtender`](../image.lm2#L80561):**

```lm2
image\tiff\libtiff\TIFFSetTagExtender(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1716)

Источник: [tiffio.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L556) · [tif_dir.c:1716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1716)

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

**Форма вызова [`TIFFSetWarningHandler`](../image.lm2#L80541):**

```lm2
image\tiff\libtiff\TIFFSetWarningHandler(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_warning.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-32)

Источник: [tiffio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L508) · [tif_warning.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L32)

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

**Форма вызова [`TIFFSetWarningHandlerExt`](../image.lm2#L80526):**

```lm2
image\tiff\libtiff\TIFFSetWarningHandlerExt(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_warning.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-39)

Источник: [tiffio.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L509) · [tif_warning.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_faa83f12d3a96423"></a>
## `TIFFSetWriteOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `off` | `toff_t` | Байтовое смещение в файле для последующей записи закодированных данных. † |

```c
extern void TIFFSetWriteOffset ( TIFF * tif , toff_t off )
```

Установите текущее offset записи. Это следует использовать только для установки offset к известному предыдущему местоположению (очень осторожно) или к 0, чтобы следующая запись добавлялась в конец файла.

**Нативный результат:** `void`.

**Форма вызова [`TIFFSetWriteOffset`](../image.lm2#L81421):**

```lm2
image\tiff\libtiff\TIFFSetWriteOffset(input_tif input_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-1022)

Источник: [tif_write.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L1016) · [tiffio.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L590)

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

**Форма вызова [`TIFFSetupStrips`](../image.lm2#L82302):**

```lm2
image\tiff\libtiff\TIFFSetupStrips(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-587)

Источник: [tiffio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L442)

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

**Форма вызова [`TIFFStripSize`](../image.lm2#L82435):**

```lm2
image\tiff\libtiff\TIFFStripSize(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-238)

Источник: [tiffio.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L402)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_aae128034e23d557"></a>
## `TIFFStripSize64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFStripSize64 ( TIFF * tif )
```

Вычислите # byte в полосе (выровненной по строкам).

Обратите внимание: если RowsPerStrip больше, чем записанное ImageLength, размер полосы усекается, чтобы отразить фактическое пространство, необходимое для хранения полосы.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFStripSize64`](../image.lm2#L82486):**

```lm2
image\tiff\libtiff\TIFFStripSize64(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-230)

Источник: [tif_strip.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L222) · [tiffio.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L401)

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

**Форма вызова [`TIFFSwabArrayOfDouble`](../image.lm2#L81953):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfDouble(input_dp input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-222)

Источник: [tiffio.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L601)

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

**Форма вызова [`TIFFSwabArrayOfFloat`](../image.lm2#L81993):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfFloat(input_fp input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-180)

Источник: [tiffio.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L600)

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

**Форма вызова [`TIFFSwabArrayOfLong`](../image.lm2#L82015):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong(input_lp input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-117)

Источник: [tiffio.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L598)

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

**Форма вызова [`TIFFSwabArrayOfLong8`](../image.lm2#L82026):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong8(input_lp input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-138)

Источник: [tiffio.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L599)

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

**Форма вызова [`TIFFSwabArrayOfShort`](../image.lm2#L82004):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfShort(input_wp input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-81)

Источник: [tiffio.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L596)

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

**Форма вызова [`TIFFSwabArrayOfTriples`](../image.lm2#L82047):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfTriples(input_tp input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-99)

Источник: [tiffio.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L597) · [tif_swab.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L99)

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

**Форма вызова [`TIFFSwabDouble`](../image.lm2#L82618):**

```lm2
image\tiff\libtiff\TIFFSwabDouble(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-201)

Источник: [tiffio.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L595) · [tif_swab.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L201)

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

**Форма вызова [`TIFFSwabFloat`](../image.lm2#L82627):**

```lm2
image\tiff\libtiff\TIFFSwabFloat(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-165)

Источник: [tiffio.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L594) · [tif_swab.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L165)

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

**Форма вызова [`TIFFSwabLong`](../image.lm2#L82646):**

```lm2
image\tiff\libtiff\TIFFSwabLong(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-45)

Источник: [tiffio.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L592) · [tif_swab.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L45)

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

**Форма вызова [`TIFFSwabLong8`](../image.lm2#L82655):**

```lm2
image\tiff\libtiff\TIFFSwabLong8(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-60)

Источник: [tiffio.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L593) · [tif_swab.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_734fa8948d2118f0"></a>
## `TIFFSwabShort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@uint16_t` | Значение или массив, порядок байтов которого меняется на месте. † |

```c
extern void TIFFSwabShort ( uint16_t * )
```

TIFF Поддержка замены bit и byte библиотеки.

XXX Предположим, короткие = 16-bit и длинные = 32-bit XXX.

**Нативный результат:** `void`.

**Форма вызова [`TIFFSwabShort`](../image.lm2#L82637):**

```lm2
image\tiff\libtiff\TIFFSwabShort(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_swab.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-33)

Источник: [tif_swab.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L25) · [tiffio.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L591) · [tif_swab.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L33)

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

**Форма вызова [`TIFFTileRowSize`](../image.lm2#L82440):**

```lm2
image\tiff\libtiff\TIFFTileRowSize(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-215)

Источник: [tiffio.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L408)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8196b5263367e9b0"></a>
## `TIFFTileRowSize64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFTileRowSize64 ( TIFF * tif )
```

Вычислите # byte в каждой строке плитки.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFTileRowSize64`](../image.lm2#L82492):**

```lm2
image\tiff\libtiff\TIFFTileRowSize64(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-178)

Источник: [tif_tile.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L175) · [tiffio.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L407)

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

**Форма вызова [`TIFFTileSize`](../image.lm2#L82445):**

```lm2
image\tiff\libtiff\TIFFTileSize(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-246)

Источник: [tiffio.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L410)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1f5dab2d7c1602eb"></a>
## `TIFFTileSize64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFTileSize64 ( TIFF * tif )
```

Вычислите # byte в плитке, выровненной по строкам.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFTileSize64`](../image.lm2#L82498):**

```lm2
image\tiff\libtiff\TIFFTileSize64(input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-242)

Источник: [tif_tile.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L239) · [tiffio.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L409)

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

**Форма вызова [`TIFFUnRegisterCODEC`](../image.lm2#L82524):**

```lm2
image\tiff\libtiff\TIFFUnRegisterCODEC(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_compress.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-256)

Источник: [tiffio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L318) · [tif_compress.c:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L256)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8eda840c1ac7f599"></a>
## `TIFFUnlinkDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `tdir_t` | Номер удаляемого каталога в основной цепочке; нумерация начинается с единицы. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFUnlinkDirectory ( TIFF * , tdir_t )
```

Отсоедините указанный каталог от цепочки каталогов. Примечание. Первый каталог начинается с номера dirn=1. Это отличается от TIFFSetDirectory(), где первый каталог начинается с нуля.

**Нативный результат:** `int`.

**Форма вызова [`TIFFUnlinkDirectory`](../image.lm2#L81376):**

```lm2
image\tiff\libtiff\TIFFUnlinkDirectory(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2274)

Источник: [tif_dir.c:2268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2268) · [tiffio.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L452) · [tif_dir.c:2274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2274)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_80116722000e87e3"></a>
## `TIFFUnsetField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `uint32_t` | Идентификатор тега TIFF, выбирающий поле. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFUnsetField ( TIFF * , uint32_t )
```

Очистите содержимое field во внутренней structure.

**Нативный результат:** `int`.

**Форма вызова [`TIFFUnsetField`](../image.lm2#L81449):**

```lm2
image\tiff\libtiff\TIFFUnsetField(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1181)

Источник: [tif_dir.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1178) · [tiffio.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L455) · [tif_dir.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1181)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6e9f2e354f94add4"></a>
## `TIFFVGetField`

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

Как TIFFGetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

**Нативный результат:** `int`.

**Форма вызова [`TIFFVGetField`](../image.lm2#L81906):**

```lm2
image\tiff\libtiff\TIFFVGetField(input_tif input_tag input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1624)

Источник: [tif_dir.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1618) · [tiffio.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L389)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c10f304ef092d5dd"></a>
## `TIFFVGetFieldDefaulted`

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

Аналогично TIFFGetField, но возвращает любое значение по умолчанию, если тег отсутствует в каталоге.

NB: Мы используем значение в каталоге, а не явные значения, поэтому значения по умолчанию существуют только в одном месте в библиотеке — в TIFFDefaultDirectory.

**Нативный результат:** `int`.

**Форма вызова [`TIFFVGetFieldDefaulted`](../image.lm2#L81914):**

```lm2
image\tiff\libtiff\TIFFVGetFieldDefaulted(input_tif input_tag input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_aux.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=ru#line-308)

Источник: [tif_aux.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_aux.c#L300) · [tiffio.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L391)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e0de4c18a277a747"></a>
## `TIFFVSetField`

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

Подобно TIFFSetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

**Нативный результат:** `int`.

**Форма вызова [`TIFFVSetField`](../image.lm2#L81891):**

```lm2
image\tiff\libtiff\TIFFVSetField(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dir.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1226)

Источник: [tif_dir.c:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1220) · [tiffio.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L454) · [tif_dir.c:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1226)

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

**Форма вызова [`TIFFVStripSize`](../image.lm2#L81471):**

```lm2
image\tiff\libtiff\TIFFVStripSize(input_tif input_nrows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-176)

Источник: [tiffio.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L406)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ca5bede6ba017b51"></a>
## `TIFFVStripSize64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `nrows` | `uint32_t` | Количество строк изображения для вычисления размера полосы или плитки в байтах. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFVStripSize64 ( TIFF * tif , uint32_t nrows )
```

Вычислите # byte в полосе переменной высоты с выравниванием по строкам.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFVStripSize64`](../image.lm2#L81489):**

```lm2
image\tiff\libtiff\TIFFVStripSize64(input_tif input_nrows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_strip.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-171)

Источник: [tif_strip.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L168) · [tiffio.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L405)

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

**Форма вызова [`TIFFVTileSize`](../image.lm2#L81477):**

```lm2
image\tiff\libtiff\TIFFVTileSize(input_tif input_nrows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-231)

Источник: [tiffio.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L412)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c8578504c8149dad"></a>
## `TIFFVTileSize64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tif` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `nrows` | `uint32_t` | Количество строк изображения для вычисления размера полосы или плитки в байтах. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t TIFFVTileSize64 ( TIFF * tif , uint32_t nrows )
```

Вычислите # byte в плитке переменной длины с выравниванием по строкам.

**Нативный результат:** `uint64_t`.

**Форма вызова [`TIFFVTileSize64`](../image.lm2#L81496):**

```lm2
image\tiff\libtiff\TIFFVTileSize64(input_tif input_nrows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_tile.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-226)

Источник: [tif_tile.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L223) · [tiffio.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L411)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_fed3a927e75c05ae"></a>
## `TIFFWarning`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg2` | `const_char_ptr` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFWarning ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFWarning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_warning.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-46)

Источник: [tiffio.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L502) · [tif_warning.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L46)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5b4acd641e597672"></a>
## `TIFFWarningExt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `thandle_t` | Клиентский дескриптор, передаваемый расширенному обработчику диагностики. † |
| `arg2` | `const_char_ptr` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg3` | `const_char_ptr` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFWarningExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFWarningExt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_warning.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-63)

Источник: [tiffio.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L504) · [tif_warning.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L63)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3800512ee49a1863"></a>
## `TIFFWarningExtR`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `const_char_ptr` | Имя модуля, добавляемое к диагностическому сообщению. † |
| `arg3` | `const_char_ptr` | Строка форматирования диагностического сообщения в стиле printf. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
extern void TIFFWarningExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Нативный результат:** `void`.

**Форма вызова `TIFFWarningExtR`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tif_warning.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-80)

Источник: [tiffio.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L511) · [tif_warning.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L80)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_96404151f108f5b0"></a>
## `TIFFWriteBufferSetup`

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

Настройте buffer необработанных данных, используемый для кодирования.

**Нативный результат:** `int`.

**Форма вызова [`TIFFWriteBufferSetup`](../image.lm2#L81260):**

```lm2
image\tiff\libtiff\TIFFWriteBufferSetup(input_tif input_bp input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-713)

Источник: [tif_write.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L710) · [tiffio.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L441)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8a2ec1a9c73af85f"></a>
## `TIFFWriteCheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |
| `arg2` | `int` | Признак записи плиток вместо полос или строк развёртки. † |
| `arg3` | `const_char_ptr` | Имя вызывающего модуля для сообщений об ошибках проверки. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFWriteCheck ( TIFF * , int , const char * )
```

Убедитесь, что файл доступен для записи и что информация о каталоге настроена правильно. При выполнении последнего мы также "freeze" состояние каталога, чтобы важная информация не менялась.

**Нативный результат:** `int`.

**Форма вызова [`TIFFWriteCheck`](../image.lm2#L81208):**

```lm2
image\tiff\libtiff\TIFFWriteCheck(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-641)

Источник: [tif_write.c:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L635) · [tiffio.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L443) · [tif_write.c:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L641)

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

**Форма вызова [`TIFFWriteCustomDirectory`](../image.lm2#L81355):**

```lm2
image\tiff\libtiff\TIFFWriteCustomDirectory(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirwrite.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-303)

Источник: [tiffio.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L457) · [tif_dirwrite.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a919531025ef3d06"></a>
## `TIFFWriteDirectory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@TIFF` | Дескриптор файла TIFF и состояние его каталога и кодека. † |

**Тип результата LMX:** `int`.

```c
extern int TIFFWriteDirectory ( TIFF * )
```

Записать содержимое текущего каталога в указанный файл. Эта процедура не обрабатывает перезапись каталога с измененной дополнительной памятью.

**Нативный результат:** `int`.

**Форма вызова [`TIFFWriteDirectory`](../image.lm2#L82309):**

```lm2
image\tiff\libtiff\TIFFWriteDirectory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_dirwrite.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-238)

Источник: [tif_dirwrite.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L232) · [tiffio.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L456) · [tif_dirwrite.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L238)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6b16e2d9fe14ac5b"></a>
## `TIFFWriteEncodedStrip`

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

Закодируйте предоставленные данные и запишите их в указанную полосу.

NB: длину изображения необходимо настроить перед записью.

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteEncodedStrip`](../image.lm2#L81607):**

```lm2
image\tiff\libtiff\TIFFWriteEncodedStrip(input_tif input_strip input_data input_cc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-249)

Источник: [tif_write.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L243) · [tiffio.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L579)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_617db38a761fd4a2"></a>
## `TIFFWriteEncodedTile`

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

Закодируйте предоставленные данные и запишите их в указанную плитку. Должно быть место для данных. function ограничивает отдельные записи в плитку размером плитки, но не проверяет (и не может) проверить, что множественные записи в одну и ту же плитку не записывают больше данных, чем размер плитки.

NB: длина изображения должна быть установлена перед записью; этот интерфейс не поддерживает автоматическое увеличение изображения при каждой записи (как это делает TIFFWriteScanline).

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteEncodedTile`](../image.lm2#L81659):**

```lm2
image\tiff\libtiff\TIFFWriteEncodedTile(input_tif input_tile input_data input_cc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-448)

Источник: [tif_write.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L436) · [tiffio.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dcf0dd20aa8c5a8c"></a>
## `TIFFWriteRawStrip`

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

Запишите предоставленные данные в указанную полосу.

NB: длину изображения необходимо настроить перед записью.

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteRawStrip`](../image.lm2#L81616):**

```lm2
image\tiff\libtiff\TIFFWriteRawStrip(input_tif input_strip input_data input_cc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-362)

Источник: [tif_write.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L357) · [tiffio.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L581)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_9c328cc646a8e45b"></a>
## `TIFFWriteRawTile`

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

Запишите предоставленные данные в указанную полосу. Должно быть место для данных; мы не проверяем, перекрываются ли полосы!

NB: длина изображения должна быть установлена перед записью; этот интерфейс не поддерживает автоматическое увеличение изображения при каждой записи (как это делает TIFFWriteScanline).

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteRawTile`](../image.lm2#L81669):**

```lm2
image\tiff\libtiff\TIFFWriteRawTile(input_tif input_tile input_data input_cc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-567)

Источник: [tif_write.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L558) · [tiffio.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L585)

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

**Форма вызова [`TIFFWriteScanline`](../image.lm2#L81284):**

```lm2
image\tiff\libtiff\TIFFWriteScanline(input_tif input_buf input_row input_sample)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-47)

Источник: [tiffio.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_19ec7bf35183aa91"></a>
## `TIFFWriteTile`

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

Запишите и сжимайте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

**Нативный результат:** `tmsize_t`.

**Форма вызова [`TIFFWriteTile`](../image.lm2#L81316):**

```lm2
image\tiff\libtiff\TIFFWriteTile(input_tif input_buf input_x input_y input_z input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_write.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-421)

Источник: [tif_write.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L417) · [tiffio.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L564)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b89f3b03741355b3"></a>
## `TIFFXYZToRGB`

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

Преобразуйте значение цвета из пространства XYZ в RGB.

**Нативный результат:** `void`.

**Форма вызова [`TIFFXYZToRGB`](../image.lm2#L80931):**

```lm2
image\tiff\libtiff\TIFFXYZToRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_color.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-89)

Источник: [tif_color.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L86) · [tiffio.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L641) · [tif_color.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L89)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_64f7e6315e64ab2c"></a>
## `TIFFYCbCrToRGBInit`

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

Инициализируйте таблицы преобразования YCbCr->RGB. Преобразование производится согласно спецификации 6.0:

R = Y + Cr*(2 - 2*LumaRed) B = Y + Cb*(2 - 2*LumaBlue) G = Y
- LumaBlue*Cb*(2-2*LumaBlue)/LumaGreen
- LumaRed*Cr*(2-2*LumaRed)/LumaGreen

Чтобы избежать арифметики с плавающей запятой, дробные константы, выходящие из уравнений, представлены в виде значений с фиксированной запятой в диапазоне 0...2^16.  Мы также устраняем умножения, предварительно вычисляя возможные значения, индексированные Cb и Cr (в этом коде предполагается, что преобразование выполняется для выборок bit 8).

**Нативный результат:** `int`.

**Форма вызова [`TIFFYCbCrToRGBInit`](../image.lm2#L81079):**

```lm2
image\tiff\libtiff\TIFFYCbCrToRGBInit(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_color.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-251)

Источник: [tif_color.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L235) · [tiffio.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L644) · [tif_color.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L251)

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

**Форма вызова [`TIFFYCbCrtoRGB`](../image.lm2#L81100):**

```lm2
image\tiff\libtiff\TIFFYCbCrtoRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_color.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-199)

Источник: [tiffio.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L645) · [tif_color.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L199)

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

**Форма вызова [`XYZtoRGB24`](../image.lm2#L81982):**

```lm2
image\tiff\libtiff\XYZtoRGB24(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-858)

Источник: [tiffio.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L618) · [tif_luv.c:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L858)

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

**Форма вызова [`uv_decode`](../image.lm2#L81942):**

```lm2
image\tiff\libtiff\uv_decode(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-993)

Источник: [tiffio.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L619) · [tif_luv.c:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L993)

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

**Форма вызова [`uv_encode`](../image.lm2#L80861):**

```lm2
image\tiff\libtiff\uv_encode(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tif_luv.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-962)

Источник: [tiffio.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L631) · [tif_luv.c:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L962)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)
