# knowledge_extra:libtiff — справка по методам

Закреплённая версия исходников: `4.7.2`. Лицензия: Разрешительная лицензия TIFF и разрешительные уведомления Berkeley с требованием указания авторства LZW; port/getopt — BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_eeec952f04222238"></a>
## `LogL10fromY`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `double` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
extern int LogL10fromY ( double , int )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\LogL10fromY(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L630)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5bc24f63861b7ce"></a>
## `LogL10toY`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |

```c
extern double LogL10toY ( int )
```

**Native result:** `double`.

**Пример LMX:**

```lm2
image\tiff\libtiff\LogL10toY(0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0.0. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
image\tiff\libtiff\LogL10toY(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L617)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a8196a96eae671d"></a>
## `LogL16fromY`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `double` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
extern int LogL16fromY ( double , int )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\LogL16fromY(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L629)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4fca2cdd7ed0edba"></a>
## `LogL16toY`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |

```c
extern double LogL16toY ( int )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\tiff\libtiff\LogL16toY(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L616)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5db8d9a7cc3299ac"></a>
## `LogLuv24fromXYZ`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `float *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
extern uint32_t LogLuv24fromXYZ ( float * , int )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\LogLuv24fromXYZ(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L632)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_106d81dd4e0dadd6"></a>
## `LogLuv24toXYZ`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `float *` | Параметр исходного C-объявления. |

```c
extern void LogLuv24toXYZ ( uint32_t , float * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\LogLuv24toXYZ(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L620)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4445094569745d7"></a>
## `LogLuv32fromXYZ`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `float *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
extern uint32_t LogLuv32fromXYZ ( float * , int )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\LogLuv32fromXYZ(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L633)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5694797d6f607801"></a>
## `LogLuv32toXYZ`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `float *` | Параметр исходного C-объявления. |

```c
extern void LogLuv32toXYZ ( uint32_t , float * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\LogLuv32toXYZ(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L621)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dca1c65fad6c17d4"></a>
## `TIFFAccessTagMethods`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern TIFFTagMethods * TIFFAccessTagMethods ( TIFF * )
```

* Это обеспечивает доступ для чтения/записи к TIFFTagMethods в structure TIFF * для кода приложения без предоставления доступа к частной * structure TIFF.

**Native result:** `TIFFTagMethods *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFAccessTagMethods(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_extension.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L53) · [tiffio.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L380)


<a id="method-capi_2a83eef3b8fde6e7"></a>
## `TIFFCIELabToRGBInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFCIELabToRGB *` | Параметр исходного C-объявления. |
| `arg2` | `const TIFFDisplay *` | Параметр исходного C-объявления. |
| `arg3` | `float *` | Параметр исходного C-объявления. |

```c
extern int TIFFCIELabToRGBInit ( TIFFCIELabToRGB * , const TIFFDisplay * , float * )
```

Выделите structure состояний преобразования и создайте таблицы look_up для преобразований Yr,Yb,Yg <=> r,g,b.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCIELabToRGBInit(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_color.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L131) · [tiffio.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L637)


<a id="method-capi_600338a7ca3e5721"></a>
## `TIFFCIELabToXYZ`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFCIELabToRGB *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `int32_t` | Параметр исходного C-объявления. |
| `arg4` | `int32_t` | Параметр исходного C-объявления. |
| `arg5` | `float *` | Параметр исходного C-объявления. |
| `arg6` | `float *` | Параметр исходного C-объявления. |
| `arg7` | `float *` | Параметр исходного C-объявления. |

```c
extern void TIFFCIELabToXYZ ( TIFFCIELabToRGB * , uint32_t , int32_t , int32_t , float * , float * , float * )
```

Преобразование значения цвета из пространства CIE L*a*b* 1976 в CIE XYZ..

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCIELabToXYZ(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_color.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L40) · [tiffio.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L639)


<a id="method-capi_d7d9a70488e0fc69"></a>
## `TIFFCheckTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `x` | `uint32_t` | Параметр исходного C-объявления. |
| `y` | `uint32_t` | Параметр исходного C-объявления. |
| `z` | `uint32_t` | Параметр исходного C-объявления. |
| `s` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern int TIFFCheckTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Проверьте координату (x,y,z,s) по границам изображения.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCheckTile(tif := input_tif; x := input_x; y := input_y; z := input_z; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_tile.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L105) · [tiffio.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L559)


<a id="method-capi_5ee4b887845d9bf6"></a>
## `TIFFCheckpointDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFCheckpointDirectory ( TIFF * )
```

Подобно TIFFWriteDirectory(), записывает каталог, но оставляет все structure данных в memory, чтобы их можно было записать снова. Это сделает частично записанный файл TIFF доступным для чтения до его успешного завершения/закрытия.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCheckpointDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirwrite.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L286) · [tiffio.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L458)


<a id="method-capi_dbb674a8e648e521"></a>
## `TIFFCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | pointer TIFF. |

```c
extern void TIFFCleanup ( TIFF * tif )
```

Вспомогательная function для освобождения structure TIFF. Данная structure будет полностью освобождена, поэтому вам следует сохранить handle открытого файла и pointer на процедуру закрытия во внешних переменных перед вызовом _TIFFCleanup(), если они вам понадобятся для закрытия файла.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCleanup(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_close.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L35) · [tiffio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L384)


<a id="method-capi_af73a2540ee87539"></a>
## `TIFFClientOpen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const char *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `thandle_t` | Параметр исходного C-объявления. |
| `arg4` | `TIFFReadWriteProc` | Параметр исходного C-объявления. |
| `arg5` | `TIFFReadWriteProc` | Параметр исходного C-объявления. |
| `arg6` | `TIFFSeekProc` | Параметр исходного C-объявления. |
| `arg7` | `TIFFCloseProc` | Параметр исходного C-объявления. |
| `arg8` | `TIFFSizeProc` | Параметр исходного C-объявления. |
| `arg9` | `TIFFMapFileProc` | Параметр исходного C-объявления. |
| `arg10` | `TIFFUnmapFileProc` | Параметр исходного C-объявления. |

```c
extern TIFF * TIFFClientOpen ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc )
```

**Native result:** `TIFF *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFClientOpen(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L547)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ef190a6aebffb71"></a>
## `TIFFClientOpenExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const char *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `thandle_t` | Параметр исходного C-объявления. |
| `arg4` | `TIFFReadWriteProc` | Параметр исходного C-объявления. |
| `arg5` | `TIFFReadWriteProc` | Параметр исходного C-объявления. |
| `arg6` | `TIFFSeekProc` | Параметр исходного C-объявления. |
| `arg7` | `TIFFCloseProc` | Параметр исходного C-объявления. |
| `arg8` | `TIFFSizeProc` | Параметр исходного C-объявления. |
| `arg9` | `TIFFMapFileProc` | Параметр исходного C-объявления. |
| `arg10` | `TIFFUnmapFileProc` | Параметр исходного C-объявления. |
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |

```c
extern TIFF * TIFFClientOpenExt ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFClientOpenExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10; opts := input_opts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L551)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4cedcf31d41fe72"></a>
## `TIFFClientdata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern thandle_t TIFFClientdata ( TIFF * )
```

Вернуть клиентские данные открытого файла.

**Native result:** `thandle_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFClientdata(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L832) · [tiffio.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L417)


<a id="method-capi_29dfd2be8f6a5fce"></a>
## `TIFFClose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | pointer TIFF. |

```c
extern void TIFFClose ( TIFF * tif )
```

Закройте ранее открытый файл TIFF.

TIFFClose закрывает файл, который ранее был открыт с помощью TIFFOpen().
Все буферизованные данные сбрасываются в файл, включая содержимое текущего каталога (если оно изменено); и все ресурсы будут восстановлены.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFClose(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_close.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L145) · [tiffio.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L385)


<a id="method-capi_843d1824801f5d1f"></a>
## `TIFFComputeStrip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFComputeStrip ( TIFF * , uint32_t , uint16_t )
```

Вычислите, в какой полосе находится значение (строка, выборка).

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFComputeStrip(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_strip.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L32) · [tiffio.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L566)


<a id="method-capi_e7ff8f0f575ff3c8"></a>
## `TIFFComputeTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `x` | `uint32_t` | Параметр исходного C-объявления. |
| `y` | `uint32_t` | Параметр исходного C-объявления. |
| `z` | `uint32_t` | Параметр исходного C-объявления. |
| `s` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFComputeTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Вычислите, в какой плитке находится значение (x,y,z,s).

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFComputeTile(tif := input_tif; x := input_x; y := input_y; z := input_z; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_tile.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L32) · [tiffio.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L557)


<a id="method-capi_6bf1c0aec1268038"></a>
## `TIFFCreateCustomDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `const TIFFFieldArray *` | Параметр исходного C-объявления. |

```c
extern int TIFFCreateCustomDirectory ( TIFF * , const TIFFFieldArray * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCreateCustomDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L446)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23b071c619d9eab0"></a>
## `TIFFCreateDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFCreateDirectory ( TIFF * )
```

Настройка нового каталога. Должны ли мы автоматически вызывать TIFFWriteDirectory(), если текущий грязный?

Вновь созданный каталог не будет существовать в файле до тех пор, пока не будет вызвана TIFFWriteDirectory(), TIFFFlush() или TIFFClose().

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCreateDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1723) · [tiffio.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L445)


<a id="method-capi_5a11271476b2fbd4"></a>
## `TIFFCreateEXIFDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFCreateEXIFDirectory ( TIFF * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCreateEXIFDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L447)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38b3ee78405a08cc"></a>
## `TIFFCreateGPSDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFCreateGPSDirectory ( TIFF * )
```

Создает каталог EXIF GPS custom.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCreateGPSDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1774) · [tiffio.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L448)


<a id="method-capi_20a04f8ee4e0230f"></a>
## `TIFFCurrentDirOffset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFCurrentDirOffset ( TIFF * )
```

Возвращает offset файла текущего каталога.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCurrentDirOffset(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2257) · [tiffio.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L437)


<a id="method-capi_868688993e9bc2fe"></a>
## `TIFFCurrentDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern tdir_t TIFFCurrentDirectory ( TIFF * )
```

Возвращает index текущего каталога.

**Native result:** `tdir_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCurrentDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L873) · [tiffio.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L435)


<a id="method-capi_7887e78c9af88c88"></a>
## `TIFFCurrentRow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFCurrentRow ( TIFF * )
```

Возвращает текущую строку, читаемую/записываемую.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCurrentRow(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L868) · [tiffio.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L434)


<a id="method-capi_30d158839436359e"></a>
## `TIFFCurrentStrip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFCurrentStrip ( TIFF * )
```

Возвратная токовая полоса.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCurrentStrip(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L878) · [tiffio.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L438)


<a id="method-capi_271b4d4a42e5ff5b"></a>
## `TIFFCurrentTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFCurrentTile ( TIFF * tif )
```

Вернуть текущую плитку.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFCurrentTile(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L883) · [tiffio.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L439)


<a id="method-capi_b8fc4b2cb6320a09"></a>
## `TIFFDataWidth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFDataType` | Параметр исходного C-объявления. |

```c
extern int TIFFDataWidth ( TIFFDataType )
```

таблица ширины datatype тегов в файле TIFF.

Возвращаемый размер TIFFDataType в файле TIFF в byte

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFDataWidth(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirinfo.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L692) · [tiffio.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588) · [tiffio.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588)


<a id="method-capi_7f9680242e78a362"></a>
## `TIFFDefaultStripSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `request` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFDefaultStripSize ( TIFF * tif , uint32_t request )
```

Вычислите размер полосы по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то размер полосы выбираем согласно определенной эвристике.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFDefaultStripSize(tif := input_tif; request := input_request)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_strip.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L246) · [tiffio.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L413)


<a id="method-capi_b1cf2f88c39b7d4e"></a>
## `TIFFDefaultTileSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern void TIFFDefaultTileSize ( TIFF * , uint32_t * , uint32_t * )
```

Вычислите размер плитки по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то мы выбираем размер согласно определенной эвристике.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFDefaultTileSize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_tile.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L254) · [tiffio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L414)


<a id="method-capi_3f451298305ee3fb"></a>
## `TIFFDeferStrileArrayWriting`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFDeferStrileArrayWriting ( TIFF * )
```

Это расширенная function записи, которую необходимо использовать в определенной последовательности и обычно вместе с TIFFForceStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — изменить расположение array [Strip/Tile][Offsets/ByteCounts] в файле. Точнее, при вызове TIFFWriteCheck() записи тегов для этих array будут записаны с type = count = offset = 0 в качестве временного значения.

Его эффект действителен только для текущего каталога и до первого вызова TIFFWriteDirectory() и будет сброшен при смене каталога.

Типичная последовательность вызовов:
TIFFOpen() [ TIFFCreateDirectory(tif) ] Установить field с вызовами TIFFSetField(tif, ...) TIFFDeferStrileArrayWriting(tif) TIFFWriteCheck(tif, ...) TIFFWriteDirectory(tif) ... потенциально создать другие каталоги и вернуться в указанный выше каталог TIFFForceStrileArrayWriting(tif): создать array в конце файла

Возвращает 1 в случае успеха и 0 в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFDeferStrileArrayWriting(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirwrite.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L243) · [tiffio.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L460)


<a id="method-capi_e592f8646a758913"></a>
## `TIFFError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const char *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern void TIFFError ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L498)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44446e60d02774c0"></a>
## `TIFFErrorExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `thandle_t` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern void TIFFErrorExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L500)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41497ac628389a63"></a>
## `TIFFErrorExtR`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern void TIFFErrorExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L513)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b679ebb18f145e9c"></a>
## `TIFFFdOpen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `const char *` | Параметр исходного C-объявления. |

```c
extern TIFF * TIFFFdOpen ( int , const char * , const char * )
```

**Native result:** `TIFF *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFdOpen(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L544)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_409086e7d13acead"></a>
## `TIFFFdOpenExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `const char *` | Параметр исходного C-объявления. |
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |

```c
extern TIFF * TIFFFdOpenExt ( int , const char * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFdOpenExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; opts := input_opts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L545)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b670b232d17c9f4"></a>
## `TIFFFieldDataType`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern TIFFDataType TIFFFieldDataType ( const TIFFField * )
```

**Native result:** `TIFFDataType`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldDataType(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L357)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23a61b4e5c0db6ca"></a>
## `TIFFFieldIsAnonymous`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern int TIFFFieldIsAnonymous ( const TIFFField * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldIsAnonymous(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L367)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_913e1579e5066dd2"></a>
## `TIFFFieldName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern const char * TIFFFieldName ( const TIFFField * )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldName(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L356)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8489bb758c25b9d5"></a>
## `TIFFFieldPassCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern int TIFFFieldPassCount ( const TIFFField * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldPassCount(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L358)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c2100868675643c"></a>
## `TIFFFieldReadCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern int TIFFFieldReadCount ( const TIFFField * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldReadCount(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L359)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5230f1cf4da420d7"></a>
## `TIFFFieldSetGetCountSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern int TIFFFieldSetGetCountSize ( const TIFFField * )
```

Возвращает размер parameter count функций TIFFSetField() и TIFFGetField(), а также, если это необходимо: 0=none, 2=uint16_t, 4=uint32_t

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldSetGetCountSize(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirinfo.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L811) · [tiffio.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L364)


<a id="method-capi_e14f409ed493cebb"></a>
## `TIFFFieldSetGetSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern int TIFFFieldSetGetSize ( const TIFFField * )
```

Возвращает размер внутренней памяти TIFFSetGetFieldType в byte. TIFFSetField() и TIFFGetField() должны предоставить соответствующий parameter. Заменяет внутренние function _TIFFDataSize() и _TIFFSetGetFieldSize() на доступную теперь внешнюю function TIFFFieldSetGetSize().

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldSetGetSize(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirinfo.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L725) · [tiffio.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L362)


<a id="method-capi_a32cf226c4f86d2c"></a>
## `TIFFFieldTag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFFieldTag ( const TIFFField * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldTag(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L355)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2fc87dccb6479729"></a>
## `TIFFFieldWithName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern const TIFFField * TIFFFieldWithName ( TIFF * , const char * )
```

**Native result:** `const TIFFField *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldWithName(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L353)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1945b6f1842bfd18"></a>
## `TIFFFieldWithTag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern const TIFFField * TIFFFieldWithTag ( TIFF * , uint32_t )
```

**Native result:** `const TIFFField *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldWithTag(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L352)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08a1474bca012659"></a>
## `TIFFFieldWriteCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const TIFFField *` | Параметр исходного C-объявления. |

```c
extern int TIFFFieldWriteCount ( const TIFFField * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFieldWriteCount(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L360)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90a5af98a126e695"></a>
## `TIFFFileName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern const char * TIFFFileName ( TIFF * )
```

Вернуть имя открытого файла.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFileName(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L802) · [tiffio.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L496)


<a id="method-capi_8529c80af56ed092"></a>
## `TIFFFileno`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFFileno ( TIFF * )
```

Возвращает descriptor ввода-вывода открытого файла.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFileno(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L817) · [tiffio.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L415)


<a id="method-capi_76e0c4e696c94d70"></a>
## `TIFFFindCODEC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern const TIFFCodec * TIFFFindCODEC ( uint16_t )
```

**Native result:** `const TIFFCodec *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFindCODEC(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf185ab1a2612a30"></a>
## `TIFFFindField`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `TIFFDataType` | Параметр исходного C-объявления. |

```c
extern const TIFFField * TIFFFindField ( TIFF * , uint32_t , TIFFDataType )
```

**Native result:** `const TIFFField *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFindField(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L351)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6195af5dbe83e48"></a>
## `TIFFFlush`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFFlush ( TIFF * tif )
```

Библиотека TIFF.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFlush(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_flush.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L25) · [tiffio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L386)


<a id="method-capi_559f8fa69fd607f2"></a>
## `TIFFFlushData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFFlushData ( TIFF * tif )
```

Сбросить буферизованные данные в файл.

Фрэнк Вармердам'2000: Я изменил это, чтобы возвращать 1, если TIFF_BEENWRITING не установлен, так что TIFFFlush() продолжит запись каталога.
В документации говорится, что возврат 1 является индикатором ошибки, но отсутствие записи не является ошибкой.  Надеюсь, это не создаст проблем для других людей.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFlushData(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_flush.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L137) · [tiffio.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L387)


<a id="method-capi_b15fa1d0e83e876a"></a>
## `TIFFForceStrileArrayWriting`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFForceStrileArrayWriting ( TIFF * )
```

Это расширенная function записи, которую необходимо использовать в определенной последовательности и вместе с TIFFDeferStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — принудительно записать array [Strip/Tile][Offsets/ByteCounts] в конец файла, когда они еще не были перезаписаны.

Типичная последовательность вызовов:
TIFFOpen() [ TIFFCreateDirectory(tif) ] Установить field с вызовами TIFFSetField(tif, ...) TIFFDeferStrileArrayWriting(tif) TIFFWriteCheck(tif, ...) TIFFWriteDirectory(tif) ... потенциально создать другие каталоги и вернуться в указанный выше каталог TIFFForceStrileArrayWriting(tif)

Возвращает 1 в случае успеха и 0 в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFForceStrileArrayWriting(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_flush.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L57) · [tiffio.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L461)


<a id="method-capi_8689ece2a64e6379"></a>
## `TIFFFreeDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern void TIFFFreeDirectory ( TIFF * )
```

Освободите storage, связанное с каталогом.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFFreeDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1656) · [tiffio.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L444)


<a id="method-capi_4cf7b52b520f4da9"></a>
## `TIFFGetBitRevTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |

```c
extern const unsigned char * TIFFGetBitRevTable ( int )
```

**Native result:** `const unsigned char *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetBitRevTable(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L603)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2086fcb9db45882b"></a>
## `TIFFGetClientInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern void * TIFFGetClientInfo ( TIFF * , const char * )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetClientInfo(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L381)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_187370964aacabcd"></a>
## `TIFFGetCloseProc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern TIFFCloseProc TIFFGetCloseProc ( TIFF * )
```

Возвращает pointer на method закрытия файла.

**Native result:** `TIFFCloseProc`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetCloseProc(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L931) · [tiffio.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L430)


<a id="method-capi_581ba05e313b9013"></a>
## `TIFFGetConfiguredCODECs`

### Аргументы

Без аргументов.

```c
extern TIFFCodec * TIFFGetConfiguredCODECs ( void )
```

Получить список настроенных кодеков, как встроенных, так и зарегистрированных пользователем. Вызывающая сторона несет ответственность за освобождение этой structure.

**Результат:** возвращает array record TIFFCodec (последняя record должна быть NULL) или NULL, если function не удалась.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetConfiguredCODECs()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tif_compress.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L277) · [tiffio.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L320)


<a id="method-capi_2b008a5394fb44b1"></a>
## `TIFFGetField`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `tag` | `uint32_t` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern int TIFFGetField ( TIFF * tif , uint32_t tag , ... )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L388)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4fcd502ccb905ce"></a>
## `TIFFGetFieldDefaulted`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `tag` | `uint32_t` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern int TIFFGetFieldDefaulted ( TIFF * tif , uint32_t tag , ... )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L390)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_137116ccc523adf8"></a>
## `TIFFGetMapFileProc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern TIFFMapFileProc TIFFGetMapFileProc ( TIFF * )
```

Возвращает pointer на method отображения memory.

**Native result:** `TIFFMapFileProc`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetMapFileProc(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L941) · [tiffio.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L432)


<a id="method-capi_d3fb917aa6d28da6"></a>
## `TIFFGetMaxCompressionRatio`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFGetMaxCompressionRatio ( TIFF * tif )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetMaxCompressionRatio(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L587)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ddc4c296b2d696d"></a>
## `TIFFGetMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFGetMode ( TIFF * )
```

Вернитесь в режим чтения/записи.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetMode(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L847) · [tiffio.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L419)


<a id="method-capi_cdc2701fa9b2720b"></a>
## `TIFFGetReadProc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern TIFFReadWriteProc TIFFGetReadProc ( TIFF * )
```

Возвращает pointer на method чтения файла.

**Native result:** `TIFFReadWriteProc`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetReadProc(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L916) · [tiffio.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L427)


<a id="method-capi_c19e78d8cd579d7f"></a>
## `TIFFGetSeekProc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern TIFFSeekProc TIFFGetSeekProc ( TIFF * )
```

Возвращает pointer на method поиска файла.

**Native result:** `TIFFSeekProc`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetSeekProc(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L926) · [tiffio.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L429)


<a id="method-capi_792bd1bd025a65c6"></a>
## `TIFFGetSizeProc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern TIFFSizeProc TIFFGetSizeProc ( TIFF * )
```

Возвращает pointer на method запроса размера файла.

**Native result:** `TIFFSizeProc`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetSizeProc(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L936) · [tiffio.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L431)


<a id="method-capi_415a7315472816f7"></a>
## `TIFFGetStrileByteCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strile` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFGetStrileByteCount ( TIFF * tif , uint32_t strile )
```

Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCount(tif := input_tif; strile := input_strile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirread.c:8522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8522) · [tiffio.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L606)


<a id="method-capi_b4f686f54d79ca21"></a>
## `TIFFGetStrileByteCountWithErr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strile` | `uint32_t` | Параметр исходного C-объявления. |
| `pbErr` | `int *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFGetStrileByteCountWithErr ( TIFF * tif , uint32_t strile , int * pbErr )
```

Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCountWithErr(tif := input_tif; strile := input_strile; pbErr := input_pbErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirread.c:8529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8529) · [tiffio.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L609)


<a id="method-capi_7875a8ce1a075a56"></a>
## `TIFFGetStrileOffset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strile` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFGetStrileOffset ( TIFF * tif , uint32_t strile )
```

Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetStrileOffset(tif := input_tif; strile := input_strile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirread.c:8505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8505) · [tiffio.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L605)


<a id="method-capi_b4d8378c3f655c3c"></a>
## `TIFFGetStrileOffsetWithErr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strile` | `uint32_t` | Параметр исходного C-объявления. |
| `pbErr` | `int *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFGetStrileOffsetWithErr ( TIFF * tif , uint32_t strile , int * pbErr )
```

Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetStrileOffsetWithErr(tif := input_tif; strile := input_strile; pbErr := input_pbErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirread.c:8512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8512) · [tiffio.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L607)


<a id="method-capi_1b9d32b0a518e2f2"></a>
## `TIFFGetTagListCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFGetTagListCount ( TIFF * )
```

* Материалы, связанные с обработкой тегов и созданием пользовательских тегов.

Библиотека TIFF.

Различные процедуры поддерживают внешнее расширение набора тегов и другие возможности расширения приложения.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetTagListCount(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_extension.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L25) · [tiffio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L335) · [tiffio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L338)


<a id="method-capi_6e8a6abc74f90ea2"></a>
## `TIFFGetTagListEntry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `tag_index` | `int` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFGetTagListEntry ( TIFF * , int tag_index )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetTagListEntry(arg1 := input_arg1; tag_index := input_tag_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L339)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9b37096c068f4b2"></a>
## `TIFFGetUnmapFileProc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern TIFFUnmapFileProc TIFFGetUnmapFileProc ( TIFF * )
```

Возвращает pointer на method разображения memory.

**Native result:** `TIFFUnmapFileProc`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetUnmapFileProc(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L946) · [tiffio.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L433)


<a id="method-capi_e431c40c18f4fcd4"></a>
## `TIFFGetVersion`

### Аргументы

Без аргументов.

```c
extern const char * TIFFGetVersion ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tiffio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7db1f3e93a3fddb"></a>
## `TIFFGetWriteProc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern TIFFReadWriteProc TIFFGetWriteProc ( TIFF * )
```

Возвращает pointer на method записи файла.

**Native result:** `TIFFReadWriteProc`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFGetWriteProc(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L921) · [tiffio.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L428)


<a id="method-capi_afdb2f613c7e81d6"></a>
## `TIFFIsBigEndian`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFIsBigEndian ( TIFF * )
```

Возвращает ненулевое значение, если данный файл был записан в порядке обратного байта.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFIsBigEndian(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L903) · [tiffio.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L425)


<a id="method-capi_155e1eadb483a51f"></a>
## `TIFFIsBigTIFF`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFIsBigTIFF ( TIFF * )
```

Возвращает ненулевое значение, если данный файл имеет стиль BigTIFF.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFIsBigTIFF(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L911) · [tiffio.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L426)


<a id="method-capi_c64e1b49f4c3aff0"></a>
## `TIFFIsByteSwapped`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFIsByteSwapped ( TIFF * )
```

Возвращайте ненулевое значение, если в файле есть данные с перестановкой byte.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFIsByteSwapped(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L888) · [tiffio.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L422)


<a id="method-capi_f0701bb764382ae6"></a>
## `TIFFIsCODECConfigured`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern int TIFFIsCODECConfigured ( uint16_t )
```

Проверяем, есть ли у нас рабочий кодек для конкретной схемы кодирования.

**Результат:** возвращает 1, если кодек настроен и работает. В противном случае будет возвращен 0.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFIsCODECConfigured(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_codec.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_codec.c#L139) · [tiffio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L319)


<a id="method-capi_c92fe91053e52bbf"></a>
## `TIFFIsMSB2LSB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFIsMSB2LSB ( TIFF * )
```

Возвращает ненулевое значение, если данные возвращаются в порядке bit от MSB до LSB.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFIsMSB2LSB(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L898) · [tiffio.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L424)


<a id="method-capi_79772dcd77b41f63"></a>
## `TIFFIsTiled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFIsTiled ( TIFF * )
```

Возвращает ненулевое значение, если файл организован в виде плиток; ноль, если они организованы в виде полос.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFIsTiled(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L862) · [tiffio.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L421)


<a id="method-capi_acbd6252251b79e4"></a>
## `TIFFIsUpSampled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFIsUpSampled ( TIFF * )
```

Возвращайте ненулевое значение, если данные возвращаются с повышенной выборкой.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFIsUpSampled(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L893) · [tiffio.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L423)


<a id="method-capi_86ece1600e0f5b9e"></a>
## `TIFFLastDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFLastDirectory ( TIFF * )
```

Возвращает указание того, находимся ли мы в последнем каталоге файла.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFLastDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2262) · [tiffio.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L449)


<a id="method-capi_ecc289faeb7dc23e"></a>
## `TIFFMergeFieldInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `const TIFFFieldInfo [ ]` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int TIFFMergeFieldInfo ( TIFF * , const TIFFFieldInfo [ ] , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFMergeFieldInfo(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L666)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3255f8fc70ac1b8"></a>
## `TIFFNumberOfDirectories`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern tdir_t TIFFNumberOfDirectories ( TIFF * )
```

Подсчитайте количество каталогов в файле.

**Native result:** `tdir_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFNumberOfDirectories(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2066) · [tiffio.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L436)


<a id="method-capi_d4b9df1ecb67ba36"></a>
## `TIFFNumberOfStrips`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFNumberOfStrips ( TIFF * )
```

Вычислите, сколько полосок в изображении.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFNumberOfStrips(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_strip.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L73) · [tiffio.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L567)


<a id="method-capi_fe0f060a176adfa4"></a>
## `TIFFNumberOfTiles`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint32_t TIFFNumberOfTiles ( TIFF * )
```

Вычислите, сколько плиток в изображении.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFNumberOfTiles(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_tile.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L143) · [tiffio.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L561)


<a id="method-capi_14f3b07949f990f4"></a>
## `TIFFOpen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const char *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern TIFF * TIFFOpen ( const char * , const char * )
```

Откройте файл TIFF для чтения/записи.

**Native result:** `TIFF *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpen(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_unix.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L230) · [tiffio.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L537)


<a id="method-capi_e1a1dc5ee55ded25"></a>
## `TIFFOpenExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const char *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |

```c
extern TIFF * TIFFOpenExt ( const char * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenExt(arg1 := input_arg1; arg2 := input_arg2; opts := input_opts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L538)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc2c2737f00f8acd"></a>
## `TIFFOpenOptionsAlloc`

### Аргументы

Без аргументов.

```c
extern TIFFOpenOptions * TIFFOpenOptionsAlloc ( void )
```

**Native result:** `TIFFOpenOptions *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsAlloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tiffio.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d93ccd814d07697"></a>
## `TIFFOpenOptionsFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |

```c
extern void TIFFOpenOptionsFree ( TIFFOpenOptions * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsFree(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L518)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6ed0ba09abd0ae8"></a>
## `TIFFOpenOptionsSetErrorHandlerExtR`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |
| `handler` | `TIFFErrorHandlerExtR` | Параметр исходного C-объявления. |
| `errorhandler_user_data` | `void *` | Параметр исходного C-объявления. |

```c
extern void TIFFOpenOptionsSetErrorHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * errorhandler_user_data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(opts := input_opts; handler := input_handler; errorhandler_user_data := input_errorhandler_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L529)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50f31fb7d12463c3"></a>
## `TIFFOpenOptionsSetMaxCumulatedMemAlloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |
| `max_cumulated_mem_alloc` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFOpenOptionsSetMaxCumulatedMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_cumulated_mem_alloc )
```

Определите ограничение в byte для совокупного выделения memory, выполняемого libtiff для данного handle TIFF. Если для max_cumulated_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxSingleMemAlloc() не будут применяться.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(opts := input_opts; max_cumulated_mem_alloc := input_max_cumulated_mem_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L100) · [tiffio.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L523)


<a id="method-capi_70f4c4f33f29ecea"></a>
## `TIFFOpenOptionsSetMaxSingleMemAlloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |
| `max_single_mem_alloc` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFOpenOptionsSetMaxSingleMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_single_mem_alloc )
```

Определите ограничение в byte для одного memory allocation, выполняемого libtiff. Если для max_single_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxCumulatedMemAlloc() применяться не будут.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(opts := input_opts; max_single_mem_alloc := input_max_single_mem_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L89) · [tiffio.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L520)


<a id="method-capi_a6bef27d58dc8fcf"></a>
## `TIFFOpenOptionsSetWarnAboutUnknownTags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |
| `warn_about_unknown_tags` | `int` | Параметр исходного C-объявления. |

```c
extern void TIFFOpenOptionsSetWarnAboutUnknownTags ( TIFFOpenOptions * opts , int warn_about_unknown_tags )
```

Должно ли выдаваться предупреждение при обнаружении неизвестного тега. По умолчанию — FALSE, поскольку libtiff 4.7.1.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(opts := input_opts; warn_about_unknown_tags := input_warn_about_unknown_tags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L112) · [tiffio.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L526)


<a id="method-capi_df072e46746d1476"></a>
## `TIFFOpenOptionsSetWarningHandlerExtR`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |
| `handler` | `TIFFErrorHandlerExtR` | Параметр исходного C-объявления. |
| `warnhandler_user_data` | `void *` | Параметр исходного C-объявления. |

```c
extern void TIFFOpenOptionsSetWarningHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * warnhandler_user_data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(opts := input_opts; handler := input_handler; warnhandler_user_data := input_warnhandler_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L533)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0995f39b4a2e6f7d"></a>
## `TIFFOpenW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const wchar_t *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern TIFF * TIFFOpenW ( const wchar_t * , const char * )
```

Откройте файл TIFF с именем файла в Юникоде для чтения/записи.

**Native result:** `TIFF *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenW(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_unix.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L276) · [tiffio.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L540)


<a id="method-capi_7c022437737fc613"></a>
## `TIFFOpenWExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const wchar_t *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `opts` | `TIFFOpenOptions *` | Параметр исходного C-объявления. |

```c
extern TIFF * TIFFOpenWExt ( const wchar_t * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFOpenWExt(arg1 := input_arg1; arg2 := input_arg2; opts := input_opts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L541)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9e78e8d853eec90"></a>
## `TIFFPrintDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `FILE *` | Параметр исходного C-объявления. |
| `arg3` | `long` | Параметр исходного C-объявления. |

```c
extern void TIFFPrintDirectory ( TIFF * , FILE * , long )
```

Распечатайте содержимое текущего каталога в указанный файловый stream stdio.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFPrintDirectory(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_print.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_print.c#L244) · [tiffio.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L474)


<a id="method-capi_42836e305fd73d7b"></a>
## `TIFFRGBAImageBegin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFRGBAImage *` | Параметр исходного C-объявления. |
| `arg2` | `TIFF *` | Параметр исходного C-объявления. |
| `arg3` | `int` | Параметр исходного C-объявления. |
| `arg4` | `char [ 1024 ]` | Параметр исходного C-объявления. |

```c
extern int TIFFRGBAImageBegin ( TIFFRGBAImage * , TIFF * , int , char [ 1024 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRGBAImageBegin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L491)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2372a73a4af01b09"></a>
## `TIFFRGBAImageEnd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFRGBAImage *` | Параметр исходного C-объявления. |

```c
extern void TIFFRGBAImageEnd ( TIFFRGBAImage * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRGBAImageEnd(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L494)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_327d51e00922fa33"></a>
## `TIFFRGBAImageGet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFRGBAImage *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int TIFFRGBAImageGet ( TIFFRGBAImage * , uint32_t * , uint32_t , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRGBAImageGet(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L492)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3b86d9dcf1f64f7"></a>
## `TIFFRGBAImageOK`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `char [ 1024 ]` | Параметр исходного C-объявления. |

```c
extern int TIFFRGBAImageOK ( TIFF * , char [ 1024 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRGBAImageOK(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L490)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d3392e9d73b2725"></a>
## `TIFFRasterScanlineSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFRasterScanlineSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L400)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11dfc8b0ba97efd3"></a>
## `TIFFRasterScanlineSize64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFRasterScanlineSize64 ( TIFF * tif )
```

Возвращает количество byte, необходимое для хранения полной декодированной и упакованной растровой строки (в отличие от размера ввода-вывода, возвращаемого TIFFScanlineSize, который может быть меньше, если данные хранятся в отдельных плоскостях).

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize64(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_strip.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L385) · [tiffio.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L399)


<a id="method-capi_3eac30a68537a58c"></a>
## `TIFFRawStripSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strip` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFRawStripSize ( TIFF * tif , uint32_t strip )
```

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRawStripSize(tif := input_tif; strip := input_strip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L404)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_953253e1220d3ca5"></a>
## `TIFFRawStripSize64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strip` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFRawStripSize64 ( TIFF * tif , uint32_t strip )
```

Вычислите # byte в необработанной полосе.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRawStripSize64(tif := input_tif; strip := input_strip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_strip.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L184) · [tiffio.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L403)


<a id="method-capi_b4ffc73dad62de61"></a>
## `TIFFReadBufferSetup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `bp` | `void *` | Параметр исходного C-объявления. |
| `size` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern int TIFFReadBufferSetup ( TIFF * tif , void * bp , tmsize_t size )
```

Настройте buffer необработанных данных для подготовки к чтению полосы необработанных данных. Если buffer указан как ноль, то библиотека выделяет buffer соответствующего размера. В противном случае клиент должен гарантировать, что buffer достаточно велик для хранения любой отдельной полосы необработанных данных.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadBufferSetup(tif := input_tif; bp := input_bp; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_read.c:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1477) · [tiffio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L440)


<a id="method-capi_4cde705b661748e6"></a>
## `TIFFReadCustomDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `diroff` | `toff_t` | Параметр исходного C-объявления. |
| `infoarray` | `const TIFFFieldArray *` | Параметр исходного C-объявления. |

```c
extern int TIFFReadCustomDirectory ( TIFF * tif , toff_t diroff , const TIFFFieldArray * infoarray )
```

Считайте пользовательский каталог по произвольному offset. Код очень похож на TIFFReadDirectory().

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadCustomDirectory(tif := input_tif; diroff := input_diroff; infoarray := input_infoarray)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirread.c:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5370) · [tiffio.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L393)


<a id="method-capi_e9f0444ab9f7c29e"></a>
## `TIFFReadDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFReadDirectory ( TIFF * tif )
```

Считайте следующий каталог TIFF из файла и преобразуйте его во внутренний format. Читаем каталоги последовательно.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadDirectory(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirread.c:4324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L4324) · [tiffio.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L392)


<a id="method-capi_ec3b982d4dd93cb4"></a>
## `TIFFReadEXIFDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `diroff` | `toff_t` | Параметр исходного C-объявления. |

```c
extern int TIFFReadEXIFDirectory ( TIFF * tif , toff_t diroff )
```

EXIF — это важный частный случай пользовательского IFD, поэтому у нас есть специальная function для его чтения.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadEXIFDirectory(tif := input_tif; diroff := input_diroff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirread.c:5556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5556) · [tiffio.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L395)


<a id="method-capi_4ca06bd01fc79f91"></a>
## `TIFFReadEncodedStrip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strip` | `uint32_t` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `size` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFReadEncodedStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )
```

Считайте полосу данных и распакуйте указанный объем в предоставленный пользователем buffer.

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadEncodedStrip(tif := input_tif; strip := input_strip; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_read.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L566) · [tiffio.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L568)


<a id="method-capi_319fbd1a381ed05a"></a>
## `TIFFReadEncodedTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `tile` | `uint32_t` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `size` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFReadEncodedTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )
```

Считайте фрагмент данных и распакуйте указанный объем в предоставленный пользователем buffer.

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadEncodedTile(tif := input_tif; tile := input_tile; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_read.c:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1035) · [tiffio.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L572)


<a id="method-capi_0aa823f358536136"></a>
## `TIFFReadFromUserBuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strile` | `uint32_t` | Параметр исходного C-объявления. |
| `inbuf` | `void *` | Параметр исходного C-объявления. |
| `insize` | `tmsize_t` | Параметр исходного C-объявления. |
| `outbuf` | `void *` | Параметр исходного C-объявления. |
| `outsize` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern int TIFFReadFromUserBuffer ( TIFF * tif , uint32_t strile , void * inbuf , tmsize_t insize , void * outbuf , tmsize_t outsize )
```

Используйте предоставленный input buffer (inbuf, insize) и распакуйте его в (outbuf, outsize). Эта function заменяет использование TIFFReadEncodedStrip()/TIFFReadEncodedTile(), когда пользователь может предоставить buffer для входных данных, например, когда он хочет избежать чтения libtiff значений offset/счета строк из array [Strip|Tile][Offsets/ByteCounts]. Содержимое inbuf должно быть доступно для записи (если требуется перестановка bit). Возвращает 1 в случае успеха, 0 в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadFromUserBuffer(tif := input_tif; strile := input_strile; inbuf := input_inbuf; insize := input_insize; outbuf := input_outbuf; outsize := input_outsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_read.c:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1652) · [tiffio.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L576)


<a id="method-capi_f3a1383a41b42dc3"></a>
## `TIFFReadGPSDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `diroff` | `toff_t` | Параметр исходного C-объявления. |

```c
extern int TIFFReadGPSDirectory ( TIFF * tif , toff_t diroff )
```

--: EXIF-GPS Чтение пользовательского каталога как еще один частный случай пользовательского IFD.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadGPSDirectory(tif := input_tif; diroff := input_diroff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirread.c:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5565) · [tiffio.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L396)


<a id="method-capi_ba6873cef6396084"></a>
## `TIFFReadRGBAImage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `uint32_t *` | Параметр исходного C-объявления. |
| `arg5` | `int` | Параметр исходного C-объявления. |

```c
extern int TIFFReadRGBAImage ( TIFF * , uint32_t , uint32_t , uint32_t * , int )
```

Считайте указанное изображение в растр format ABGR. По умолчанию используйте нижнее левое начало координат для растра.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadRGBAImage(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_getimage.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L655) · [tiffio.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L479)


<a id="method-capi_863e3bba3696bc69"></a>
## `TIFFReadRGBAImageOriented`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `uint32_t *` | Параметр исходного C-объявления. |
| `arg5` | `int` | Параметр исходного C-объявления. |
| `arg6` | `int` | Параметр исходного C-объявления. |

```c
extern int TIFFReadRGBAImageOriented ( TIFF * , uint32_t , uint32_t , uint32_t * , int , int )
```

Считайте указанное изображение в растр format ABGR с учетом указанной ориентации.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadRGBAImageOriented(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_getimage.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L630) · [tiffio.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L480)


<a id="method-capi_4c9231f42126911b"></a>
## `TIFFReadRGBAStrip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern int TIFFReadRGBAStrip ( TIFF * , uint32_t , uint32_t * )
```

Считайте все данные из файла и преобразуйте их в форму RGBA. Если это последняя полоса, то она будет содержать только ту часть полосы, которая фактически находится в пространстве изображения. Результат организован снизу вверх.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadRGBAStrip(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_getimage.c:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3419) · [tiffio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L484)


<a id="method-capi_cd8b457c903fdcb0"></a>
## `TIFFReadRGBAStripExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t *` | Параметр исходного C-объявления. |
| `stop_on_error` | `int` | Параметр исходного C-объявления. |

```c
extern int TIFFReadRGBAStripExt ( TIFF * , uint32_t , uint32_t * , int stop_on_error )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadRGBAStripExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; stop_on_error := input_stop_on_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L486)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff4e3f3b2ecfd4ce"></a>
## `TIFFReadRGBATile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern int TIFFReadRGBATile ( TIFF * , uint32_t , uint32_t , uint32_t * )
```

Считайте данные из файла целиком и преобразуйте их в форму RGBA. Возвращенные данные RGBA организованы снизу вверх по плитке и могут включать обнуленные области, если плитка выходит за пределы изображения.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadRGBATile(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_getimage.c:3495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3495) · [tiffio.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L485)


<a id="method-capi_8e58091c671188f5"></a>
## `TIFFReadRGBATileExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `uint32_t *` | Параметр исходного C-объявления. |
| `stop_on_error` | `int` | Параметр исходного C-объявления. |

```c
extern int TIFFReadRGBATileExt ( TIFF * , uint32_t , uint32_t , uint32_t * , int stop_on_error )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadRGBATileExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; stop_on_error := input_stop_on_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a2a4603f90c33ba"></a>
## `TIFFReadRawStrip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strip` | `uint32_t` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `size` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFReadRawStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )
```

Прочитайте полосу данных из файла.

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadRawStrip(tif := input_tif; strip := input_strip; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_read.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L772) · [tiffio.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L570)


<a id="method-capi_f27dedd1d73e13c9"></a>
## `TIFFReadRawTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `tile` | `uint32_t` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `size` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFReadRawTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )
```

Считайте фрагмент данных из файла.

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadRawTile(tif := input_tif; tile := input_tile; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_read.c:1257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1257) · [tiffio.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L574)


<a id="method-capi_532880442c2a0dc9"></a>
## `TIFFReadScanline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `row` | `uint32_t` | Параметр исходного C-объявления. |
| `sample` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern int TIFFReadScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadScanline(tif := input_tif; buf := input_buf; row := input_row; sample := input_sample)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L475)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84e6ffeda825c37a"></a>
## `TIFFReadTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `x` | `uint32_t` | Параметр исходного C-объявления. |
| `y` | `uint32_t` | Параметр исходного C-объявления. |
| `z` | `uint32_t` | Параметр исходного C-объявления. |
| `s` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFReadTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Прочитайте и распакуйте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReadTile(tif := input_tif; buf := input_buf; x := input_x; y := input_y; z := input_z; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_read.c:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1022) · [tiffio.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L562)


<a id="method-capi_0835b957c51240b4"></a>
## `TIFFRegisterCODEC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint16_t` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `TIFFInitMethod` | Параметр исходного C-объявления. |

```c
extern TIFFCodec * TIFFRegisterCODEC ( uint16_t , const char * , TIFFInitMethod )
```

**Native result:** `TIFFCodec *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRegisterCODEC(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L317)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_141fc35b342c54e2"></a>
## `TIFFReverseBits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cp` | `uint8_t *` | Параметр исходного C-объявления. |
| `n` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFReverseBits ( uint8_t * cp , tmsize_t n )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFReverseBits(cp := input_cp; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L602)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f569faf90aca047"></a>
## `TIFFRewriteDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFRewriteDirectory ( TIFF * )
```

Аналогично TIFFWriteDirectory(), но если каталог уже был записан один раз, он перемещается в конец файла, если его размер изменился. Обратите внимание, что это приведет к потере ранее использованного пространства каталога.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFRewriteDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirwrite.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L476) · [tiffio.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L459)


<a id="method-capi_041f379714864404"></a>
## `TIFFScanlineSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFScanlineSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFScanlineSize(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L398)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a6ec3c9113a2c9e"></a>
## `TIFFScanlineSize64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFScanlineSize64 ( TIFF * tif )
```

Возвращает количество byte для чтения/записи при вызове одной из процедур ввода-вывода, ориентированных на строку сканирования. Обратите внимание, что это число может быть 1/выборок на пиксель, если данные хранятся в виде отдельных плоскостей. ScanlineSize в случае YCbCrSubsampling определяется как размер полосы, разделенный на высоту полосы, т. е. размер пакета вертикальных строк подвыборки, разделенный на вертикальную подвыборку. Таким образом, это должно иметь смысл при умножении на кратное значение вертикальной подвыборки.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFScanlineSize64(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_strip.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L281) · [tiffio.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L397)


<a id="method-capi_be2bc553eb1ac087"></a>
## `TIFFSetClientInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `void *` | Параметр исходного C-объявления. |
| `arg3` | `const char *` | Параметр исходного C-объявления. |

```c
extern void TIFFSetClientInfo ( TIFF * , void * , const char * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetClientInfo(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L382)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93c995472fb61b11"></a>
## `TIFFSetClientdata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `thandle_t` | Параметр исходного C-объявления. |

```c
extern thandle_t TIFFSetClientdata ( TIFF * , thandle_t )
```

Установите клиентские данные открытого файла и верните предыдущее значение.

**Native result:** `thandle_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetClientdata(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L837) · [tiffio.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L418)


<a id="method-capi_ab883e94cc4792b6"></a>
## `TIFFSetDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `tdir_t` | Параметр исходного C-объявления. |

```c
extern int TIFFSetDirectory ( TIFF * , tdir_t )
```

Установите n-й каталог в качестве текущего каталога. NB: Номера каталогов начинаются с 0.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2090) · [tiffio.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L450)


<a id="method-capi_ee236d3c225a9e82"></a>
## `TIFFSetErrorHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFErrorHandler` | Параметр исходного C-объявления. |

```c
extern TIFFErrorHandler TIFFSetErrorHandler ( TIFFErrorHandler )
```

**Native result:** `TIFFErrorHandler`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetErrorHandler(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L506)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc3f46e3ee5abb15"></a>
## `TIFFSetErrorHandlerExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFErrorHandlerExt` | Параметр исходного C-объявления. |

```c
extern TIFFErrorHandlerExt TIFFSetErrorHandlerExt ( TIFFErrorHandlerExt )
```

**Native result:** `TIFFErrorHandlerExt`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetErrorHandlerExt(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L507)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab3690704a5f8f8a"></a>
## `TIFFSetField`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern int TIFFSetField ( TIFF * , uint32_t , ... )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L453)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c99669b805e2d0d7"></a>
## `TIFFSetFileName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern const char * TIFFSetFileName ( TIFF * , const char * )
```

Установите имя файла.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetFileName(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L807) · [tiffio.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L497)


<a id="method-capi_53024d794b1ce445"></a>
## `TIFFSetFileno`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
extern int TIFFSetFileno ( TIFF * , int )
```

Установите descriptor ввода-вывода открытого файла и верните предыдущее значение.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetFileno(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L822) · [tiffio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L416)


<a id="method-capi_e5328a2d35478bd7"></a>
## `TIFFSetMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
extern int TIFFSetMode ( TIFF * , int )
```

Вернитесь в режим чтения/записи.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetMode(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_open.c:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L852) · [tiffio.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L420)


<a id="method-capi_f7611985755f4d20"></a>
## `TIFFSetSubDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint64_t` | Параметр исходного C-объявления. |

```c
extern int TIFFSetSubDirectory ( TIFF * , uint64_t )
```

Установите текущий каталог как каталог, расположенный по указанному offset файла. Этот интерфейс используется в основном для доступа к каталогам, связанным с тегом SubIFD (например, миниатюрам изображений).

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetSubDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2184) · [tiffio.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L451)


<a id="method-capi_0e36a2e402132539"></a>
## `TIFFSetTagExtender`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFExtendProc` | Параметр исходного C-объявления. |

```c
extern TIFFExtendProc TIFFSetTagExtender ( TIFFExtendProc )
```

**Native result:** `TIFFExtendProc`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetTagExtender(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L556)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_687c3e87744108ea"></a>
## `TIFFSetWarningHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFErrorHandler` | Параметр исходного C-объявления. |

```c
extern TIFFErrorHandler TIFFSetWarningHandler ( TIFFErrorHandler )
```

**Native result:** `TIFFErrorHandler`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetWarningHandler(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L508)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98db305019e654b9"></a>
## `TIFFSetWarningHandlerExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFErrorHandlerExt` | Параметр исходного C-объявления. |

```c
extern TIFFErrorHandlerExt TIFFSetWarningHandlerExt ( TIFFErrorHandlerExt )
```

**Native result:** `TIFFErrorHandlerExt`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetWarningHandlerExt(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_faa83f12d3a96423"></a>
## `TIFFSetWriteOffset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `off` | `toff_t` | Параметр исходного C-объявления. |

```c
extern void TIFFSetWriteOffset ( TIFF * tif , toff_t off )
```

Установите текущее offset записи. Это следует использовать только для установки offset к известному предыдущему местоположению (очень осторожно) или к 0, чтобы следующая запись добавлялась в конец файла.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetWriteOffset(tif := input_tif; off := input_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_write.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L1016) · [tiffio.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L590)


<a id="method-capi_0a27f26c3b2c3576"></a>
## `TIFFSetupStrips`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFSetupStrips ( TIFF * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSetupStrips(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L442)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41e4d8a19c0c0dc0"></a>
## `TIFFStripSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFStripSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFStripSize(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L402)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aae128034e23d557"></a>
## `TIFFStripSize64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFStripSize64 ( TIFF * tif )
```

Вычислите # byte в полосе (выровненной по строкам).

Обратите внимание: если RowsPerStrip больше, чем записанное ImageLength, размер полосы усекается, чтобы отразить фактическое пространство, необходимое для хранения полосы.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFStripSize64(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_strip.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L222) · [tiffio.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L401)


<a id="method-capi_c75172a049f460f0"></a>
## `TIFFSwabArrayOfDouble`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dp` | `double *` | Параметр исходного C-объявления. |
| `n` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabArrayOfDouble ( double * dp , tmsize_t n )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfDouble(dp := input_dp; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L601)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_484c1f4b618834e4"></a>
## `TIFFSwabArrayOfFloat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `float *` | Параметр исходного C-объявления. |
| `n` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabArrayOfFloat ( float * fp , tmsize_t n )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfFloat(fp := input_fp; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L600)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4ee8b9e92d256d7"></a>
## `TIFFSwabArrayOfLong`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lp` | `uint32_t *` | Параметр исходного C-объявления. |
| `n` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabArrayOfLong ( uint32_t * lp , tmsize_t n )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong(lp := input_lp; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L598)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_516882ab55283a80"></a>
## `TIFFSwabArrayOfLong8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lp` | `uint64_t *` | Параметр исходного C-объявления. |
| `n` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabArrayOfLong8 ( uint64_t * lp , tmsize_t n )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong8(lp := input_lp; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L599)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d52ebecbf3326b4"></a>
## `TIFFSwabArrayOfShort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wp` | `uint16_t *` | Параметр исходного C-объявления. |
| `n` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabArrayOfShort ( uint16_t * wp , tmsize_t n )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfShort(wp := input_wp; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L596)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_227d656ebd7432f7"></a>
## `TIFFSwabArrayOfTriples`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tp` | `uint8_t *` | Параметр исходного C-объявления. |
| `n` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabArrayOfTriples ( uint8_t * tp , tmsize_t n )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfTriples(tp := input_tp; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L597)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf72dd17e4edf009"></a>
## `TIFFSwabDouble`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `double *` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabDouble ( double * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabDouble(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L595)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2b5499b719023a9"></a>
## `TIFFSwabFloat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `float *` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabFloat ( float * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabFloat(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L594)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b8054fd0565a9de"></a>
## `TIFFSwabLong`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabLong ( uint32_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabLong(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L592)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4173a3c9b4de31e9"></a>
## `TIFFSwabLong8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint64_t *` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabLong8 ( uint64_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabLong8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L593)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_734fa8948d2118f0"></a>
## `TIFFSwabShort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint16_t *` | Параметр исходного C-объявления. |

```c
extern void TIFFSwabShort ( uint16_t * )
```

TIFF Поддержка замены bit и byte библиотеки.

XXX Предположим, короткие = 16-bit и длинные = 32-bit XXX.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFSwabShort(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_swab.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L25) · [tiffio.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L591)


<a id="method-capi_8b7337419c298b30"></a>
## `TIFFTileRowSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFTileRowSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFTileRowSize(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L408)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8196b5263367e9b0"></a>
## `TIFFTileRowSize64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFTileRowSize64 ( TIFF * tif )
```

Вычислите # byte в каждой строке плитки.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFTileRowSize64(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_tile.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L175) · [tiffio.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L407)


<a id="method-capi_f3d03e38144f0933"></a>
## `TIFFTileSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFTileSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFTileSize(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L410)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f5dab2d7c1602eb"></a>
## `TIFFTileSize64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFTileSize64 ( TIFF * tif )
```

Вычислите # byte в плитке, выровненной по строкам.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFTileSize64(tif := input_tif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_tile.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L239) · [tiffio.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L409)


<a id="method-capi_465110cddc65ee67"></a>
## `TIFFUnRegisterCODEC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFCodec *` | Параметр исходного C-объявления. |

```c
extern void TIFFUnRegisterCODEC ( TIFFCodec * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFUnRegisterCODEC(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L318)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8eda840c1ac7f599"></a>
## `TIFFUnlinkDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `tdir_t` | Параметр исходного C-объявления. |

```c
extern int TIFFUnlinkDirectory ( TIFF * , tdir_t )
```

Отсоедините указанный каталог от цепочки каталогов. Примечание. Первый каталог начинается с номера dirn=1. Это отличается от TIFFSetDirectory(), где первый каталог начинается с нуля.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFUnlinkDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:2268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2268) · [tiffio.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L452)


<a id="method-capi_80116722000e87e3"></a>
## `TIFFUnsetField`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int TIFFUnsetField ( TIFF * , uint32_t )
```

Очистите содержимое field во внутренней structure.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFUnsetField(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1178) · [tiffio.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L455)


<a id="method-capi_6e9f2e354f94add4"></a>
## `TIFFVGetField`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `tag` | `uint32_t` | Параметр исходного C-объявления. |
| `ap` | `va_list` | Параметр исходного C-объявления. |

```c
extern int TIFFVGetField ( TIFF * tif , uint32_t tag , va_list ap )
```

Как TIFFGetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFVGetField(tif := input_tif; tag := input_tag; ap := input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1618) · [tiffio.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L389)


<a id="method-capi_c10f304ef092d5dd"></a>
## `TIFFVGetFieldDefaulted`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `tag` | `uint32_t` | Параметр исходного C-объявления. |
| `ap` | `va_list` | Параметр исходного C-объявления. |

```c
extern int TIFFVGetFieldDefaulted ( TIFF * tif , uint32_t tag , va_list ap )
```

Аналогично TIFFGetField, но возвращает любое значение по умолчанию, если тег отсутствует в каталоге.

NB: Мы используем значение в каталоге, а не явные значения, поэтому значения по умолчанию существуют только в одном месте в библиотеке — в TIFFDefaultDirectory.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFVGetFieldDefaulted(tif := input_tif; tag := input_tag; ap := input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_aux.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_aux.c#L300) · [tiffio.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L391)


<a id="method-capi_e0de4c18a277a747"></a>
## `TIFFVSetField`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `va_list` | Параметр исходного C-объявления. |

```c
extern int TIFFVSetField ( TIFF * , uint32_t , va_list )
```

Подобно TIFFSetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFVSetField(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dir.c:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1220) · [tiffio.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L454)


<a id="method-capi_58e8ca0381008125"></a>
## `TIFFVStripSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `nrows` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFVStripSize ( TIFF * tif , uint32_t nrows )
```

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFVStripSize(tif := input_tif; nrows := input_nrows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L406)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca5bede6ba017b51"></a>
## `TIFFVStripSize64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `nrows` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFVStripSize64 ( TIFF * tif , uint32_t nrows )
```

Вычислите # byte в полосе переменной высоты с выравниванием по строкам.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFVStripSize64(tif := input_tif; nrows := input_nrows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_strip.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L168) · [tiffio.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L405)


<a id="method-capi_c80a3d2af5e14b65"></a>
## `TIFFVTileSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `nrows` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFVTileSize ( TIFF * tif , uint32_t nrows )
```

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFVTileSize(tif := input_tif; nrows := input_nrows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L412)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8578504c8149dad"></a>
## `TIFFVTileSize64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `nrows` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint64_t TIFFVTileSize64 ( TIFF * tif , uint32_t nrows )
```

Вычислите # byte в плитке переменной длины с выравниванием по строкам.

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFVTileSize64(tif := input_tif; nrows := input_nrows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_tile.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L223) · [tiffio.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L411)


<a id="method-capi_fed3a927e75c05ae"></a>
## `TIFFWarning`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const char *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern void TIFFWarning ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b4acd641e597672"></a>
## `TIFFWarningExt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `thandle_t` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern void TIFFWarningExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L504)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3800512ee49a1863"></a>
## `TIFFWarningExtR`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern void TIFFWarningExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tiffio.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96404151f108f5b0"></a>
## `TIFFWriteBufferSetup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `bp` | `void *` | Параметр исходного C-объявления. |
| `size` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern int TIFFWriteBufferSetup ( TIFF * tif , void * bp , tmsize_t size )
```

Настройте buffer необработанных данных, используемый для кодирования.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteBufferSetup(tif := input_tif; bp := input_bp; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_write.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L710) · [tiffio.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L441)


<a id="method-capi_8a2ec1a9c73af85f"></a>
## `TIFFWriteCheck`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |
| `arg3` | `const char *` | Параметр исходного C-объявления. |

```c
extern int TIFFWriteCheck ( TIFF * , int , const char * )
```

Убедитесь, что файл доступен для записи и что информация о каталоге настроена правильно. При выполнении последнего мы также "freeze" состояние каталога, чтобы важная информация не менялась.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteCheck(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_write.c:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L635) · [tiffio.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L443)


<a id="method-capi_4d69ea5273519ed3"></a>
## `TIFFWriteCustomDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |
| `arg2` | `uint64_t *` | Параметр исходного C-объявления. |

```c
extern int TIFFWriteCustomDirectory ( TIFF * , uint64_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteCustomDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L457)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a919531025ef3d06"></a>
## `TIFFWriteDirectory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFF *` | Параметр исходного C-объявления. |

```c
extern int TIFFWriteDirectory ( TIFF * )
```

Записать содержимое текущего каталога в указанный файл. Эта процедура не обрабатывает перезапись каталога с измененной дополнительной памятью.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteDirectory(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_dirwrite.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L232) · [tiffio.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L456)


<a id="method-capi_6b16e2d9fe14ac5b"></a>
## `TIFFWriteEncodedStrip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strip` | `uint32_t` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |
| `cc` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFWriteEncodedStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )
```

Закодируйте предоставленные данные и запишите их в указанную полосу.

NB: длину изображения необходимо настроить перед записью.

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteEncodedStrip(tif := input_tif; strip := input_strip; data := input_data; cc := input_cc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_write.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L243) · [tiffio.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L579)


<a id="method-capi_617db38a761fd4a2"></a>
## `TIFFWriteEncodedTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `tile` | `uint32_t` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |
| `cc` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFWriteEncodedTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )
```

Закодируйте предоставленные данные и запишите их в указанную плитку. Должно быть место для данных. function ограничивает отдельные записи в плитку размером плитки, но не проверяет (и не может) проверить, что множественные записи в одну и ту же плитку не записывают больше данных, чем размер плитки.

NB: длина изображения должна быть установлена перед записью; этот интерфейс не поддерживает автоматическое увеличение изображения при каждой записи (как это делает TIFFWriteScanline).

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteEncodedTile(tif := input_tif; tile := input_tile; data := input_data; cc := input_cc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_write.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L436) · [tiffio.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L583)


<a id="method-capi_dcf0dd20aa8c5a8c"></a>
## `TIFFWriteRawStrip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `strip` | `uint32_t` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |
| `cc` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFWriteRawStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )
```

Запишите предоставленные данные в указанную полосу.

NB: длину изображения необходимо настроить перед записью.

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteRawStrip(tif := input_tif; strip := input_strip; data := input_data; cc := input_cc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_write.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L357) · [tiffio.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L581)


<a id="method-capi_9c328cc646a8e45b"></a>
## `TIFFWriteRawTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `tile` | `uint32_t` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |
| `cc` | `tmsize_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFWriteRawTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )
```

Запишите предоставленные данные в указанную полосу. Должно быть место для данных; мы не проверяем, перекрываются ли полосы!

NB: длина изображения должна быть установлена перед записью; этот интерфейс не поддерживает автоматическое увеличение изображения при каждой записи (как это делает TIFFWriteScanline).

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteRawTile(tif := input_tif; tile := input_tile; data := input_data; cc := input_cc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_write.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L558) · [tiffio.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L585)


<a id="method-capi_9ebf776d5177c96c"></a>
## `TIFFWriteScanline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `row` | `uint32_t` | Параметр исходного C-объявления. |
| `sample` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern int TIFFWriteScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteScanline(tif := input_tif; buf := input_buf; row := input_row; sample := input_sample)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L477)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19ec7bf35183aa91"></a>
## `TIFFWriteTile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tif` | `TIFF *` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `x` | `uint32_t` | Параметр исходного C-объявления. |
| `y` | `uint32_t` | Параметр исходного C-объявления. |
| `z` | `uint32_t` | Параметр исходного C-объявления. |
| `s` | `uint16_t` | Параметр исходного C-объявления. |

```c
extern tmsize_t TIFFWriteTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Запишите и сжимайте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

**Native result:** `tmsize_t`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFWriteTile(tif := input_tif; buf := input_buf; x := input_x; y := input_y; z := input_z; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_write.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L417) · [tiffio.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L564)


<a id="method-capi_b89f3b03741355b3"></a>
## `TIFFXYZToRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFCIELabToRGB *` | Параметр исходного C-объявления. |
| `arg2` | `float` | Параметр исходного C-объявления. |
| `arg3` | `float` | Параметр исходного C-объявления. |
| `arg4` | `float` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t *` | Параметр исходного C-объявления. |
| `arg6` | `uint32_t *` | Параметр исходного C-объявления. |
| `arg7` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern void TIFFXYZToRGB ( TIFFCIELabToRGB * , float , float , float , uint32_t * , uint32_t * , uint32_t * )
```

Преобразуйте значение цвета из пространства XYZ в RGB.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFXYZToRGB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_color.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L86) · [tiffio.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L641)


<a id="method-capi_64f7e6315e64ab2c"></a>
## `TIFFYCbCrToRGBInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFYCbCrToRGB *` | Параметр исходного C-объявления. |
| `arg2` | `float *` | Параметр исходного C-объявления. |
| `arg3` | `float *` | Параметр исходного C-объявления. |

```c
extern int TIFFYCbCrToRGBInit ( TIFFYCbCrToRGB * , float * , float * )
```

Инициализируйте таблицы преобразования YCbCr->RGB. Преобразование производится согласно спецификации 6.0:

R = Y + Cr*(2 - 2*LumaRed) B = Y + Cb*(2 - 2*LumaBlue) G = Y
- LumaBlue*Cb*(2-2*LumaBlue)/LumaGreen
- LumaRed*Cr*(2-2*LumaRed)/LumaGreen

Чтобы избежать арифметики с плавающей запятой, дробные константы, выходящие из уравнений, представлены в виде значений с фиксированной запятой в диапазоне 0...2^16.  Мы также устраняем умножения, предварительно вычисляя возможные значения, индексированные Cb и Cr (в этом коде предполагается, что преобразование выполняется для выборок bit 8).

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFYCbCrToRGBInit(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tif_color.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L235) · [tiffio.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L644)


<a id="method-capi_03f7623eee27e85d"></a>
## `TIFFYCbCrtoRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `TIFFYCbCrToRGB *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `int32_t` | Параметр исходного C-объявления. |
| `arg4` | `int32_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t *` | Параметр исходного C-объявления. |
| `arg6` | `uint32_t *` | Параметр исходного C-объявления. |
| `arg7` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern void TIFFYCbCrtoRGB ( TIFFYCbCrToRGB * , uint32_t , int32_t , int32_t , uint32_t * , uint32_t * , uint32_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\TIFFYCbCrtoRGB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L645)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34f84cf4f4f0c972"></a>
## `XYZtoRGB24`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `float *` | Параметр исходного C-объявления. |
| `arg2` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern void XYZtoRGB24 ( float * , uint8_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\tiff\libtiff\XYZtoRGB24(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L618)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1487229d27c7dc59"></a>
## `uv_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `double *` | Параметр исходного C-объявления. |
| `arg2` | `double *` | Параметр исходного C-объявления. |
| `arg3` | `int` | Параметр исходного C-объявления. |

```c
extern int uv_decode ( double * , double * , int )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\uv_decode(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L619)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d060f56690b4b9b"></a>
## `uv_encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `double` | Параметр исходного C-объявления. |
| `arg2` | `double` | Параметр исходного C-объявления. |
| `arg3` | `int` | Параметр исходного C-объявления. |

```c
extern int uv_encode ( double , double , int )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\tiff\libtiff\uv_encode(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tiffio.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L631)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
