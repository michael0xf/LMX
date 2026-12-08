# knowledge_extra:libdmtx — справка по методам

Закреплённая версия исходников: `0.7.9 snapshot`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_b9ab17455496c1f0"></a>
## `dmtxByteListBuild`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `storage` | `@DmtxByte` | Память байтов, используемая списком. † |
| `capacity` | `int` | Максимальное количество байтовых элементов в памяти списка. † |

**Тип результата LMX:** `DmtxByteList`.

```c
extern DmtxByteList dmtxByteListBuild ( DmtxByte * storage , int capacity )
```

dmtxbytelist.c

**Нативный результат:** `DmtxByteList`.

**Форма вызова [`dmtxByteListBuild`](../image.lm2#L522):**

```lm2
image\barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxbytelist.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-21)

Источник: [dmtx.h:647](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L647) · [dmtx.h:648](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648) · [dmtx.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L648)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListBuild](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)


<a id="method-capi_3e15c70ff2d76e68"></a>
## `dmtxByteListClear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@DmtxByteList` | Структура списка байтов с памятью, текущей длиной и вместимостью. † |

```c
extern void dmtxByteListClear ( DmtxByteList * list )
```

**Нативный результат:** `void`.

**Форма вызова [`dmtxByteListClear`](../image.lm2#L1142):**

```lm2
image\barcode\libdmtx\dmtxByteListClear(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxbytelist.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-56)

Источник: [dmtx.h:650](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650) · [dmtx.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L650)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListClear](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650)


<a id="method-capi_1ed4ffd5c707fce5"></a>
## `dmtxByteListCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@DmtxByteList` | Целевое хранилище результата операции. † |
| `src` | `@const_DmtxByteList` | Исходные данные операции. † |
| `passFail` | `@DmtxPassFail` | Место возврата признака успешного выполнения операции со списком байтов. † |

```c
extern void dmtxByteListCopy ( DmtxByteList * dst , const DmtxByteList * src , DmtxPassFail * passFail )
```

**Нативный результат:** `void`.

**Форма вызова [`dmtxByteListCopy`](../image.lm2#L509):**

```lm2
image\barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxbytelist.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-77)

Источник: [dmtx.h:652](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652) · [dmtx.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L652)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListCopy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652)


<a id="method-capi_be0ed761f58da80f"></a>
## `dmtxByteListHasCapacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@DmtxByteList` | Структура списка байтов с памятью, текущей длиной и вместимостью. † |

**Тип результата LMX:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxByteListHasCapacity ( DmtxByteList * list )
```

**Нативный результат:** `DmtxBoolean`.

**Форма вызова [`dmtxByteListHasCapacity`](../image.lm2#L1134):**

```lm2
image\barcode\libdmtx\dmtxByteListHasCapacity(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxbytelist.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-67)

Источник: [dmtx.h:651](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651) · [dmtx.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L651)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListHasCapacity](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651)


<a id="method-capi_3e7ebe8bdf05fd6e"></a>
## `dmtxByteListInit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@DmtxByteList` | Структура списка байтов с памятью, текущей длиной и вместимостью. † |
| `length` | `int` | Начальное количество активных байтовых элементов. † |
| `value` | `DmtxByte` | Значение байта для добавления в список или его инициализации. † |
| `passFail` | `@DmtxPassFail` | Место возврата признака успешного выполнения операции со списком байтов. † |

```c
extern void dmtxByteListInit ( DmtxByteList * list , int length , DmtxByte value , DmtxPassFail * passFail )
```

**Нативный результат:** `void`.

**Форма вызова [`dmtxByteListInit`](../image.lm2#L473):**

```lm2
image\barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxbytelist.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-37)

Источник: [dmtx.h:649](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649) · [dmtx.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L649)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListInit](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649)


<a id="method-capi_a6566c49f31763b6"></a>
## `dmtxByteListPop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@DmtxByteList` | Структура списка байтов с памятью, текущей длиной и вместимостью. † |
| `passFail` | `@DmtxPassFail` | Место возврата признака успешного выполнения операции со списком байтов. † |

**Тип результата LMX:** `DmtxByte`.

```c
extern DmtxByte dmtxByteListPop ( DmtxByteList * list , DmtxPassFail * passFail )
```

**Нативный результат:** `DmtxByte`.

**Форма вызова [`dmtxByteListPop`](../image.lm2#L485):**

```lm2
image\barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxbytelist.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-119)

Источник: [dmtx.h:654](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654) · [dmtx.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L654)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListPop](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654)


<a id="method-capi_ae9ccc1d5c893b30"></a>
## `dmtxByteListPrint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@DmtxByteList` | Структура списка байтов с памятью, текущей длиной и вместимостью. † |
| `prefix` | `@char` | Текстовый префикс для печати списка байтов. † |

```c
extern void dmtxByteListPrint ( DmtxByteList * list , char * prefix )
```

**Нативный результат:** `void`.

**Форма вызова [`dmtxByteListPrint`](../image.lm2#L496):**

```lm2
image\barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxbytelist.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-131)

Источник: [dmtx.h:655](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655) · [dmtx.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L655)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListPrint](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655)


<a id="method-capi_92b20e13cda773b7"></a>
## `dmtxByteListPush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@DmtxByteList` | Структура списка байтов с памятью, текущей длиной и вместимостью. † |
| `value` | `DmtxByte` | Значение байта для добавления в список или его инициализации. † |
| `passFail` | `@DmtxPassFail` | Место возврата признака успешного выполнения операции со списком байтов. † |

```c
extern void dmtxByteListPush ( DmtxByteList * list , DmtxByte value , DmtxPassFail * passFail )
```

**Нативный результат:** `void`.

**Форма вызова [`dmtxByteListPush`](../image.lm2#L458):**

```lm2
image\barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxbytelist.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-101)

Источник: [dmtx.h:653](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653) · [dmtx.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListPush](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653)


<a id="method-capi_a7225e271e8875c8"></a>
## `dmtxDecodeCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | Описание изображения: буфер пикселей, размеры и упаковка. † |
| `scale` | `int` | Коэффициент масштаба изображения, используемый сканером областей. † |

**Тип результата LMX:** `@DmtxDecode`.

```c
extern DmtxDecode * dmtxDecodeCreate ( DmtxImage * img , int scale )
```

dmtxdecode.c

Инициализировать структуру декодирования со значениями по умолчанию

**Результат:** Инициализированная структура DmtxDecode

**Форма вызова [`dmtxDecodeCreate`](../image.lm2#L809):**

```lm2
image\barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-28)

Источник: [dmtxdecode.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L19) · [dmtx.h:570](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L570) · [dmtx.h:571](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L571) · [dmtx.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L571)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L571)


<a id="method-capi_237c9a7a3cd8cfe4"></a>
## `dmtxDecodeCreateDiagnostic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Output parameter. |
| `totalBytes` | `@int` | Output parameter. |
| `headerBytes` | `@int` | Место возврата длины заголовка диагностического изображения PNM в байтах. † |
| `style` | `int` | Зарезервированный параметр стиля диагностики; сохранённая реализация заменяет его фиксированным стилем. † |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * dmtxDecodeCreateDiagnostic ( DmtxDecode * dec , int * totalBytes , int * headerBytes , int style )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`dmtxDecodeCreateDiagnostic`](../image.lm2#L704):**

```lm2
image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-492)

Источник: [dmtx.h:580](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580) · [dmtx.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L580)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeCreateDiagnostic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580)


<a id="method-capi_d1c1dbd849b3b6ff"></a>
## `dmtxDecodeDestroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@@DmtxDecode` | Адрес дескриптора декодировщика для уничтожения и обнуления. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxDecodeDestroy ( DmtxDecode * * dec )
```

Деинициализация структуры декодирования

**Результат:** void

**Форма вызова [`dmtxDecodeDestroy`](../image.lm2#L1203):**

```lm2
image\barcode\libdmtx\dmtxDecodeDestroy(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-73)

Источник: [dmtxdecode.c:67](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L67) · [dmtx.h:572](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572) · [dmtx.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L572)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)


<a id="method-capi_34ad71dea0863802"></a>
## `dmtxDecodeGetCache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `x` | `int` | Координата пикселя по оси x. † |
| `y` | `int` | Координата пикселя по оси y. † |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * dmtxDecodeGetCache ( DmtxDecode * dec , int x , int y )
```

Возвращает ххх

**Результат:** Масштабированное offset пикселей

**Форма вызова [`dmtxDecodeGetCache`](../image.lm2#L582):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-205)

Источник: [dmtxdecode.c:197](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L197) · [dmtx.h:575](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575) · [dmtx.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L575)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeGetCache](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)


<a id="method-capi_68c8e11bf2195c81"></a>
## `dmtxDecodeGetPixelValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `x` | `int` | Координата пикселя по оси x. † |
| `y` | `int` | Координата пикселя по оси y. † |
| `channel` | `int` | Output parameter. |
| `value` | `@int` | Место возврата значения выбранного канала пикселя. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxDecodeGetPixelValue ( DmtxDecode * dec , int x , int y , int channel , int * value )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxDecodeGetPixelValue`](../image.lm2#L600):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-228)

Источник: [dmtx.h:576](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576) · [dmtx.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L576)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeGetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576)


<a id="method-capi_13f85e5700306751"></a>
## `dmtxDecodeGetProp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxDecodeGetProp ( DmtxDecode * dec , int prop )
```

Получить свойство поведения декодирования

**Результат:** ценность

**Форма вызова [`dmtxDecodeGetProp`](../image.lm2#L536):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-159)

Источник: [dmtxdecode.c:152](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L152) · [dmtx.h:574](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574) · [dmtx.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L574)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)


<a id="method-capi_eda68b000bd64755"></a>
## `dmtxDecodeMatrixRegion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `reg` | `@DmtxRegion` | Обнаруженная область Data Matrix и её геометрические преобразования. † |
| `fix` | `int` | Параметр коррекции ошибок, передаваемый декодеру Рида–Соломона; сохранённая реализация не проверяет его значение. † |

**Тип результата LMX:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxDecodeMatrixRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )
```

Преобразование подходящей области Data Matrix в декодированное сообщение.

**Результат:** Раскодированное сообщение

**Форма вызова [`dmtxDecodeMatrixRegion`](../image.lm2#L648):**

```lm2
image\barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-331)

Источник: [dmtxdecode.c:323](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L323) · [dmtx.h:577](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577) · [dmtx.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L577)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeMatrixRegion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)


<a id="method-capi_1773d0f0bb1828b5"></a>
## `dmtxDecodeMosaicRegion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `reg` | `@DmtxRegion` | Обнаруженная область Data Matrix и её геометрические преобразования. † |
| `fix` | `int` | Параметр коррекции ошибок, передаваемый декодеру Рида–Соломона; сохранённая реализация не проверяет его значение. † |

**Тип результата LMX:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxDecodeMosaicRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )
```

Преобразование подходящей области мозаики данных в декодированное сообщение.

**Результат:** Раскодированное сообщение

**Форма вызова [`dmtxDecodeMosaicRegion`](../image.lm2#L657):**

```lm2
image\barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-428)

Источник: [dmtxdecode.c:420](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L420) · [dmtx.h:579](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579) · [dmtx.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L579)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeMosaicRegion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)


<a id="method-capi_50075891edf00b90"></a>
## `dmtxDecodePopulatedArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sizeIdx` | `int` | Индекс размера символа Data Matrix в таблице символов библиотеки. † |
| `msg` | `@DmtxMessage` | Структура сообщения, заполненный массив модулей которой декодируется в кодовые слова данных. † |
| `fix` | `int` | Параметр коррекции ошибок, передаваемый декодеру Рида–Соломона; сохранённая реализация не проверяет его значение. † |

**Тип результата LMX:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxDecodePopulatedArray ( int sizeIdx , DmtxMessage * msg , int fix )
```

Удалена часть function dmtxDecodeMatrixRegion для анализа собственного array.

**Результат:** Декодированное сообщение (pointer msg) или NULL в случае сбоя.

Примечание. Вам следует повторно воздействовать на сообщение с результатом этого вызова, поскольку результат NULL означает, что сообщение освобождается и больше не должно использоваться.
пример: сообщение = dmtxDecodePopulatedArray (sizeidx, сообщение, исправление);

**Форма вызова [`dmtxDecodePopulatedArray`](../image.lm2#L445):**

```lm2
image\barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-382)

Источник: [dmtxdecode.c:371](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L371) · [dmtx.h:578](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578) · [dmtx.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L578)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodePopulatedArray](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)


<a id="method-capi_4f66f7892ad1395e"></a>
## `dmtxDecodeSetProp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |
| `value` | `int` | Новое значение выбранного свойства кодировщика, декодировщика или изображения. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxDecodeSetProp ( DmtxDecode * dec , int prop , int value )
```

Установить свойство поведения декодирования

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxDecodeSetProp`](../image.lm2#L552):**

```lm2
image\barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxdecode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-96)

Источник: [dmtxdecode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L88) · [dmtx.h:573](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573) · [dmtx.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L573)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)


<a id="method-capi_61cb6c7fffd4bddf"></a>
## `dmtxDistanceAlongRay2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@const_DmtxRay2` | Луч, задающий опорную прямую и направление. † |
| `q` | `@const_DmtxVector2` | Точка, для которой измеряется расстояние вдоль луча или до него. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxDistanceAlongRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxDistanceAlongRay2`](../image.lm2#L1060):**

```lm2
image\barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-161)

Источник: [dmtx.h:620](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620) · [dmtx.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L620)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDistanceAlongRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620)


<a id="method-capi_9bf6be919f125d2d"></a>
## `dmtxDistanceFromRay2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@const_DmtxRay2` | Луч, задающий опорную прямую и направление. † |
| `q` | `@const_DmtxVector2` | Точка, для которой измеряется расстояние вдоль луча или до него. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxDistanceFromRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxDistanceFromRay2`](../image.lm2#L1066):**

```lm2
image\barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-146)

Источник: [dmtx.h:619](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619) · [dmtx.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L619)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDistanceFromRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619)


<a id="method-capi_45263ec6cfa2e18e"></a>
## `dmtxEncodeCreate`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@DmtxEncode`.

```c
extern DmtxEncode * dmtxEncodeCreate ( void )
```

dmtxencode.c

Инициализировать структуру кодирования со значениями по умолчанию

**Результат:** Инициализированная структура DmtxEncode

**Форма вызова [`dmtxEncodeCreate`](../image.lm2#L1112):**

```lm2
image\barcode\libdmtx\dmtxEncodeCreate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [dmtxencode.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-29)

Источник: [dmtxencode.c:24](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L24) · [dmtx.h:558](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L558) · [dmtx.h:559](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L559)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L559)


<a id="method-capi_15a8f4fbedf8fb5c"></a>
## `dmtxEncodeDataMatrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@DmtxEncode` | Состояние кодировщика Data Matrix и параметры кодирования. † |
| `n` | `int` | Количество исходных байтов для кодирования. † |
| `s` | `@uchar` | Исходная строка байтов для кодирования в символ Data Matrix. † |
| `bReaderProgramming` | `DmtxBoolean` | Признак использования режима программирования считывателя в закодированном содержимом. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeDataMatrix ( DmtxEncode * enc , int n , unsigned char * s , DmtxBoolean bReaderProgramming )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxEncodeDataMatrix`](../image.lm2#L766):**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:564](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564) · [dmtx.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L564)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeDataMatrix](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564)


<a id="method-capi_01b5a759f523a2c6"></a>
## `dmtxEncodeDataMosaic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@DmtxEncode` | Состояние кодировщика Data Matrix и параметры кодирования. † |
| `n` | `int` | Количество исходных байтов для кодирования. † |
| `s` | `@uchar` | Исходная строка байтов для кодирования в символ Data Matrix. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeDataMosaic ( DmtxEncode * enc , int n , unsigned char * s )
```

Преобразование сообщения в изображение мозаики данных

1) подсчитайте, сколько кодовых слов потребуется для кодирования всего этого 2) возьмите максимальное количество N количества кодовых слов, разделенное на 3
3) , используя минимальный размер символа, который может вместить N кодовых слов:
4) создайте несколько штрих-кодов с итерациями увеличения количества входных кодовых слов, пока не зайдете слишком далеко. 5) если кодовые слова остаются после заполнения штрих-кодов R, G и B, вернитесь к 3 и попробуйте использовать следующий больший размер 6) возьмите 3 разные созданные вами изображения и запишите новый штрих-код

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxEncodeDataMosaic`](../image.lm2#L750):**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxencode.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-282)

Источник: [dmtxencode.c:263](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L263) · [dmtx.h:568](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568) · [dmtx.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L568)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeDataMosaic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)


<a id="method-capi_4aa440bacc989740"></a>
## `dmtxEncodeDestroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@@DmtxEncode` | Адрес дескриптора кодировщика для уничтожения и обнуления. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeDestroy ( DmtxEncode * * enc )
```

Деинициализация структуры кодирования

**Результат:** void

**Форма вызова [`dmtxEncodeDestroy`](../image.lm2#L1215):**

```lm2
image\barcode\libdmtx\dmtxEncodeDestroy(input_enc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxencode.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-67)

Источник: [dmtxencode.c:61](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L61) · [dmtx.h:560](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560) · [dmtx.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L560)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)


<a id="method-capi_95e595b61076b3d5"></a>
## `dmtxEncodeGetProp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@DmtxEncode` | Состояние кодировщика Data Matrix и параметры кодирования. † |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxEncodeGetProp ( DmtxEncode * enc , int prop )
```

Получить свойство поведения кодирования

**Результат:** ценность

**Форма вызова [`dmtxEncodeGetProp`](../image.lm2#L718):**

```lm2
image\barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxencode.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-144)

Источник: [dmtxencode.c:137](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L137) · [dmtx.h:562](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562) · [dmtx.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L562)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)


<a id="method-capi_488b76f6bd9ac52d"></a>
## `dmtxEncodeSetProp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@DmtxEncode` | Состояние кодировщика Data Matrix и параметры кодирования. † |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |
| `value` | `int` | Новое значение выбранного свойства кодировщика, декодировщика или изображения. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeSetProp ( DmtxEncode * enc , int prop , int value )
```

Установить свойство поведения кодирования

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxEncodeSetProp`](../image.lm2#L734):**

```lm2
image\barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxencode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-96)

Источник: [dmtxencode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L88) · [dmtx.h:561](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561) · [dmtx.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L561)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)


<a id="method-capi_1ae0e69ff7a5d2c0"></a>
## `dmtxGetBlockDataSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sizeIdx` | `int` | Индекс размера в таблице символов. † |
| `blockIdx` | `int` | Индекс перемежаемого блока данных внутри символа. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxGetBlockDataSize ( int sizeIdx , int blockIdx )
```

Получить размер данных для определенного размера символа и номера блока

**Результат:** Значение атрибута

**Форма вызова [`dmtxGetBlockDataSize`](../image.lm2#L294):**

```lm2
image\barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxsymbol.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-148)

Источник: [dmtxsymbol.c:141](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L141) · [dmtx.h:644](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644) · [dmtx.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L644)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxGetBlockDataSize](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)


<a id="method-capi_331e3a548b20198f"></a>
## `dmtxGetSymbolAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attribute` | `int` | Запрашиваемое свойство таблицы символов. † |
| `sizeIdx` | `int` | Индекс размера в таблице символов. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxGetSymbolAttribute ( int attribute , int sizeIdx )
```

Получить свойство на основе размера символа

**Результат:** Значение атрибута

**Форма вызова [`dmtxGetSymbolAttribute`](../image.lm2#L268):**

```lm2
image\barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxsymbol.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-47)

Источник: [dmtxsymbol.c:40](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L40) · [dmtx.h:643](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643) · [dmtx.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L643)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxGetSymbolAttribute](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)


<a id="method-capi_42365e4ea50f203a"></a>
## `dmtxHasReaderProgramming`

### Аргументы

Без аргументов.

**Тип результата LMX:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxHasReaderProgramming ( void )
```

**Нативный результат:** `DmtxBoolean`.

**Форма вызова [`dmtxHasReaderProgramming`](../image.lm2#L1093):**

```lm2
image\barcode\libdmtx\dmtxHasReaderProgramming()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [dmtx.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-95)

Источник: [dmtx.h:658](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxHasReaderProgramming](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)


<a id="method-capi_c4f56e7c95ae3a32"></a>
## `dmtxImageContainsFloat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | Описание изображения: буфер пикселей, размеры и упаковка. † |
| `x` | `double` | координировать |
| `y` | `double` | координировать |

**Тип результата LMX:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxImageContainsFloat ( DmtxImage * img , double x , double y )
```

Проверьте, содержит ли изображение координату, выраженную в числах с плавающей запятой.

**Результат:** DmtxTrue | DmtxFalse

**Форма вызова [`dmtxImageContainsFloat`](../image.lm2#L782):**

```lm2
image\barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-387)

Источник: [dmtximage.c:379](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L379) · [dmtx.h:606](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606) · [dmtx.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L606)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageContainsFloat](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)


<a id="method-capi_d4821525b82c4228"></a>
## `dmtxImageContainsInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | Описание изображения: буфер пикселей, размеры и упаковка. † |
| `margin` | `int` | ширина |
| `x` | `int` | координировать |
| `y` | `int` | координировать |

**Тип результата LMX:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxImageContainsInt ( DmtxImage * img , int margin , int x , int y )
```

Проверьте, содержит ли изображение координату, выраженную в integer.

**Результат:** DmtxTrue | DmtxFalse

**Форма вызова [`dmtxImageContainsInt`](../image.lm2#L871):**

```lm2
image\barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-368)

Источник: [dmtximage.c:359](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L359) · [dmtx.h:605](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605) · [dmtx.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L605)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageContainsInt](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)


<a id="method-capi_947bfe090bc035c0"></a>
## `dmtxImageCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pxl` | `@uchar` | Память упакованных пикселей, оборачиваемая описанием изображения. † |
| `width` | `int` | Ширина изображения в пикселях. † |
| `height` | `int` | Высота изображения в пикселях. † |
| `pack` | `int` | Схема упаковки пикселей, выбранная значением DmtxPack. † |

**Тип результата LMX:** `@DmtxImage`.

```c
extern DmtxImage * dmtxImageCreate ( unsigned char * pxl , int width , int height , int pack )
```

dmtximage.c

XXX

**Результат:** XXX

**Форма вызова [`dmtxImageCreate`](../image.lm2#L1084):**

```lm2
image\barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-63)

Источник: [dmtximage.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L57) · [dmtx.h:596](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L596) · [dmtx.h:597](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L597) · [dmtx.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L597)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L597)


<a id="method-capi_b4b66f24e900201d"></a>
## `dmtxImageDestroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@@DmtxImage` | pointer на местоположение изображения |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageDestroy ( DmtxImage * * img )
```

Бесплатная memory изображений libdmtx

**Результат:** DmtxFail | DmtxPass

**Форма вызова [`dmtxImageDestroy`](../image.lm2#L1227):**

```lm2
image\barcode\libdmtx\dmtxImageDestroy(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-151)

Источник: [dmtximage.c:145](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L145) · [dmtx.h:598](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)


<a id="method-capi_a5d2a99909236144"></a>
## `dmtxImageGetByteOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | Описание изображения: буфер пикселей, размеры и упаковка. † |
| `x` | `int` | координировать |
| `y` | `int` | координировать |

**Тип результата LMX:** `int`.

```c
extern int dmtxImageGetByteOffset ( DmtxImage * img , int x , int y )
```

Возвращает offset пикселей для изображения

**Результат:** offset пикселей в byte

**Форма вызова [`dmtxImageGetByteOffset`](../image.lm2#L853):**

```lm2
image\barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-255)

Источник: [dmtximage.c:247](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L247) · [dmtx.h:602](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602) · [dmtx.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L602)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageGetByteOffset](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)


<a id="method-capi_d9b8083b7747732c"></a>
## `dmtxImageGetPixelValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | Описание изображения: буфер пикселей, размеры и упаковка. † |
| `x` | `int` | Координата пикселя по оси x. † |
| `y` | `int` | Координата пикселя по оси y. † |
| `channel` | `int` | Output parameter. |
| `value` | `@int` | Место возврата значения выбранного канала пикселя. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageGetPixelValue ( DmtxImage * img , int x , int y , int channel , int * value )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxImageGetPixelValue`](../image.lm2#L907):**

```lm2
image\barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-274)

Источник: [dmtx.h:603](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603) · [dmtx.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L603)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageGetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603)


<a id="method-capi_dbf5a3fce9eee00e"></a>
## `dmtxImageGetProp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | pointer на изображение |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxImageGetProp ( DmtxImage * img , int prop )
```

Получить ширину изображения

**Результат:** ширина изображения

**Форма вызова [`dmtxImageGetProp`](../image.lm2#L796):**

```lm2
image\barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-216)

Источник: [dmtximage.c:210](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L210) · [dmtx.h:601](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601) · [dmtx.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L601)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)


<a id="method-capi_9bc446ebcad97666"></a>
## `dmtxImageSetChannel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | Описание изображения: буфер пикселей, размеры и упаковка. † |
| `channelStart` | `int` | Смещение цветового канала в битах внутри упакованного пикселя. † |
| `bitsPerChannel` | `int` | Количество битов, занимаемых цветовым каналом. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageSetChannel ( DmtxImage * img , int channelStart , int bitsPerChannel )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxImageSetChannel`](../image.lm2#L823):**

```lm2
image\barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-168)

Источник: [dmtx.h:599](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599) · [dmtx.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L599)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageSetChannel](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599)


<a id="method-capi_f573d7f515c0e254"></a>
## `dmtxImageSetPixelValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | Описание изображения: буфер пикселей, размеры и упаковка. † |
| `x` | `int` | Координата пикселя по оси x. † |
| `y` | `int` | Координата пикселя по оси y. † |
| `channel` | `int` | Индекс изменяемого канала пикселя. † |
| `value` | `int` | Новое значение выбранного канала пикселя. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageSetPixelValue ( DmtxImage * img , int x , int y , int channel , int value )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxImageSetPixelValue`](../image.lm2#L889):**

```lm2
image\barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-319)

Источник: [dmtx.h:604](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604) · [dmtx.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L604)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageSetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604)


<a id="method-capi_4ca0dafc5897e3fe"></a>
## `dmtxImageSetProp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | pointer на изображение |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |
| `value` | `int` | Новое значение выбранного свойства кодировщика, декодировщика или изображения. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageSetProp ( DmtxImage * img , int prop , int value )
```

Установить свойство изображения

**Результат:** ширина изображения

**Форма вызова [`dmtxImageSetProp`](../image.lm2#L838):**

```lm2
image\barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtximage.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-190)

Источник: [dmtximage.c:184](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L184) · [dmtx.h:600](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600) · [dmtx.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L600)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)


<a id="method-capi_c03cec2705390606"></a>
## `dmtxMatrix3Copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m0` | `DmtxMatrix3` | Копировать цель |
| `m1` | `DmtxMatrix3` | Копировать источник |

```c
extern void dmtxMatrix3Copy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

dmtxmatrix3.c

Копировать содержимое матрицы

**Результат:** void

**Форма вызова [`dmtxMatrix3Copy`](../image.lm2#L112):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-24)

Источник: [dmtxmatrix3.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L17) · [dmtx.h:624](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L624) · [dmtx.h:625](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L625)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Copy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L625)


<a id="method-capi_63649bda649e8012"></a>
## `dmtxMatrix3Identity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |

```c
extern void dmtxMatrix3Identity ( DmtxMatrix3 m )
```

Сгенерируйте матрицу преобразования идентичности

**Результат:** void

| 1  0  0 |
m = | 0  1  0 |
| 0  0  1 |

Transform "m" (ничего не меняет)
|\ (0,1)  x----o +--+ \ (0,1)  x----o
|    |     |     \ |    |
|    |     |     / |    |
+----* +--+ / +----* (0,0)     (1,0)      |/     (0,0)     (1,0)

**Форма вызова [`dmtxMatrix3Identity`](../image.lm2#L145):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Identity(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-49)

Источник: [dmtxmatrix3.c:29](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L29) · [dmtx.h:626](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Identity](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)


<a id="method-capi_15ca52e08d9342b7"></a>
## `dmtxMatrix3LineSkewSide`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Целевая матрица проективного преобразования перекоса линии. † |
| `b0` | `double` | Первый масштаб границы для построения проективного преобразования перекоса линии. † |
| `b1` | `double` | Второй масштаб границы для построения проективного преобразования перекоса линии. † |
| `sz` | `double` | Опорный размер для нормировки проективного преобразования перекоса линии. † |

```c
extern void dmtxMatrix3LineSkewSide ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Создать преобразование перекоса боковой линии

**Результат:** void

**Форма вызова [`dmtxMatrix3LineSkewSide`](../image.lm2#L383):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-232)

Источник: [dmtxmatrix3.c:223](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L223) · [dmtx.h:633](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633) · [dmtx.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L633)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3LineSkewSide](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)


<a id="method-capi_f0facdc64d9636b2"></a>
## `dmtxMatrix3LineSkewSideInv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Целевая матрица проективного преобразования перекоса линии. † |
| `b0` | `double` | Первый масштаб границы для построения проективного преобразования перекоса линии. † |
| `b1` | `double` | Второй масштаб границы для построения проективного преобразования перекоса линии. † |
| `sz` | `double` | Опорный размер для нормировки проективного преобразования перекоса линии. † |

```c
extern void dmtxMatrix3LineSkewSideInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Создать преобразование перекоса боковой линии (обратное)

**Результат:** void

**Форма вызова [`dmtxMatrix3LineSkewSideInv`](../image.lm2#L393):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-251)

Источник: [dmtxmatrix3.c:242](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L242) · [dmtx.h:634](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634) · [dmtx.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3LineSkewSideInv](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)


<a id="method-capi_d513c255d4a820c9"></a>
## `dmtxMatrix3LineSkewTop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Целевая матрица проективного преобразования перекоса линии. † |
| `b0` | `double` | Первый масштаб границы для построения проективного преобразования перекоса линии. † |
| `b1` | `double` | Второй масштаб границы для построения проективного преобразования перекоса линии. † |
| `sz` | `double` | Опорный размер для нормировки проективного преобразования перекоса линии. † |

```c
extern void dmtxMatrix3LineSkewTop ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Создать преобразование перекоса верхней линии

**Результат:** void

| b1/b0 0 (b1-b0)/(sz*b0) |
м = |   0 sz/b0 0        |
|   0      0           1        |

(sz,b1) o /|    Преобразование "m"
/ |
/  |        +--+
/   |        |  |
(0,b0) x |        |  |
|    |      +-+ +-+ (0,sz) +----+ \ / (0,sz) x----o
|    |        \ / |    |
|    |         \/ |    |
+----+ +----+ (0,0)    (sz,0)                (0,0)    (sz,0)

**Форма вызова [`dmtxMatrix3LineSkewTop`](../image.lm2#L405):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-194)

Источник: [dmtxmatrix3.c:167](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L167) · [dmtx.h:631](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631) · [dmtx.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L631)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3LineSkewTop](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)


<a id="method-capi_dfe68026b2ed4295"></a>
## `dmtxMatrix3LineSkewTopInv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Целевая матрица проективного преобразования перекоса линии. † |
| `b0` | `double` | Первый масштаб границы для построения проективного преобразования перекоса линии. † |
| `b1` | `double` | Второй масштаб границы для построения проективного преобразования перекоса линии. † |
| `sz` | `double` | Опорный размер для нормировки проективного преобразования перекоса линии. † |

```c
extern void dmtxMatrix3LineSkewTopInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Создать преобразование перекоса верхней строки (обратное)

**Результат:** void

**Форма вызова [`dmtxMatrix3LineSkewTopInv`](../image.lm2#L415):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-213)

Источник: [dmtxmatrix3.c:204](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L204) · [dmtx.h:632](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632) · [dmtx.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L632)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3LineSkewTopInv](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)


<a id="method-capi_3af9503dcb229e93"></a>
## `dmtxMatrix3Multiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mOut` | `DmtxMatrix3` | Целевая матрица для произведения матриц. † |
| `m0` | `DmtxMatrix3` | Первый матричный операнд; вариант на месте также сохраняет сюда результат. † |
| `m1` | `DmtxMatrix3` | Второй матричный операнд. † |

```c
extern void dmtxMatrix3Multiply ( DmtxMatrix3 mOut , DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

Умножьте две матрицы, чтобы создать третью

**Результат:** void

**Форма вызова [`dmtxMatrix3Multiply`](../image.lm2#L134):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-269)

Источник: [dmtxmatrix3.c:261](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L261) · [dmtx.h:635](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635) · [dmtx.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L635)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Multiply](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)


<a id="method-capi_ee11bca1f4f5cc1b"></a>
## `dmtxMatrix3MultiplyBy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m0` | `DmtxMatrix3` | Первый матричный операнд; вариант на месте также сохраняет сюда результат. † |
| `m1` | `DmtxMatrix3` | Второй матричный операнд. † |

```c
extern void dmtxMatrix3MultiplyBy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

Умножьте две матрицы на месте

**Результат:** void

**Форма вызова [`dmtxMatrix3MultiplyBy`](../image.lm2#L120):**

```lm2
image\barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-292)

Источник: [dmtxmatrix3.c:285](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L285) · [dmtx.h:636](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636) · [dmtx.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L636)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3MultiplyBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)


<a id="method-capi_a127f70923637aac"></a>
## `dmtxMatrix3Print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Матрица для печати. † |

```c
extern void dmtxMatrix3Print ( DmtxMatrix3 m )
```

Распечатать содержимое матрицы в STDOUT

**Результат:** void

**Форма вызова [`dmtxMatrix3Print`](../image.lm2#L152):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Print(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-349)

Источник: [dmtxmatrix3.c:343](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L343) · [dmtx.h:639](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639) · [dmtx.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L639)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Print](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)


<a id="method-capi_75bcf077e25771d9"></a>
## `dmtxMatrix3Rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `angle` | `double` | Угол вращения в радианах. † |

```c
extern void dmtxMatrix3Rotate ( DmtxMatrix3 m , double angle )
```

Создать преобразование поворота

**Результат:** void

|  потому что(а) грех(а) 0 |
м = | -sin(a) cos(a) 0 |
|  0       0       1 |
o Преобразование "m" / ` ___ / ` (0,1)  x----o |/ \ x * (cos(a),sin(a))
|    |      '-- |       ` /
|    |        ___/ ` / a +----* `+ - - - - - - (0,0)     (1,0)                     (0,0)

**Форма вызова [`dmtxMatrix3Rotate`](../image.lm2#L321):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-105)

Источник: [dmtxmatrix3.c:85](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L85) · [dmtx.h:628](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628) · [dmtx.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L628)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Rotate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)


<a id="method-capi_43c2b81dd4cc312e"></a>
## `dmtxMatrix3Scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `sx` | `double` | Горизонтальный масштаб. † |
| `sy` | `double` | Вертикальный масштаб. † |

```c
extern void dmtxMatrix3Scale ( DmtxMatrix3 m , double sx , double sy )
```

Сгенерируйте матрицу преобразования масштаба

**Результат:** void

| сх 0  0 |
m = | 0 sy 0 |
| 0  0  1 |

Transform "m"
_____     (0,sy) x-------o (sx,sy) \ |             |       |
(0,1)  x----o / | (0,1)  +----+  |
|    |      /  /\| | | |
|    |      \ / |    |  |
+----* ` +----+--* (0,0)     (1,0)                (0,0)            (sx,0)

**Форма вызова [`dmtxMatrix3Scale`](../image.lm2#L351):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-141)

Источник: [dmtxmatrix3.c:119](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L119) · [dmtx.h:629](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629) · [dmtx.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L629)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Scale](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)


<a id="method-capi_68ed74521f21ea13"></a>
## `dmtxMatrix3Shear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `shx` | `double` | Коэффициент горизонтального сдвига. † |
| `shy` | `double` | Коэффициент вертикального сдвига. † |

```c
extern void dmtxMatrix3Shear ( DmtxMatrix3 m , double shx , double shy )
```

Сгенерируйте матрицу преобразования сдвига

**Результат:** void

| 0    застенчивый 0 |
м = | шх 0    0 |
| 0    0    1 |

**Форма вызова [`dmtxMatrix3Shear`](../image.lm2#L336):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-160)

Источник: [dmtxmatrix3.c:148](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L148) · [dmtx.h:630](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630) · [dmtx.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L630)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Shear](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)


<a id="method-capi_36d1c3c63166b090"></a>
## `dmtxMatrix3Translate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `tx` | `double` | Горизонтальное смещение. † |
| `ty` | `double` | Вертикальное смещение. † |

```c
extern void dmtxMatrix3Translate ( DmtxMatrix3 m , double tx , double ty )
```

Сгенерируйте матрицу преобразования перевода

**Результат:** void

| 1  0  0 |
m = | 0  1  0 |
| tx ty 1 |

Преобразование "m"
_____    (tx,1+ty) x----o (1+tx,1+ty) \ |               |    |
(0,1)  x----o / | (0,1)  +-|--+ |
|    |      /  /\| | +----* (1+tx,ty)
|    |      \ / |    |
+----* ` +----+ (0,0)     (1,0)                (0,0)     (1,0)

**Форма вызова [`dmtxMatrix3Translate`](../image.lm2#L366):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-78)

Источник: [dmtxmatrix3.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L57) · [dmtx.h:627](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627) · [dmtx.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L627)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Translate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)


<a id="method-capi_74bde690f89d3b5b"></a>
## `dmtxMatrix3VMultiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vOut` | `@DmtxVector2` | Вектор (выход) |
| `vIn` | `@DmtxVector2` | Вектор (вход) |
| `m` | `DmtxMatrix3` | Матрица, которую нужно умножить |

**Тип результата LMX:** `int`.

```c
extern int dmtxMatrix3VMultiply ( DmtxVector2 * vOut , DmtxVector2 * vIn , DmtxMatrix3 m )
```

Умножьте вектор и матрицу

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxMatrix3VMultiply`](../image.lm2#L966):**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-308)

Источник: [dmtxmatrix3.c:300](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L300) · [dmtx.h:637](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3VMultiply](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)


<a id="method-capi_f8603487c9610a5b"></a>
## `dmtxMatrix3VMultiplyBy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@DmtxVector2` | Вектор (вход и выход) |
| `m` | `DmtxMatrix3` | Матрица, которую нужно умножить |

**Тип результата LMX:** `int`.

```c
extern int dmtxMatrix3VMultiplyBy ( DmtxVector2 * v , DmtxMatrix3 m )
```

Умножьте вектор и матрицу на месте

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxMatrix3VMultiplyBy`](../image.lm2#L938):**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmatrix3.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-332)

Источник: [dmtxmatrix3.c:325](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L325) · [dmtx.h:638](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3VMultiplyBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)


<a id="method-capi_c93e7f2e99869a44"></a>
## `dmtxMessageCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sizeIdx` | `int` | Индекс размера символа Data Matrix в таблице символов библиотеки. † |
| `symbolFormat` | `int` | DmtxFormatMatrix \| DmtxFormatMosaic |

**Тип результата LMX:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxMessageCreate ( int sizeIdx , int symbolFormat )
```

dmtxmessage.c

Выделить memory для сообщения

**Результат:** Адрес выделенной memory

**Форма вызова [`dmtxMessageCreate`](../image.lm2#L307):**

```lm2
image\barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmessage.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-24)

Источник: [dmtxmessage.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L17) · [dmtx.h:592](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L592) · [dmtx.h:593](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L593) · [dmtx.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L593)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMessageCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L593)


<a id="method-capi_927a26ee470651e3"></a>
## `dmtxMessageDestroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msg` | `@@DmtxMessage` | Адрес дескриптора сообщения для уничтожения и обнуления. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxMessageDestroy ( DmtxMessage * * msg )
```

Свободная memory, ранее выделенная для сообщения

**Результат:** void

**Форма вызова [`dmtxMessageDestroy`](../image.lm2#L1239):**

```lm2
image\barcode\libdmtx\dmtxMessageDestroy(input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxmessage.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-81)

Источник: [dmtxmessage.c:75](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L75) · [dmtx.h:594](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594) · [dmtx.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L594)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMessageDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)


<a id="method-capi_9606d7e6aba6cb83"></a>
## `dmtxPointAlongRay2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `point` | `@DmtxVector2` | Место возврата точки, вычисленной на луче. † |
| `r` | `@const_DmtxRay2` | Луч, задающий опорную прямую и направление. † |
| `t` | `double` | Параметр расстояния, задающий положение точки вдоль луча. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxPointAlongRay2 ( DmtxVector2 * point , const DmtxRay2 * r , double t )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxPointAlongRay2`](../image.lm2#L980):**

```lm2
image\barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-200)

Источник: [dmtx.h:622](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622) · [dmtx.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L622)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxPointAlongRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622)


<a id="method-capi_d4a228293a0a310b"></a>
## `dmtxRay2Intersect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `point` | `@DmtxVector2` | Место возврата точки пересечения лучей. † |
| `p0` | `@const_DmtxRay2` | Первый луч для проверки пересечения. † |
| `p1` | `@const_DmtxRay2` | Второй луч для проверки пересечения. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRay2Intersect ( DmtxVector2 * point , const DmtxRay2 * p0 , const DmtxRay2 * p1 )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxRay2Intersect`](../image.lm2#L994):**

```lm2
image\barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-180)

Источник: [dmtx.h:621](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621) · [dmtx.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L621)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRay2Intersect](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621)


<a id="method-capi_d4855e518f2adc86"></a>
## `dmtxRegionCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reg` | `@DmtxRegion` | Существующая структура обнаруженной области, копируемая в новую область. † |

**Тип результата LMX:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionCreate ( DmtxRegion * reg )
```

dmtxregion.c

Создать копию существующей структуры региона

**Результат:** Инициализированная структура DmtxRegion

**Форма вызова [`dmtxRegionCreate`](../image.lm2#L1154):**

```lm2
image\barcode\libdmtx\dmtxRegionCreate(input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxregion.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-26)

Источник: [dmtxregion.c:20](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L20) · [dmtx.h:582](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L582) · [dmtx.h:583](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L583) · [dmtx.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L583)


<a id="method-capi_447baded7695bb22"></a>
## `dmtxRegionDestroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reg` | `@@DmtxRegion` | Адрес дескриптора области для уничтожения и обнуления. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRegionDestroy ( DmtxRegion * * reg )
```

Уничтожить структуру региона

**Результат:** void

**Форма вызова [`dmtxRegionDestroy`](../image.lm2#L1251):**

```lm2
image\barcode\libdmtx\dmtxRegionDestroy(input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxregion.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-45)

Источник: [dmtxregion.c:39](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L39) · [dmtx.h:584](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584) · [dmtx.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L584)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)


<a id="method-capi_ef01c140b85f1eb8"></a>
## `dmtxRegionFindNext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | pointer на информационную структуру DmtxDecode |
| `timeout` | `@DmtxTime` | pointer на время timeout (NULL, если нет) |

**Тип результата LMX:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionFindNext ( DmtxDecode * dec , DmtxTime * timeout )
```

Найти следующий регион штрих-кода

**Результат:** Обнаруженный регион (если найден)

**Форма вызова [`dmtxRegionFindNext`](../image.lm2#L688):**

```lm2
image\barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxregion.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-64)

Источник: [dmtxregion.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L57) · [dmtx.h:585](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionFindNext](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)


<a id="method-capi_259cd10453e5291b"></a>
## `dmtxRegionFindNextDeterministic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | pointer на информационную структуру DmtxDecode |
| `constraint` | `@DmtxScanConstraint` | pointer на ограничение (NULL, если ограничений нет). Ограничение — это structure ввода/вывода. Лимиты будут рассматриваться самостоятельно. Установите значение ноль/ноль, чтобы указать отсутствие ограничений. Фактическое время выполнения и итерации, а также причина завершения будут заполнены при возврате, если ограничение не равно нулю. |

**Тип результата LMX:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionFindNextDeterministic ( DmtxDecode * dec , DmtxScanConstraint * constraint )
```

Найти следующий регион штрих-кода

**Результат:** Обнаруженный регион (если найден)

**Форма вызова [`dmtxRegionFindNextDeterministic`](../image.lm2#L674):**

```lm2
image\barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxregion.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-94)

Источник: [dmtxregion.c:81](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L81) · [dmtx.h:586](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionFindNextDeterministic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)


<a id="method-capi_a9b465d6566b0973"></a>
## `dmtxRegionScanPixel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | pointer на информационную структуру DmtxDecode |
| `x` | `int` | Координата пикселя по оси x. † |
| `y` | `int` | Координата пикселя по оси y. † |

**Тип результата LMX:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionScanPixel ( DmtxDecode * dec , int x , int y )
```

Сканируйте отдельный пиксель на наличие края штрих-кода

**Результат:** Обнаруженный регион (если есть)

**Форма вызова [`dmtxRegionScanPixel`](../image.lm2#L567):**

```lm2
image\barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxregion.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-147)

Источник: [dmtxregion.c:140](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L140) · [dmtx.h:587](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587) · [dmtx.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L587)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionScanPixel](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)


<a id="method-capi_a703e3047da0d579"></a>
## `dmtxRegionUpdateCorners`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `reg` | `@DmtxRegion` | Обнаруженная область Data Matrix и её геометрические преобразования. † |
| `p00` | `DmtxVector2` | Угол 00 обнаруженного четырёхугольника. † |
| `p10` | `DmtxVector2` | Угол 10 обнаруженного четырёхугольника. † |
| `p11` | `DmtxVector2` | Угол 11 обнаруженного четырёхугольника. † |
| `p01` | `DmtxVector2` | Угол 01 обнаруженного четырёхугольника. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRegionUpdateCorners ( DmtxDecode * dec , DmtxRegion * reg , DmtxVector2 p00 , DmtxVector2 p10 , DmtxVector2 p11 , DmtxVector2 p01 )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxRegionUpdateCorners`](../image.lm2#L632):**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxregion.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-427)

Источник: [dmtx.h:588](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588) · [dmtx.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L588)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionUpdateCorners](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588)


<a id="method-capi_e00a28cafb3bb6ef"></a>
## `dmtxRegionUpdateXfrms`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `reg` | `@DmtxRegion` | Обнаруженная область Data Matrix и её геометрические преобразования. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRegionUpdateXfrms ( DmtxDecode * dec , DmtxRegion * reg )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxRegionUpdateXfrms`](../image.lm2#L612):**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxregion.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-530)

Источник: [dmtx.h:590](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590) · [dmtx.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L590)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionUpdateXfrms](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590)


<a id="method-capi_c04bec1efa55465d"></a>
## `dmtxSymbolModuleStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mapping` | `@DmtxMessage` | Данные карты модулей символа. † |
| `sizeIdx` | `int` | Индекс размера в таблице символов. † |
| `row` | `int` | Индекс строки модуля символа. † |
| `col` | `int` | Индекс столбца модуля символа. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxSymbolModuleStatus ( DmtxMessage * mapping , int sizeIdx , int row , int col )
```

dmtxsymbol.c

получает строку символа и столбец и возвращает статус. DmtxModuleOn / !DmtxModuleOn (DmtxModuleOff) DmtxModuleAssigned DmtxModuleVisited DmtxModuleData / !DmtxModuleData (DmtxModuleAlignment) строка и столбец выражаются в координатах символа, поэтому (0,0)  — пересечение "L"

**Нативный результат:** `int`.

**Форма вызова [`dmtxSymbolModuleStatus`](../image.lm2#L924):**

```lm2
image\barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxplacemod.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=ru#line-26)

Источник: [dmtxplacemod.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxplacemod.c#L17) · [dmtx.h:641](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L641) · [dmtx.h:642](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L642) · [dmtx.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L642)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxSymbolModuleStatus](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L642)


<a id="method-capi_47222952ff8675e3"></a>
## `dmtxTimeAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `DmtxTime` | Исходное значение времени. † |
| `msec` | `long` | Прибавляемый интервал времени в миллисекундах. † |

**Тип результата LMX:** `DmtxTime`.

```c
extern DmtxTime dmtxTimeAdd ( DmtxTime t , long msec )
```

Добавьте миллисекунды ко времени t

**Результат:** Скорректированное время

**Форма вызова [`dmtxTimeAdd`](../image.lm2#L429):**

```lm2
image\barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxtime.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-109)

Источник: [dmtxtime.c:102](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L102) · [dmtx.h:555](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555) · [dmtx.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L555)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxTimeAdd](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)


<a id="method-capi_349fde8f40c73756"></a>
## `dmtxTimeExceeded`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `timeout` | `DmtxTime` | Предельный момент времени для сравнения с текущим временем. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxTimeExceeded ( DmtxTime timeout )
```

Определить, превышен ли полученный timeout

**Результат:** 1 (правда) | 0 (ложь)

**Форма вызова [`dmtxTimeExceeded`](../image.lm2#L214):**

```lm2
image\barcode\libdmtx\dmtxTimeExceeded(input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxtime.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-138)

Источник: [dmtxtime.c:132](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L132) · [dmtx.h:556](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556) · [dmtx.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L556)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxTimeExceeded](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)


<a id="method-capi_df5e28a86cfddacc"></a>
## `dmtxTimeNow`

### Аргументы

Без аргументов.

**Тип результата LMX:** `DmtxTime`.

```c
extern DmtxTime dmtxTimeNow ( void )
```

dmtxtime.c

**Нативный результат:** `DmtxTime`.

**Форма вызова [`dmtxTimeNow`](../image.lm2#L1102):**

```lm2
image\barcode\libdmtx\dmtxTimeNow()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [dmtxtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-30) · [dmtxtime.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-56) · [dmtxtime.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-85)

Источник: [dmtx.h:553](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L553) · [dmtx.h:554](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxTimeNow](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)


<a id="method-capi_452f2bfc5acdc409"></a>
## `dmtxVector2Add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vOut` | `@DmtxVector2` | Целевой вектор для результата операции. † |
| `v1` | `@const_DmtxVector2` | Первый вектор-слагаемое. † |
| `v2` | `@const_DmtxVector2` | Второй вектор-слагаемое. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Add ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2Add`](../image.lm2#L1041):**

```lm2
image\barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-35)

Источник: [dmtx.h:610](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610) · [dmtx.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L610)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Add](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610)


<a id="method-capi_91c7ef2a7ef6cfcf"></a>
## `dmtxVector2AddTo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v1` | `@DmtxVector2` | Первый вектор-слагаемое. † |
| `v2` | `@const_DmtxVector2` | Второй вектор-слагаемое. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2AddTo ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

dmtxvector2.c

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2AddTo`](../image.lm2#L1007):**

```lm2
image\barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-22)

Источник: [dmtx.h:608](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L608) · [dmtx.h:609](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609) · [dmtx.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L609)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2AddTo](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)


<a id="method-capi_c7c79190f6c24956"></a>
## `dmtxVector2Cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v1` | `@const_DmtxVector2` | Первый вектор плоского векторного произведения. † |
| `v2` | `@const_DmtxVector2` | Второй вектор плоского векторного произведения. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxVector2Cross ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxVector2Cross`](../image.lm2#L1176):**

```lm2
image\barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-97)

Источник: [dmtx.h:615](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615) · [dmtx.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L615)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Cross](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615)


<a id="method-capi_0bf5c967c78049b2"></a>
## `dmtxVector2Dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v1` | `@const_DmtxVector2` | Первый вектор скалярного произведения. † |
| `v2` | `@const_DmtxVector2` | Второй вектор скалярного произведения. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxVector2Dot ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxVector2Dot`](../image.lm2#L1182):**

```lm2
image\barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-126)

Источник: [dmtx.h:617](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617) · [dmtx.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L617)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Dot](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617)


<a id="method-capi_8ce0865f63ab68ef"></a>
## `dmtxVector2Mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@const_DmtxVector2` | Вектор, для которого вычисляется длина, нормализованное или масштабированное значение. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxVector2Mag ( const DmtxVector2 * v )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxVector2Mag`](../image.lm2#L1191):**

```lm2
image\barcode\libdmtx\dmtxVector2Mag(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-136)

Источник: [dmtx.h:618](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618) · [dmtx.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L618)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Mag](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618)


<a id="method-capi_9dba7c51be2d0216"></a>
## `dmtxVector2Norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@DmtxVector2` | Вектор, для которого вычисляется длина, нормализованное или масштабированное значение. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxVector2Norm ( DmtxVector2 * v )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxVector2Norm`](../image.lm2#L1164):**

```lm2
image\barcode\libdmtx\dmtxVector2Norm(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-107)

Источник: [dmtx.h:616](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616) · [dmtx.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L616)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Norm](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616)


<a id="method-capi_665ebd17ac428e67"></a>
## `dmtxVector2Scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vOut` | `@DmtxVector2` | Целевой вектор для результата операции. † |
| `v` | `@const_DmtxVector2` | Вектор, для которого вычисляется длина, нормализованное или масштабированное значение. † |
| `s` | `double` | Скалярный множитель вектора. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Scale ( DmtxVector2 * vOut , const DmtxVector2 * v , double s )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2Scale`](../image.lm2#L1027):**

```lm2
image\barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-85)

Источник: [dmtx.h:614](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614) · [dmtx.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Scale](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614)


<a id="method-capi_11042d47fc00b341"></a>
## `dmtxVector2ScaleBy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@DmtxVector2` | Вектор, для которого вычисляется длина, нормализованное или масштабированное значение. † |
| `s` | `double` | Скалярный множитель вектора. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2ScaleBy ( DmtxVector2 * v , double s )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2ScaleBy`](../image.lm2#L950):**

```lm2
image\barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-72)

Источник: [dmtx.h:613](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613) · [dmtx.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L613)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2ScaleBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613)


<a id="method-capi_695b6186a4d543bb"></a>
## `dmtxVector2Sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vOut` | `@DmtxVector2` | Целевой вектор для результата операции. † |
| `v1` | `@const_DmtxVector2` | Уменьшаемый вектор. † |
| `v2` | `@const_DmtxVector2` | Вычитаемый вектор. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Sub ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2Sub`](../image.lm2#L1048):**

```lm2
image\barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-60)

Источник: [dmtx.h:612](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612) · [dmtx.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L612)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Sub](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612)


<a id="method-capi_f50f96545e23eaa0"></a>
## `dmtxVector2SubFrom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v1` | `@DmtxVector2` | Уменьшаемый вектор. † |
| `v2` | `@const_DmtxVector2` | Вычитаемый вектор. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2SubFrom ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2SubFrom`](../image.lm2#L1013):**

```lm2
image\barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxvector2.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-47)

Источник: [dmtx.h:611](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611) · [dmtx.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L611)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2SubFrom](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611)


<a id="method-capi_55b1ffb777e83f32"></a>
## `dmtxVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@char`.

```c
extern char * dmtxVersion ( void )
```

Используйте #include, чтобы объединить отдельные исходные файлы .c в один объединенный файл во время предварительной обработки. Это позволяет организовать проект в файлах с одинаковой функциональностью, сохраняя при этом чистое namespace. В частности, внутренние function могут быть статическими без потери возможности доступа к ним "externally" из других исходных файлов в этом списке.

**Нативный результат:** `char *`.

**Форма вызова [`dmtxVersion`](../image.lm2#L1124):**

```lm2
image\barcode\libdmtx\dmtxVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [dmtx.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-89)

Источник: [dmtx.c:55](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.c#L55) · [dmtx.h:657](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVersion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)


<a id="method-capi_b51ca44463021d88"></a>
## `getSizeIdxFromSymbolDimension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rows` | `int` | Количество строк модулей символа. † |
| `cols` | `int` | Количество столбцов модулей символа. † |

**Тип результата LMX:** `int`.

```c
extern int getSizeIdxFromSymbolDimension ( int rows , int cols )
```

Получить index символа из строк и столбцов

**Результат:** Значение sizeIdx

**Форма вызова [`getSizeIdxFromSymbolDimension`](../image.lm2#L281):**

```lm2
image\barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dmtxsymbol.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-26)

Источник: [dmtxsymbol.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L19) · [dmtx.h:645](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645) · [dmtx.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L645)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: getSizeIdxFromSymbolDimension](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)
