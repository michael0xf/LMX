# knowledge_extra:libdmtx — справка по методам

Закреплённая версия исходников: `0.7.9 snapshot`. Лицензия: BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `dmtxVector2Mag`

На изображении конец ребра смещён от начала на 3 пикселя вправо и на 4 вниз. Зададим этот вектор двумя компонентами.

```lm2
EdgeLength:
    const: @image\barcode\libdmtx\DmtxVector2: edge
    return: double
    run:
        return: image\barcode\libdmtx\dmtxVector2Mag(edge)
```

Длина ребра равна 5 пикселям. При таком измерении учитываются оба направления смещения.

[`dmtxVector2Mag`](#method-capi_8ce0865f63ab68ef)

## Практические примеры

- [Восстановить данные из штрихкода Data Matrix](#scenario-more_data_dmtx_roundtrip)

## Примеры вызовов

[`dmtxByteListHasCapacity`](#worked-capi_be0ed761f58da80f) · [`dmtxDecodeGetProp`](#worked-capi_13f85e5700306751) · [`dmtxDistanceFromRay2`](#worked-capi_9bf6be919f125d2d) · [`dmtxEncodeGetProp`](#worked-capi_95e595b61076b3d5)

[`dmtxGetBlockDataSize`](#worked-capi_1ae0e69ff7a5d2c0) · [`dmtxImageGetProp`](#worked-capi_dbf5a3fce9eee00e) · [`dmtxMatrix3Print`](#worked-capi_a127f70923637aac) · [`dmtxRegionDestroy`](#worked-capi_447baded7695bb22)

[`dmtxTimeExceeded`](#worked-capi_349fde8f40c73756) · [`dmtxVector2Norm`](#worked-capi_9dba7c51be2d0216) · [`dmtxVersion`](#worked-capi_55b1ffb777e83f32)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_b9ab17455496c1f0"></a>
## `dmtxByteListBuild`

dmtxbytelist.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `storage` | `@DmtxByte` | Память байтов, используемая списком. † |
| `capacity` | `int` | Максимальное количество байтовых элементов в памяти списка. † |

**Тип результата LMX:** `DmtxByteList`.

```c
extern DmtxByteList dmtxByteListBuild ( DmtxByte * storage , int capacity )
```

**Нативный результат:** `DmtxByteList`.

**Форма вызова [`dmtxByteListBuild`](../image.lm2#L519):**

```lm2
image\barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
```

**Реализация C:** [dmtxbytelist.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-21)

Источник: [dmtx.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-647) · [Адаптер LMX: image.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-511) · [dmtx.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-648) · [Адаптер LMX: image.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-511) · [dmtx.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-648) · [Адаптер LMX: image.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-511)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:648 (libdmtx: dmtxByteListBuild)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-648) · [Адаптер LMX: image.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-511)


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

**Форма вызова [`dmtxByteListClear`](../image.lm2#L1114):**

```lm2
image\barcode\libdmtx\dmtxByteListClear(input_list)
```

**Реализация C:** [dmtxbytelist.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-56)

Источник: [dmtx.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-650) · [Адаптер LMX: image.lm2:1110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1110) · [dmtx.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-650) · [Адаптер LMX: image.lm2:1110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1110)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:650 (libdmtx: dmtxByteListClear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-650) · [Адаптер LMX: image.lm2:1110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1110)


<a id="method-capi_1ed4ffd5c707fce5"></a>
## `dmtxByteListCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@DmtxByteList` | Целевое хранилище результата операции. † |
| `src` | `const: @DmtxByteList` | Исходные данные операции. † |
| `passFail` | `@DmtxPassFail` | Место возврата признака успешного выполнения операции со списком байтов. † |

```c
extern void dmtxByteListCopy ( DmtxByteList * dst , const DmtxByteList * src , DmtxPassFail * passFail )
```

**Нативный результат:** `void`.

**Форма вызова [`dmtxByteListCopy`](../image.lm2#L506):**

```lm2
image\barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
```

**Реализация C:** [dmtxbytelist.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-77)

Источник: [dmtx.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-652) · [Адаптер LMX: image.lm2:498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-498) · [dmtx.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-652) · [Адаптер LMX: image.lm2:498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-498)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:652 (libdmtx: dmtxByteListCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-652) · [Адаптер LMX: image.lm2:498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-498)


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

**Форма вызова [`dmtxByteListHasCapacity`](../image.lm2#L1106):**

```lm2
image\barcode\libdmtx\dmtxByteListHasCapacity(input_list)
```

<a id="worked-capi_be0ed761f58da80f"></a>
**Пример на LMX · `dmtxByteListHasCapacity`**

Соберём входные данные для `dmtxByteListHasCapacity` в одном описании метода.

```lm2
ReadDmtxByteListHasCapacity:
    @image\barcode\libdmtx\DmtxByteList: list
    return: image\barcode\libdmtx\DmtxBoolean
    run:
        return: image\barcode\libdmtx\dmtxByteListHasCapacity(list)
```

При вызове `run` получим значение типа `DmtxBoolean`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [dmtxbytelist.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-67)

Источник: [dmtx.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-651) · [Адаптер LMX: image.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1101) · [dmtx.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-651) · [Адаптер LMX: image.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1101)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:651 (libdmtx: dmtxByteListHasCapacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-651) · [Адаптер LMX: image.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1101)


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

**Форма вызова [`dmtxByteListInit`](../image.lm2#L470):**

```lm2
image\barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
```

**Реализация C:** [dmtxbytelist.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-37)

Источник: [dmtx.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-649) · [Адаптер LMX: image.lm2:460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-460) · [dmtx.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-649) · [Адаптер LMX: image.lm2:460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-460)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:649 (libdmtx: dmtxByteListInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-649) · [Адаптер LMX: image.lm2:460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-460)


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

**Форма вызова [`dmtxByteListPop`](../image.lm2#L482):**

```lm2
image\barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
```

**Реализация C:** [dmtxbytelist.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-119)

Источник: [dmtx.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-654) · [Адаптер LMX: image.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-475) · [dmtx.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-654) · [Адаптер LMX: image.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-475)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:654 (libdmtx: dmtxByteListPop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-654) · [Адаптер LMX: image.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-475)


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

**Форма вызова [`dmtxByteListPrint`](../image.lm2#L493):**

```lm2
image\barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
```

**Реализация C:** [dmtxbytelist.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-131)

Источник: [dmtx.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-655) · [Адаптер LMX: image.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-487) · [dmtx.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-655) · [Адаптер LMX: image.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-487)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:655 (libdmtx: dmtxByteListPrint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-655) · [Адаптер LMX: image.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-487)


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

**Форма вызова [`dmtxByteListPush`](../image.lm2#L455):**

```lm2
image\barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
```

**Реализация C:** [dmtxbytelist.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-101)

Источник: [dmtx.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-653) · [Адаптер LMX: image.lm2:447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-447) · [dmtx.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-653) · [Адаптер LMX: image.lm2:447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-447)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:653 (libdmtx: dmtxByteListPush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-653) · [Адаптер LMX: image.lm2:447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-447)


<a id="method-capi_a7225e271e8875c8"></a>
## `dmtxDecodeCreate`

dmtxdecode.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | Описание изображения: буфер пикселей, размеры и упаковка. † |
| `scale` | `int` | Коэффициент масштаба изображения, используемый сканером областей. † |

**Тип результата LMX:** `@DmtxDecode`.

```c
extern DmtxDecode * dmtxDecodeCreate ( DmtxImage * img , int scale )
```

**Результат:** Инициализированная структура DmtxDecode

**Форма вызова [`dmtxDecodeCreate`](../image.lm2#L798):**

```lm2
image\barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Инициализировать структуру декодирования со значениями по умолчанию

</details>

**Реализация C:** [dmtxdecode.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-28)

Источник: [dmtxdecode.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-19) · [dmtx.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-570) · [Адаптер LMX: image.lm2:789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-789) · [dmtx.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-571) · [Адаптер LMX: image.lm2:789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-789) · [dmtx.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-571) · [Адаптер LMX: image.lm2:789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-789)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:571 (libdmtx: dmtxDecodeCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-571) · [Адаптер LMX: image.lm2:789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-789)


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

**Форма вызова [`dmtxDecodeCreateDiagnostic`](../image.lm2#L695):**

```lm2
image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
```

**Реализация C:** [dmtxdecode.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-492)

Источник: [dmtx.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-580) · [Адаптер LMX: image.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-684) · [dmtx.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-580) · [Адаптер LMX: image.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-684)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:580 (libdmtx: dmtxDecodeCreateDiagnostic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-580) · [Адаптер LMX: image.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-684)


<a id="method-capi_d1c1dbd849b3b6ff"></a>
## `dmtxDecodeDestroy`

Деинициализация структуры декодирования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@@DmtxDecode` | Адрес дескриптора декодировщика для уничтожения и обнуления. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxDecodeDestroy ( DmtxDecode * * dec )
```

**Результат:** void

**Форма вызова [`dmtxDecodeDestroy`](../image.lm2#L1174):**

```lm2
image\barcode\libdmtx\dmtxDecodeDestroy(input_dec)
```

**Реализация C:** [dmtxdecode.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-73)

Источник: [dmtxdecode.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-67) · [dmtx.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:1167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1167) · [dmtx.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:1167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1167)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:572 (libdmtx: dmtxDecodeDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:1167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1167)


<a id="method-capi_34ad71dea0863802"></a>
## `dmtxDecodeGetCache`

Возвращает ххх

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

**Результат:** Масштабированное offset пикселей

**Форма вызова [`dmtxDecodeGetCache`](../image.lm2#L576):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
```

**Реализация C:** [dmtxdecode.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-205)

Источник: [dmtxdecode.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-197) · [dmtx.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-566) · [dmtx.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-566)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:575 (libdmtx: dmtxDecodeGetCache)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-566)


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

**Форма вызова [`dmtxDecodeGetPixelValue`](../image.lm2#L592):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
```

**Реализация C:** [dmtxdecode.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-228)

Источник: [dmtx.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-581) · [dmtx.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-581)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:576 (libdmtx: dmtxDecodeGetPixelValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-581)


<a id="method-capi_13f85e5700306751"></a>
## `dmtxDecodeGetProp`

Получить свойство поведения декодирования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | Состояние декодировщика Data Matrix и параметры сканирования изображения. † |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxDecodeGetProp ( DmtxDecode * dec , int prop )
```

**Результат:** ценность

**Форма вызова [`dmtxDecodeGetProp`](../image.lm2#L533):**

```lm2
image\barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
```

<a id="worked-capi_13f85e5700306751"></a>
**Пример на LMX · `dmtxDecodeGetProp`**

Сверим ответ `dmtxDecodeGetProp` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\barcode\libdmtx\dmtxDecodeGetProp(dec prop)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [dmtxdecode.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-159)

Источник: [dmtxdecode.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-152) · [dmtx.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-574) · [Адаптер LMX: image.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-524) · [dmtx.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-574) · [Адаптер LMX: image.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-524)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:574 (libdmtx: dmtxDecodeGetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-574) · [Адаптер LMX: image.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-524)


<a id="method-capi_eda68b000bd64755"></a>
## `dmtxDecodeMatrixRegion`

Преобразование подходящей области Data Matrix в декодированное сообщение.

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

**Результат:** Раскодированное сообщение

**Форма вызова [`dmtxDecodeMatrixRegion`](../image.lm2#L638):**

```lm2
image\barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
```

**Реализация C:** [dmtxdecode.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-331)

Источник: [dmtxdecode.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-323) · [dmtx.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-577) · [Адаптер LMX: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626) · [dmtx.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-577) · [Адаптер LMX: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:577 (libdmtx: dmtxDecodeMatrixRegion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-577) · [Адаптер LMX: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626)


<a id="method-capi_1773d0f0bb1828b5"></a>
## `dmtxDecodeMosaicRegion`

Преобразование подходящей области мозаики данных в декодированное сообщение.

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

**Результат:** Раскодированное сообщение

**Форма вызова [`dmtxDecodeMosaicRegion`](../image.lm2#L648):**

```lm2
image\barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
```

**Реализация C:** [dmtxdecode.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-428)

Источник: [dmtxdecode.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-420) · [dmtx.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626) · [dmtx.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:579 (libdmtx: dmtxDecodeMosaicRegion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626)


<a id="method-capi_50075891edf00b90"></a>
## `dmtxDecodePopulatedArray`

Удалена часть function dmtxDecodeMatrixRegion для анализа собственного array.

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

**Результат:** Декодированное сообщение (pointer msg) или NULL в случае сбоя.

**Форма вызова [`dmtxDecodePopulatedArray`](../image.lm2#L442):**

```lm2
image\barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Вам следует повторно воздействовать на сообщение с результатом этого вызова, поскольку результат NULL означает, что сообщение освобождается и больше не должно использоваться.
пример: сообщение = dmtxDecodePopulatedArray (sizeidx, сообщение, исправление);

</details>

**Реализация C:** [dmtxdecode.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-382)

Источник: [dmtxdecode.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-371) · [dmtx.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-578) · [Адаптер LMX: image.lm2:430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-430) · [dmtx.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-578) · [Адаптер LMX: image.lm2:430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-430)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:578 (libdmtx: dmtxDecodePopulatedArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-578) · [Адаптер LMX: image.lm2:430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-430)


<a id="method-capi_4f66f7892ad1395e"></a>
## `dmtxDecodeSetProp`

Установить свойство поведения декодирования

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

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxDecodeSetProp`](../image.lm2#L548):**

```lm2
image\barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
```

**Реализация C:** [dmtxdecode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-96)

Источник: [dmtxdecode.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-88) · [dmtx.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-573) · [Адаптер LMX: image.lm2:538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-538) · [dmtx.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-573) · [Адаптер LMX: image.lm2:538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-538)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:573 (libdmtx: dmtxDecodeSetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-573) · [Адаптер LMX: image.lm2:538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-538)


<a id="method-capi_61cb6c7fffd4bddf"></a>
## `dmtxDistanceAlongRay2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `const: @DmtxRay2` | Луч, задающий опорную прямую и направление. † |
| `q` | `const: @DmtxVector2` | Точка, для которой измеряется расстояние вдоль луча или до него. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxDistanceAlongRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxDistanceAlongRay2`](../image.lm2#L1034):**

```lm2
image\barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
```

**Реализация C:** [dmtxvector2.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-161)

Источник: [dmtx.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027) · [dmtx.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:620 (libdmtx: dmtxDistanceAlongRay2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027)


<a id="method-capi_9bf6be919f125d2d"></a>
## `dmtxDistanceFromRay2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `const: @DmtxRay2` | Луч, задающий опорную прямую и направление. † |
| `q` | `const: @DmtxVector2` | Точка, для которой измеряется расстояние вдоль луча или до него. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxDistanceFromRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxDistanceFromRay2`](../image.lm2#L1040):**

```lm2
image\barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
```

<a id="worked-capi_9bf6be919f125d2d"></a>
**Пример на LMX · `dmtxDistanceFromRay2`**

Измерим отклонение результата `dmtxDistanceFromRay2` от опорного значения `reference`.

```lm2
double:
    observed := image\barcode\libdmtx\dmtxDistanceFromRay2(r q)
    difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [dmtxvector2.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-146)

Источник: [dmtx.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027) · [dmtx.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:619 (libdmtx: dmtxDistanceFromRay2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027)


<a id="method-capi_45263ec6cfa2e18e"></a>
## `dmtxEncodeCreate`

dmtxencode.c

### Аргументы

Без аргументов.

**Тип результата LMX:** `@DmtxEncode`.

```c
extern DmtxEncode * dmtxEncodeCreate ( void )
```

**Результат:** Инициализированная структура DmtxEncode

**Форма вызова [`dmtxEncodeCreate`](../image.lm2#L1084):**

```lm2
image\barcode\libdmtx\dmtxEncodeCreate()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Инициализировать структуру кодирования со значениями по умолчанию

</details>

**Реализация C:** [dmtxencode.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-29)

Источник: [dmtxencode.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-24) · [dmtx.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:1077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1077) · [dmtx.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:1077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1077)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:559 (libdmtx: dmtxEncodeCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:1077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1077)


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

**Форма вызова [`dmtxEncodeDataMatrix`](../image.lm2#L756):**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
```

Источник: [dmtx.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-745) · [dmtx.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-745)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:564 (libdmtx: dmtxEncodeDataMatrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-745)

<a id="scenario-more_data_dmtx_roundtrip"></a>
**Восстановить данные из штрихкода Data Matrix**

Закодируем строку box-42 в двумерный штрихкод Data Matrix, затем найдём его область в созданном изображении. Поиск получает ограничение времени две секунды.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_libdmtx.lm2"

DmtxRoundtrip:
    return: int
    run:
        []char: input := "box-42\0"
        @image\barcode\libdmtx\DmtxEncode: encoder := image\barcode\dmtxEncodeCreate()
        Standard\assert(encoder != 0)
        Standard\assert(image\barcode\dmtxEncodeDataMatrix(encoder, 6, (cast: (@uchar) @input[0]), DmtxNative\DmtxFalse()) = DmtxNative\DmtxPass())
        @image\barcode\libdmtx\DmtxDecode: decoder := image\barcode\dmtxDecodeCreate(encoder\image, 1)
        Standard\assert(decoder != 0)
        image\barcode\libdmtx\DmtxTime: limit := image\barcode\dmtxTimeAdd(image\barcode\dmtxTimeNow(), 2000)
        @image\barcode\libdmtx\DmtxRegion: region := image\barcode\dmtxRegionFindNext(decoder, @limit)
        Standard\assert(region != 0)
        @image\barcode\libdmtx\DmtxMessage: message := image\barcode\dmtxDecodeMatrixRegion(decoder, region, DmtxNative\DmtxUndefined())
        Standard\assert(message != 0 && message\outputIdx = 6 && Standard\memcmp(message\output, @input[0], 6) = 0)
        Standard\assert(image\barcode\dmtxMessageDestroy(@message) = DmtxNative\DmtxPass())
        Standard\assert(image\barcode\dmtxRegionDestroy(@region) = DmtxNative\DmtxPass())
        Standard\assert(image\barcode\dmtxDecodeDestroy(@decoder) = DmtxNative\DmtxPass())
        Standard\assert(image\barcode\dmtxEncodeDestroy(@encoder) = DmtxNative\DmtxPass())
        Standard\puts("Data Matrix: box-42")
        return: 0
```

Декодирование возвращает ровно шесть исходных байтов. Сообщение, область и декодер освобождаем до кодировщика, которому принадлежит изображение.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dmtx_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dmtx_roundtrip.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_01b5a759f523a2c6"></a>
## `dmtxEncodeDataMosaic`

Преобразование сообщения в изображение мозаики данных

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

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxEncodeDataMosaic`](../image.lm2#L740):**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
```

<details>
<summary>Подробности из документации библиотеки</summary>

1) подсчитайте, сколько кодовых слов потребуется для кодирования всего этого 2) возьмите максимальное количество N количества кодовых слов, разделенное на 3
3) , используя минимальный размер символа, который может вместить N кодовых слов:
4) создайте несколько штрих-кодов с итерациями увеличения количества входных кодовых слов, пока не зайдете слишком далеко. 5) если кодовые слова остаются после заполнения штрих-кодов R, G и B, вернитесь к 3 и попробуйте использовать следующий больший размер 6) возьмите 3 разные созданные вами изображения и запишите новый штрих-код

</details>

**Реализация C:** [dmtxencode.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-282)

Источник: [dmtxencode.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-263) · [dmtx.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-568) · [Адаптер LMX: image.lm2:729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-729) · [dmtx.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-568) · [Адаптер LMX: image.lm2:729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-729)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:568 (libdmtx: dmtxEncodeDataMosaic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-568) · [Адаптер LMX: image.lm2:729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-729)


<a id="method-capi_4aa440bacc989740"></a>
## `dmtxEncodeDestroy`

Деинициализация структуры кодирования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@@DmtxEncode` | Адрес дескриптора кодировщика для уничтожения и обнуления. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxEncodeDestroy ( DmtxEncode * * enc )
```

**Результат:** void

**Форма вызова [`dmtxEncodeDestroy`](../image.lm2#L1186):**

```lm2
image\barcode\libdmtx\dmtxEncodeDestroy(input_enc)
```

**Реализация C:** [dmtxencode.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-67)

Источник: [dmtxencode.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-61) · [dmtx.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1179) · [dmtx.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1179)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:560 (libdmtx: dmtxEncodeDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1179)


<a id="method-capi_95e595b61076b3d5"></a>
## `dmtxEncodeGetProp`

Получить свойство поведения кодирования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@DmtxEncode` | Состояние кодировщика Data Matrix и параметры кодирования. † |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxEncodeGetProp ( DmtxEncode * enc , int prop )
```

**Результат:** ценность

**Форма вызова [`dmtxEncodeGetProp`](../image.lm2#L709):**

```lm2
image\barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
```

<a id="worked-capi_95e595b61076b3d5"></a>
**Пример на LMX · `dmtxEncodeGetProp`**

Сверим ответ `dmtxEncodeGetProp` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\barcode\libdmtx\dmtxEncodeGetProp(enc prop)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [dmtxencode.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-144)

Источник: [dmtxencode.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-137) · [dmtx.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-700) · [dmtx.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-700)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:562 (libdmtx: dmtxEncodeGetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-700)


<a id="method-capi_488b76f6bd9ac52d"></a>
## `dmtxEncodeSetProp`

Установить свойство поведения кодирования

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

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxEncodeSetProp`](../image.lm2#L724):**

```lm2
image\barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
```

**Реализация C:** [dmtxencode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-96)

Источник: [dmtxencode.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-88) · [dmtx.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-714) · [dmtx.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-714)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:561 (libdmtx: dmtxEncodeSetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-714)


<a id="method-capi_1ae0e69ff7a5d2c0"></a>
## `dmtxGetBlockDataSize`

Получить размер данных для определенного размера символа и номера блока

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sizeIdx` | `int` | Индекс размера в таблице символов. † |
| `blockIdx` | `int` | Индекс перемежаемого блока данных внутри символа. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxGetBlockDataSize ( int sizeIdx , int blockIdx )
```

**Результат:** Значение атрибута

**Форма вызова [`dmtxGetBlockDataSize`](../image.lm2#L296):**

```lm2
image\barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
```

<a id="worked-capi_1ae0e69ff7a5d2c0"></a>
**Пример на LMX · `dmtxGetBlockDataSize`**

Сравним результат `dmtxGetBlockDataSize` с порогом 16, включая саму границу.

```lm2
int:
    measured := image\barcode\libdmtx\dmtxGetBlockDataSize(sizeIdx blockIdx)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [dmtxsymbol.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-148)

Источник: [dmtxsymbol.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-141) · [dmtx.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-644) · [Адаптер LMX: image.lm2:288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-288) · [dmtx.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-644) · [Адаптер LMX: image.lm2:288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-288)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:644 (libdmtx: dmtxGetBlockDataSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-644) · [Адаптер LMX: image.lm2:288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-288)


<a id="method-capi_331e3a548b20198f"></a>
## `dmtxGetSymbolAttribute`

Получить свойство на основе размера символа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attribute` | `int` | Запрашиваемое свойство таблицы символов. † |
| `sizeIdx` | `int` | Индекс размера в таблице символов. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxGetSymbolAttribute ( int attribute , int sizeIdx )
```

**Результат:** Значение атрибута

**Форма вызова [`dmtxGetSymbolAttribute`](../image.lm2#L272):**

```lm2
image\barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
```

**Реализация C:** [dmtxsymbol.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-47)

Источник: [dmtxsymbol.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-40) · [dmtx.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-643) · [Адаптер LMX: image.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-264) · [dmtx.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-643) · [Адаптер LMX: image.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:643 (libdmtx: dmtxGetSymbolAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-643) · [Адаптер LMX: image.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-264)


<a id="method-capi_42365e4ea50f203a"></a>
## `dmtxHasReaderProgramming`

### Аргументы

Без аргументов.

**Тип результата LMX:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxHasReaderProgramming ( void )
```

**Нативный результат:** `DmtxBoolean`.

**Форма вызова [`dmtxHasReaderProgramming`](../image.lm2#L1065):**

```lm2
image\barcode\libdmtx\dmtxHasReaderProgramming()
```

**Реализация C:** [dmtx.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-95)

Источник: [dmtx.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-658) · [Адаптер LMX: image.lm2:1060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1060)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:658 (libdmtx: dmtxHasReaderProgramming)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-658) · [Адаптер LMX: image.lm2:1060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1060)


<a id="method-capi_c4f56e7c95ae3a32"></a>
## `dmtxImageContainsFloat`

Проверьте, содержит ли изображение координату, выраженную в числах с плавающей запятой.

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

**Результат:** DmtxTrue | DmtxFalse

**Форма вызова [`dmtxImageContainsFloat`](../image.lm2#L771):**

```lm2
image\barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
```

**Реализация C:** [dmtximage.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-387)

Источник: [dmtximage.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-379) · [dmtx.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-606) · [Адаптер LMX: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-761) · [dmtx.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-606) · [Адаптер LMX: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-761)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:606 (libdmtx: dmtxImageContainsFloat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-606) · [Адаптер LMX: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-761)


<a id="method-capi_d4821525b82c4228"></a>
## `dmtxImageContainsInt`

Проверьте, содержит ли изображение координату, выраженную в integer.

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

**Результат:** DmtxTrue | DmtxFalse

**Форма вызова [`dmtxImageContainsInt`](../image.lm2#L855):**

```lm2
image\barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
```

**Реализация C:** [dmtximage.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-368)

Источник: [dmtximage.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-359) · [dmtx.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-605) · [Адаптер LMX: image.lm2:844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-844) · [dmtx.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-605) · [Адаптер LMX: image.lm2:844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-844)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:605 (libdmtx: dmtxImageContainsInt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-605) · [Адаптер LMX: image.lm2:844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-844)


<a id="method-capi_947bfe090bc035c0"></a>
## `dmtxImageCreate`

dmtximage.c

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

**Результат:** XXX

**Форма вызова [`dmtxImageCreate`](../image.lm2#L1056):**

```lm2
image\barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
```

<details>
<summary>Подробности из документации библиотеки</summary>

XXX

</details>

**Реализация C:** [dmtximage.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-63)

Источник: [dmtximage.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-57) · [dmtx.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1045) · [dmtx.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-597) · [Адаптер LMX: image.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1045) · [dmtx.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-597) · [Адаптер LMX: image.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1045)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:597 (libdmtx: dmtxImageCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-597) · [Адаптер LMX: image.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1045)


<a id="method-capi_b4b66f24e900201d"></a>
## `dmtxImageDestroy`

Бесплатная memory изображений libdmtx

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@@DmtxImage` | pointer на местоположение изображения |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxImageDestroy ( DmtxImage * * img )
```

**Результат:** DmtxFail | DmtxPass

**Форма вызова [`dmtxImageDestroy`](../image.lm2#L1198):**

```lm2
image\barcode\libdmtx\dmtxImageDestroy(input_img)
```

**Реализация C:** [dmtximage.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-151)

Источник: [dmtximage.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-145) · [dmtx.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:1191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1191)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:598 (libdmtx: dmtxImageDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:1191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1191)


<a id="method-capi_a5d2a99909236144"></a>
## `dmtxImageGetByteOffset`

Возвращает offset пикселей для изображения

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

**Результат:** offset пикселей в byte

**Форма вызова [`dmtxImageGetByteOffset`](../image.lm2#L839):**

```lm2
image\barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
```

**Реализация C:** [dmtximage.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-255)

Источник: [dmtximage.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-247) · [dmtx.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-829) · [dmtx.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-829)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:602 (libdmtx: dmtxImageGetByteOffset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-829)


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

**Форма вызова [`dmtxImageGetPixelValue`](../image.lm2#L886):**

```lm2
image\barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
```

**Реализация C:** [dmtximage.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-274)

Источник: [dmtx.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-603) · [Адаптер LMX: image.lm2:875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-875) · [dmtx.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-603) · [Адаптер LMX: image.lm2:875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-875)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:603 (libdmtx: dmtxImageGetPixelValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-603) · [Адаптер LMX: image.lm2:875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-875)


<a id="method-capi_dbf5a3fce9eee00e"></a>
## `dmtxImageGetProp`

Получить ширину изображения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@DmtxImage` | pointer на изображение |
| `prop` | `int` | Идентификатор свойства изображения или настройки кодировщика/декодировщика. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxImageGetProp ( DmtxImage * img , int prop )
```

**Результат:** ширина изображения

**Форма вызова [`dmtxImageGetProp`](../image.lm2#L785):**

```lm2
image\barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
```

<a id="worked-capi_dbf5a3fce9eee00e"></a>
**Пример на LMX · `dmtxImageGetProp`**

Сверим ответ `dmtxImageGetProp` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\barcode\libdmtx\dmtxImageGetProp(img prop)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [dmtximage.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-216)

Источник: [dmtximage.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-210) · [dmtx.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-776) · [dmtx.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-776)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:601 (libdmtx: dmtxImageGetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-776)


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

**Форма вызова [`dmtxImageSetChannel`](../image.lm2#L811):**

```lm2
image\barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
```

**Реализация C:** [dmtximage.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-168)

Источник: [dmtx.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-803) · [dmtx.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-803)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:599 (libdmtx: dmtxImageSetChannel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-803)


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

**Форма вызова [`dmtxImageSetPixelValue`](../image.lm2#L870):**

```lm2
image\barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
```

**Реализация C:** [dmtximage.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-319)

Источник: [dmtx.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-604) · [Адаптер LMX: image.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-860) · [dmtx.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-604) · [Адаптер LMX: image.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-860)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:604 (libdmtx: dmtxImageSetPixelValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-604) · [Адаптер LMX: image.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-860)


<a id="method-capi_4ca0dafc5897e3fe"></a>
## `dmtxImageSetProp`

Установить свойство изображения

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

**Результат:** ширина изображения

**Форма вызова [`dmtxImageSetProp`](../image.lm2#L825):**

```lm2
image\barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
```

**Реализация C:** [dmtximage.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-190)

Источник: [dmtximage.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-184) · [dmtx.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-600) · [Адаптер LMX: image.lm2:815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-815) · [dmtx.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-600) · [Адаптер LMX: image.lm2:815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-815)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:600 (libdmtx: dmtxImageSetProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-600) · [Адаптер LMX: image.lm2:815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-815)


<a id="method-capi_c03cec2705390606"></a>
## `dmtxMatrix3Copy`

dmtxmatrix3.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m0` | `DmtxMatrix3` | Копировать цель |
| `m1` | `DmtxMatrix3` | Копировать источник |

```c
extern void dmtxMatrix3Copy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

**Результат:** void

**Форма вызова [`dmtxMatrix3Copy`](../image.lm2#L125):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Копировать содержимое матрицы

</details>

**Реализация C:** [dmtxmatrix3.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-24)

Источник: [dmtxmatrix3.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-17) · [dmtx.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-624) · [Адаптер LMX: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118) · [dmtx.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-625) · [Адаптер LMX: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:625 (libdmtx: dmtxMatrix3Copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-625) · [Адаптер LMX: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118)


<a id="method-capi_63649bda649e8012"></a>
## `dmtxMatrix3Identity`

Сгенерируйте матрицу преобразования идентичности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |

```c
extern void dmtxMatrix3Identity ( DmtxMatrix3 m )
```

**Результат:** void

| 1  0  0 |
m = | 0  1  0 |
| 0  0  1 |

Transform "m" (ничего не меняет)
|\ (0,1)  x----o +--+ \ (0,1)  x----o
|    |     |     \ |    |
|    |     |     / |    |
+----* +--+ / +----* (0,0)     (1,0)      |/     (0,0)     (1,0)

**Форма вызова [`dmtxMatrix3Identity`](../image.lm2#L156):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Identity(input_m)
```

**Реализация C:** [dmtxmatrix3.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-49)

Источник: [dmtxmatrix3.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-29) · [dmtx.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-626) · [Адаптер LMX: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:626 (libdmtx: dmtxMatrix3Identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-626) · [Адаптер LMX: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149)


<a id="method-capi_15ca52e08d9342b7"></a>
## `dmtxMatrix3LineSkewSide`

Создать преобразование перекоса боковой линии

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

**Результат:** void

**Форма вызова [`dmtxMatrix3LineSkewSide`](../image.lm2#L379):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
```

**Реализация C:** [dmtxmatrix3.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-232)

Источник: [dmtxmatrix3.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-223) · [dmtx.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-633) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369) · [dmtx.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-633) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:633 (libdmtx: dmtxMatrix3LineSkewSide)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-633) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)


<a id="method-capi_f0facdc64d9636b2"></a>
## `dmtxMatrix3LineSkewSideInv`

Создать преобразование перекоса боковой линии (обратное)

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

**Результат:** void

**Форма вызова [`dmtxMatrix3LineSkewSideInv`](../image.lm2#L389):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
```

**Реализация C:** [dmtxmatrix3.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-251)

Источник: [dmtxmatrix3.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-242) · [dmtx.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-634) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369) · [dmtx.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-634) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:634 (libdmtx: dmtxMatrix3LineSkewSideInv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-634) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)


<a id="method-capi_d513c255d4a820c9"></a>
## `dmtxMatrix3LineSkewTop`

Создать преобразование перекоса верхней линии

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

**Форма вызова [`dmtxMatrix3LineSkewTop`](../image.lm2#L401):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
```

**Реализация C:** [dmtxmatrix3.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-194)

Источник: [dmtxmatrix3.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-167) · [dmtx.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-631) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369) · [dmtx.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-631) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:631 (libdmtx: dmtxMatrix3LineSkewTop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-631) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)


<a id="method-capi_dfe68026b2ed4295"></a>
## `dmtxMatrix3LineSkewTopInv`

Создать преобразование перекоса верхней строки (обратное)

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

**Результат:** void

**Форма вызова [`dmtxMatrix3LineSkewTopInv`](../image.lm2#L411):**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
```

**Реализация C:** [dmtxmatrix3.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-213)

Источник: [dmtxmatrix3.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-204) · [dmtx.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-632) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369) · [dmtx.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-632) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:632 (libdmtx: dmtxMatrix3LineSkewTopInv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-632) · [Адаптер LMX: image.lm2:369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)


<a id="method-capi_3af9503dcb229e93"></a>
## `dmtxMatrix3Multiply`

Умножьте две матрицы, чтобы создать третью

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mOut` | `DmtxMatrix3` | Целевая матрица для произведения матриц. † |
| `m0` | `DmtxMatrix3` | Первый матричный операнд; вариант на месте также сохраняет сюда результат. † |
| `m1` | `DmtxMatrix3` | Второй матричный операнд. † |

```c
extern void dmtxMatrix3Multiply ( DmtxMatrix3 mOut , DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

**Результат:** void

**Форма вызова [`dmtxMatrix3Multiply`](../image.lm2#L145):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
```

**Реализация C:** [dmtxmatrix3.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-269)

Источник: [dmtxmatrix3.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-261) · [dmtx.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-635) · [Адаптер LMX: image.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-137) · [dmtx.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-635) · [Адаптер LMX: image.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-137)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:635 (libdmtx: dmtxMatrix3Multiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-635) · [Адаптер LMX: image.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-137)


<a id="method-capi_ee11bca1f4f5cc1b"></a>
## `dmtxMatrix3MultiplyBy`

Умножьте две матрицы на месте

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m0` | `DmtxMatrix3` | Первый матричный операнд; вариант на месте также сохраняет сюда результат. † |
| `m1` | `DmtxMatrix3` | Второй матричный операнд. † |

```c
extern void dmtxMatrix3MultiplyBy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

**Результат:** void

**Форма вызова [`dmtxMatrix3MultiplyBy`](../image.lm2#L133):**

```lm2
image\barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
```

**Реализация C:** [dmtxmatrix3.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-292)

Источник: [dmtxmatrix3.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-285) · [dmtx.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-636) · [Адаптер LMX: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118) · [dmtx.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-636) · [Адаптер LMX: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:636 (libdmtx: dmtxMatrix3MultiplyBy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-636) · [Адаптер LMX: image.lm2:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118)


<a id="method-capi_a127f70923637aac"></a>
## `dmtxMatrix3Print`

Распечатать содержимое матрицы в STDOUT

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Матрица для печати. † |

```c
extern void dmtxMatrix3Print ( DmtxMatrix3 m )
```

**Результат:** void

**Форма вызова [`dmtxMatrix3Print`](../image.lm2#L163):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Print(input_m)
```

<a id="worked-capi_a127f70923637aac"></a>
**Пример на LMX · `dmtxMatrix3Print`**

Посчитаем вызовы `dmtxMatrix3Print` при обработке очередного элемента.

```lm2
if: hasItem
    image\barcode\libdmtx\dmtxMatrix3Print(m)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [dmtxmatrix3.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-349)

Источник: [dmtxmatrix3.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-343) · [dmtx.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-639) · [Адаптер LMX: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149) · [dmtx.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-639) · [Адаптер LMX: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:639 (libdmtx: dmtxMatrix3Print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-639) · [Адаптер LMX: image.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149)


<a id="method-capi_75bcf077e25771d9"></a>
## `dmtxMatrix3Rotate`

Создать преобразование поворота

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `angle` | `double` | Угол вращения в радианах. † |

```c
extern void dmtxMatrix3Rotate ( DmtxMatrix3 m , double angle )
```

**Результат:** void

|  потому что(а) грех(а) 0 |
м = | -sin(a) cos(a) 0 |
|  0       0       1 |
o Преобразование "m" / ` ___ / ` (0,1)  x----o |/ \ x * (cos(a),sin(a))
|    |      '-- |       ` /
|    |        ___/ ` / a +----* `+ - - - - - - (0,0)     (1,0)                     (0,0)

**Форма вызова [`dmtxMatrix3Rotate`](../image.lm2#L322):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
```

**Реализация C:** [dmtxmatrix3.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-105)

Источник: [dmtxmatrix3.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-85) · [dmtx.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-628) · [Адаптер LMX: image.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-313) · [dmtx.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-628) · [Адаптер LMX: image.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-313)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:628 (libdmtx: dmtxMatrix3Rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-628) · [Адаптер LMX: image.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-313)


<a id="method-capi_43c2b81dd4cc312e"></a>
## `dmtxMatrix3Scale`

Сгенерируйте матрицу преобразования масштаба

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `sx` | `double` | Горизонтальный масштаб. † |
| `sy` | `double` | Вертикальный масштаб. † |

```c
extern void dmtxMatrix3Scale ( DmtxMatrix3 m , double sx , double sy )
```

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

**Форма вызова [`dmtxMatrix3Scale`](../image.lm2#L350):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
```

**Реализация C:** [dmtxmatrix3.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-141)

Источник: [dmtxmatrix3.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-119) · [dmtx.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-629) · [Адаптер LMX: image.lm2:340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-340) · [dmtx.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-629) · [Адаптер LMX: image.lm2:340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:629 (libdmtx: dmtxMatrix3Scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-629) · [Адаптер LMX: image.lm2:340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-340)


<a id="method-capi_68ed74521f21ea13"></a>
## `dmtxMatrix3Shear`

Сгенерируйте матрицу преобразования сдвига

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `shx` | `double` | Коэффициент горизонтального сдвига. † |
| `shy` | `double` | Коэффициент вертикального сдвига. † |

```c
extern void dmtxMatrix3Shear ( DmtxMatrix3 m , double shx , double shy )
```

**Результат:** void

| 0    застенчивый 0 |
м = | шх 0    0 |
| 0    0    1 |

**Форма вызова [`dmtxMatrix3Shear`](../image.lm2#L336):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
```

**Реализация C:** [dmtxmatrix3.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-160)

Источник: [dmtxmatrix3.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-148) · [dmtx.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-630) · [Адаптер LMX: image.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-327) · [dmtx.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-630) · [Адаптер LMX: image.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-327)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:630 (libdmtx: dmtxMatrix3Shear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-630) · [Адаптер LMX: image.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-327)


<a id="method-capi_36d1c3c63166b090"></a>
## `dmtxMatrix3Translate`

Сгенерируйте матрицу преобразования перевода

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `tx` | `double` | Горизонтальное смещение. † |
| `ty` | `double` | Вертикальное смещение. † |

```c
extern void dmtxMatrix3Translate ( DmtxMatrix3 m , double tx , double ty )
```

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

**Форма вызова [`dmtxMatrix3Translate`](../image.lm2#L364):**

```lm2
image\barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
```

**Реализация C:** [dmtxmatrix3.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-78)

Источник: [dmtxmatrix3.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-57) · [dmtx.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-627) · [Адаптер LMX: image.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-354) · [dmtx.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-627) · [Адаптер LMX: image.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-354)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:627 (libdmtx: dmtxMatrix3Translate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-627) · [Адаптер LMX: image.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-354)


<a id="method-capi_74bde690f89d3b5b"></a>
## `dmtxMatrix3VMultiply`

Умножьте вектор и матрицу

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

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxMatrix3VMultiply`](../image.lm2#L942):**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
```

**Реализация C:** [dmtxmatrix3.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-308)

Источник: [dmtxmatrix3.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-300) · [dmtx.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-637) · [Адаптер LMX: image.lm2:932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-932)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:637 (libdmtx: dmtxMatrix3VMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-637) · [Адаптер LMX: image.lm2:932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-932)


<a id="method-capi_f8603487c9610a5b"></a>
## `dmtxMatrix3VMultiplyBy`

Умножьте вектор и матрицу на месте

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@DmtxVector2` | Вектор (вход и выход) |
| `m` | `DmtxMatrix3` | Матрица, которую нужно умножить |

**Тип результата LMX:** `int`.

```c
extern int dmtxMatrix3VMultiplyBy ( DmtxVector2 * v , DmtxMatrix3 m )
```

**Результат:** DmtxPass | DmtxFail

**Форма вызова [`dmtxMatrix3VMultiplyBy`](../image.lm2#L915):**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
```

**Реализация C:** [dmtxmatrix3.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-332)

Источник: [dmtxmatrix3.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-325) · [dmtx.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-638) · [Адаптер LMX: image.lm2:906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-906)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:638 (libdmtx: dmtxMatrix3VMultiplyBy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-638) · [Адаптер LMX: image.lm2:906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-906)


<a id="method-capi_c93e7f2e99869a44"></a>
## `dmtxMessageCreate`

dmtxmessage.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sizeIdx` | `int` | Индекс размера символа Data Matrix в таблице символов библиотеки. † |
| `symbolFormat` | `int` | DmtxFormatMatrix \| DmtxFormatMosaic |

**Тип результата LMX:** `@DmtxMessage`.

```c
extern DmtxMessage * dmtxMessageCreate ( int sizeIdx , int symbolFormat )
```

**Результат:** Адрес выделенной memory

**Форма вызова [`dmtxMessageCreate`](../image.lm2#L308):**

```lm2
image\barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделить memory для сообщения

</details>

**Реализация C:** [dmtxmessage.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-24)

Источник: [dmtxmessage.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-17) · [dmtx.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-592) · [Адаптер LMX: image.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-300) · [dmtx.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-300) · [dmtx.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:593 (libdmtx: dmtxMessageCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-300)


<a id="method-capi_927a26ee470651e3"></a>
## `dmtxMessageDestroy`

Свободная memory, ранее выделенная для сообщения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msg` | `@@DmtxMessage` | Адрес дескриптора сообщения для уничтожения и обнуления. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxMessageDestroy ( DmtxMessage * * msg )
```

**Результат:** void

**Форма вызова [`dmtxMessageDestroy`](../image.lm2#L1210):**

```lm2
image\barcode\libdmtx\dmtxMessageDestroy(input_msg)
```

**Реализация C:** [dmtxmessage.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-81)

Источник: [dmtxmessage.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-75) · [dmtx.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:1203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1203) · [dmtx.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:1203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1203)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:594 (libdmtx: dmtxMessageDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:1203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1203)


<a id="method-capi_9606d7e6aba6cb83"></a>
## `dmtxPointAlongRay2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `point` | `@DmtxVector2` | Место возврата точки, вычисленной на луче. † |
| `r` | `const: @DmtxRay2` | Луч, задающий опорную прямую и направление. † |
| `t` | `double` | Параметр расстояния, задающий положение точки вдоль луча. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxPointAlongRay2 ( DmtxVector2 * point , const DmtxRay2 * r , double t )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxPointAlongRay2`](../image.lm2#L956):**

```lm2
image\barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
```

**Реализация C:** [dmtxvector2.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-200)

Источник: [dmtx.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-622) · [Адаптер LMX: image.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-947) · [dmtx.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-622) · [Адаптер LMX: image.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:622 (libdmtx: dmtxPointAlongRay2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-622) · [Адаптер LMX: image.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-947)


<a id="method-capi_d4a228293a0a310b"></a>
## `dmtxRay2Intersect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `point` | `@DmtxVector2` | Место возврата точки пересечения лучей. † |
| `p0` | `const: @DmtxRay2` | Первый луч для проверки пересечения. † |
| `p1` | `const: @DmtxRay2` | Второй луч для проверки пересечения. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRay2Intersect ( DmtxVector2 * point , const DmtxRay2 * p0 , const DmtxRay2 * p1 )
```

**Нативный результат:** `DmtxPassFail`.

**Форма вызова [`dmtxRay2Intersect`](../image.lm2#L969):**

```lm2
image\barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
```

**Реализация C:** [dmtxvector2.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-180)

Источник: [dmtx.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-621) · [Адаптер LMX: image.lm2:961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-961) · [dmtx.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-621) · [Адаптер LMX: image.lm2:961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-961)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:621 (libdmtx: dmtxRay2Intersect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-621) · [Адаптер LMX: image.lm2:961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-961)


<a id="method-capi_d4855e518f2adc86"></a>
## `dmtxRegionCreate`

dmtxregion.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reg` | `@DmtxRegion` | Существующая структура обнаруженной области, копируемая в новую область. † |

**Тип результата LMX:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionCreate ( DmtxRegion * reg )
```

**Результат:** Инициализированная структура DmtxRegion

**Форма вызова [`dmtxRegionCreate`](../image.lm2#L1126):**

```lm2
image\barcode\libdmtx\dmtxRegionCreate(input_reg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создать копию существующей структуры региона

</details>

**Реализация C:** [dmtxregion.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-26)

Источник: [dmtxregion.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-20) · [dmtx.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:1119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1119) · [dmtx.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-583) · [Адаптер LMX: image.lm2:1119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1119) · [dmtx.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-583) · [Адаптер LMX: image.lm2:1119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1119)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:583 (libdmtx: dmtxRegionCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-583) · [Адаптер LMX: image.lm2:1119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1119)


<a id="method-capi_447baded7695bb22"></a>
## `dmtxRegionDestroy`

Уничтожить структуру региона

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reg` | `@@DmtxRegion` | Адрес дескриптора области для уничтожения и обнуления. † |

**Тип результата LMX:** `DmtxPassFail`.

```c
extern DmtxPassFail dmtxRegionDestroy ( DmtxRegion * * reg )
```

**Результат:** void

**Форма вызова [`dmtxRegionDestroy`](../image.lm2#L1222):**

```lm2
image\barcode\libdmtx\dmtxRegionDestroy(input_reg)
```

<a id="worked-capi_447baded7695bb22"></a>
**Пример на LMX · `dmtxRegionDestroy`**

Соберём входные данные для `dmtxRegionDestroy` в одном описании метода.

```lm2
ReadDmtxRegionDestroy:
    @@image\barcode\libdmtx\DmtxRegion: reg
    return: image\barcode\libdmtx\DmtxPassFail
    run:
        return: image\barcode\libdmtx\dmtxRegionDestroy(reg)
```

При вызове `run` получим значение типа `DmtxPassFail`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [dmtxregion.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-45)

Источник: [dmtxregion.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-39) · [dmtx.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-584) · [Адаптер LMX: image.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1215) · [dmtx.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-584) · [Адаптер LMX: image.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1215)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:584 (libdmtx: dmtxRegionDestroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-584) · [Адаптер LMX: image.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1215)


<a id="method-capi_ef01c140b85f1eb8"></a>
## `dmtxRegionFindNext`

Найти следующий регион штрих-кода

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | pointer на информационную структуру DmtxDecode |
| `timeout` | `@DmtxTime` | pointer на время timeout (NULL, если нет) |

**Тип результата LMX:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionFindNext ( DmtxDecode * dec , DmtxTime * timeout )
```

**Результат:** Обнаруженный регион (если найден)

**Форма вызова [`dmtxRegionFindNext`](../image.lm2#L679):**

```lm2
image\barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
```

**Реализация C:** [dmtxregion.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-64)

Источник: [dmtxregion.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-57) · [dmtx.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-585) · [Адаптер LMX: image.lm2:670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-670)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:585 (libdmtx: dmtxRegionFindNext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-585) · [Адаптер LMX: image.lm2:670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-670)


<a id="method-capi_259cd10453e5291b"></a>
## `dmtxRegionFindNextDeterministic`

Найти следующий регион штрих-кода

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@DmtxDecode` | pointer на информационную структуру DmtxDecode |
| `constraint` | `@DmtxScanConstraint` | pointer на ограничение (NULL, если ограничений нет). Ограничение — это structure ввода/вывода. Лимиты будут рассматриваться самостоятельно. Установите значение ноль/ноль, чтобы указать отсутствие ограничений. Фактическое время выполнения и итерации, а также причина завершения будут заполнены при возврате, если ограничение не равно нулю. |

**Тип результата LMX:** `@DmtxRegion`.

```c
extern DmtxRegion * dmtxRegionFindNextDeterministic ( DmtxDecode * dec , DmtxScanConstraint * constraint )
```

**Результат:** Обнаруженный регион (если найден)

**Форма вызова [`dmtxRegionFindNextDeterministic`](../image.lm2#L665):**

```lm2
image\barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
```

**Реализация C:** [dmtxregion.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-94)

Источник: [dmtxregion.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-81) · [dmtx.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-586) · [Адаптер LMX: image.lm2:653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:586 (libdmtx: dmtxRegionFindNextDeterministic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-586) · [Адаптер LMX: image.lm2:653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-653)


<a id="method-capi_a9b465d6566b0973"></a>
## `dmtxRegionScanPixel`

Сканируйте отдельный пиксель на наличие края штрих-кода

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

**Результат:** Обнаруженный регион (если есть)

**Форма вызова [`dmtxRegionScanPixel`](../image.lm2#L562):**

```lm2
image\barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
```

**Реализация C:** [dmtxregion.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-147)

Источник: [dmtxregion.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-140) · [dmtx.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-552) · [dmtx.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-552)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:587 (libdmtx: dmtxRegionScanPixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-552)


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

**Форма вызова [`dmtxRegionUpdateCorners`](../image.lm2#L621):**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
```

**Реализация C:** [dmtxregion.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-427)

Источник: [dmtx.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-609) · [dmtx.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-609)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:588 (libdmtx: dmtxRegionUpdateCorners)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-609)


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

**Форма вызова [`dmtxRegionUpdateXfrms`](../image.lm2#L604):**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
```

**Реализация C:** [dmtxregion.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-530)

Источник: [dmtx.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-597) · [dmtx.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-597)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:590 (libdmtx: dmtxRegionUpdateXfrms)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-597)


<a id="method-capi_c04bec1efa55465d"></a>
## `dmtxSymbolModuleStatus`

dmtxsymbol.c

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

**Нативный результат:** `int`.

**Форма вызова [`dmtxSymbolModuleStatus`](../image.lm2#L901):**

```lm2
image\barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
```

<details>
<summary>Подробности из документации библиотеки</summary>

получает строку символа и столбец и возвращает статус. DmtxModuleOn / !DmtxModuleOn (DmtxModuleOff) DmtxModuleAssigned DmtxModuleVisited DmtxModuleData / !DmtxModuleData (DmtxModuleAlignment) строка и столбец выражаются в координатах символа, поэтому (0,0)  — пересечение "L"

</details>

**Реализация C:** [dmtxplacemod.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=ru#line-26)

Источник: [dmtxplacemod.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=ru#line-17) · [dmtx.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-641) · [Адаптер LMX: image.lm2:891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-891) · [dmtx.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-642) · [Адаптер LMX: image.lm2:891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-891) · [dmtx.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-642) · [Адаптер LMX: image.lm2:891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-891)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:642 (libdmtx: dmtxSymbolModuleStatus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-642) · [Адаптер LMX: image.lm2:891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-891)


<a id="method-capi_47222952ff8675e3"></a>
## `dmtxTimeAdd`

Добавьте миллисекунды ко времени t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `DmtxTime` | Исходное значение времени. † |
| `msec` | `long` | Прибавляемый интервал времени в миллисекундах. † |

**Тип результата LMX:** `DmtxTime`.

```c
extern DmtxTime dmtxTimeAdd ( DmtxTime t , long msec )
```

**Результат:** Скорректированное время

**Форма вызова [`dmtxTimeAdd`](../image.lm2#L425):**

```lm2
image\barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
```

**Реализация C:** [dmtxtime.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-109)

Источник: [dmtxtime.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-102) · [dmtx.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-555) · [Адаптер LMX: image.lm2:416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-416) · [dmtx.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-555) · [Адаптер LMX: image.lm2:416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-416)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:555 (libdmtx: dmtxTimeAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-555) · [Адаптер LMX: image.lm2:416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-416)


<a id="method-capi_349fde8f40c73756"></a>
## `dmtxTimeExceeded`

Определить, превышен ли полученный timeout

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `timeout` | `DmtxTime` | Предельный момент времени для сравнения с текущим временем. † |

**Тип результата LMX:** `int`.

```c
extern int dmtxTimeExceeded ( DmtxTime timeout )
```

**Результат:** 1 (правда) | 0 (ложь)

**Форма вызова [`dmtxTimeExceeded`](../image.lm2#L247):**

```lm2
image\barcode\libdmtx\dmtxTimeExceeded(input_timeout)
```

<a id="worked-capi_349fde8f40c73756"></a>
**Пример на LMX · `dmtxTimeExceeded`**

Сверим ответ `dmtxTimeExceeded` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image\barcode\libdmtx\dmtxTimeExceeded(timeout)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [dmtxtime.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-138)

Источник: [dmtxtime.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-132) · [dmtx.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-240) · [dmtx.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-240)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:556 (libdmtx: dmtxTimeExceeded)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-240)


<a id="method-capi_df5e28a86cfddacc"></a>
## `dmtxTimeNow`

dmtxtime.c

### Аргументы

Без аргументов.

**Тип результата LMX:** `DmtxTime`.

```c
extern DmtxTime dmtxTimeNow ( void )
```

**Нативный результат:** `DmtxTime`.

**Форма вызова [`dmtxTimeNow`](../image.lm2#L1074):**

```lm2
image\barcode\libdmtx\dmtxTimeNow()
```

**Реализация C — варианты исходников:** [dmtxtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-30) · [dmtxtime.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-56) · [dmtxtime.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-85)

Источник: [dmtx.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:1068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1068) · [dmtx.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:1068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1068)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:554 (libdmtx: dmtxTimeNow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:1068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1068)


<a id="method-capi_452f2bfc5acdc409"></a>
## `dmtxVector2Add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vOut` | `@DmtxVector2` | Целевой вектор для результата операции. † |
| `v1` | `const: @DmtxVector2` | Первый вектор-слагаемое. † |
| `v2` | `const: @DmtxVector2` | Второй вектор-слагаемое. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Add ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2Add`](../image.lm2#L1015):**

```lm2
image\barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-35)

Источник: [dmtx.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-610) · [Адаптер LMX: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007) · [dmtx.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-610) · [Адаптер LMX: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:610 (libdmtx: dmtxVector2Add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-610) · [Адаптер LMX: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007)


<a id="method-capi_91c7ef2a7ef6cfcf"></a>
## `dmtxVector2AddTo`

dmtxvector2.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v1` | `@DmtxVector2` | Первый вектор-слагаемое. † |
| `v2` | `const: @DmtxVector2` | Второй вектор-слагаемое. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2AddTo ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2AddTo`](../image.lm2#L982):**

```lm2
image\barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-22)

Источник: [dmtx.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-608) · [Адаптер LMX: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974) · [dmtx.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-609) · [Адаптер LMX: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974) · [dmtx.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-609) · [Адаптер LMX: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:609 (libdmtx: dmtxVector2AddTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-609) · [Адаптер LMX: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974)


<a id="method-capi_c7c79190f6c24956"></a>
## `dmtxVector2Cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v1` | `const: @DmtxVector2` | Первый вектор плоского векторного произведения. † |
| `v2` | `const: @DmtxVector2` | Второй вектор плоского векторного произведения. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxVector2Cross ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxVector2Cross`](../image.lm2#L1147):**

```lm2
image\barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-97)

Источник: [dmtx.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-615) · [Адаптер LMX: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141) · [dmtx.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-615) · [Адаптер LMX: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:615 (libdmtx: dmtxVector2Cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-615) · [Адаптер LMX: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141)


<a id="method-capi_0bf5c967c78049b2"></a>
## `dmtxVector2Dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v1` | `const: @DmtxVector2` | Первый вектор скалярного произведения. † |
| `v2` | `const: @DmtxVector2` | Второй вектор скалярного произведения. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxVector2Dot ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxVector2Dot`](../image.lm2#L1153):**

```lm2
image\barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-126)

Источник: [dmtx.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141) · [dmtx.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:617 (libdmtx: dmtxVector2Dot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141)


<a id="method-capi_8ce0865f63ab68ef"></a>
## `dmtxVector2Mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: @DmtxVector2` | Вектор, для которого вычисляется длина, нормализованное или масштабированное значение. † |

**Тип результата LMX:** `double`.

```c
extern double dmtxVector2Mag ( const DmtxVector2 * v )
```

**Нативный результат:** `double`.

**Форма вызова [`dmtxVector2Mag`](../image.lm2#L1162):**

```lm2
image\barcode\libdmtx\dmtxVector2Mag(input_v)
```

**Реализация C:** [dmtxvector2.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-136)

Источник: [dmtx.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1157) · [dmtx.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1157)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:618 (libdmtx: dmtxVector2Mag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1157)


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

**Форма вызова [`dmtxVector2Norm`](../image.lm2#L1136):**

```lm2
image\barcode\libdmtx\dmtxVector2Norm(input_v)
```

<a id="worked-capi_9dba7c51be2d0216"></a>
**Пример на LMX · `dmtxVector2Norm`**

Вектор edge идёт вдоль стороны штрихкода и имеет координаты 3 и 4. Приведём его длину к единице.

```lm2
double: original := image\barcode\libdmtx\dmtxVector2Norm(edge)
int: usable := original > 0.0
```

Функция вернёт прежнюю длину 5. В самом векторе останутся координаты 0,6 и 0,8.

**Реализация C:** [dmtxvector2.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-107)

Источник: [dmtx.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1131) · [dmtx.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1131)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:616 (libdmtx: dmtxVector2Norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1131)


<a id="method-capi_665ebd17ac428e67"></a>
## `dmtxVector2Scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vOut` | `@DmtxVector2` | Целевой вектор для результата операции. † |
| `v` | `const: @DmtxVector2` | Вектор, для которого вычисляется длина, нормализованное или масштабированное значение. † |
| `s` | `double` | Скалярный множитель вектора. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Scale ( DmtxVector2 * vOut , const DmtxVector2 * v , double s )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2Scale`](../image.lm2#L1002):**

```lm2
image\barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
```

**Реализация C:** [dmtxvector2.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-85)

Источник: [dmtx.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-614) · [Адаптер LMX: image.lm2:993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-993) · [dmtx.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-614) · [Адаптер LMX: image.lm2:993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-993)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:614 (libdmtx: dmtxVector2Scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-614) · [Адаптер LMX: image.lm2:993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-993)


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

**Форма вызова [`dmtxVector2ScaleBy`](../image.lm2#L927):**

```lm2
image\barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
```

**Реализация C:** [dmtxvector2.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-72)

Источник: [dmtx.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-920) · [dmtx.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-920)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:613 (libdmtx: dmtxVector2ScaleBy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-920)


<a id="method-capi_695b6186a4d543bb"></a>
## `dmtxVector2Sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vOut` | `@DmtxVector2` | Целевой вектор для результата операции. † |
| `v1` | `const: @DmtxVector2` | Уменьшаемый вектор. † |
| `v2` | `const: @DmtxVector2` | Вычитаемый вектор. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2Sub ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2Sub`](../image.lm2#L1022):**

```lm2
image\barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-60)

Источник: [dmtx.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-612) · [Адаптер LMX: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007) · [dmtx.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-612) · [Адаптер LMX: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:612 (libdmtx: dmtxVector2Sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-612) · [Адаптер LMX: image.lm2:1007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007)


<a id="method-capi_f50f96545e23eaa0"></a>
## `dmtxVector2SubFrom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v1` | `@DmtxVector2` | Уменьшаемый вектор. † |
| `v2` | `const: @DmtxVector2` | Вычитаемый вектор. † |

**Тип результата LMX:** `@DmtxVector2`.

```c
extern DmtxVector2 * dmtxVector2SubFrom ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Нативный результат:** `DmtxVector2 *`.

**Форма вызова [`dmtxVector2SubFrom`](../image.lm2#L988):**

```lm2
image\barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-47)

Источник: [dmtx.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-611) · [Адаптер LMX: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974) · [dmtx.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-611) · [Адаптер LMX: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:611 (libdmtx: dmtxVector2SubFrom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-611) · [Адаптер LMX: image.lm2:974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974)


<a id="method-capi_55b1ffb777e83f32"></a>
## `dmtxVersion`

Используйте #include, чтобы объединить отдельные исходные файлы .c в один объединенный файл во время предварительной обработки. Это позволяет организовать проект в файлах с одинаковой функциональностью, сохраняя при этом чистое namespace. В частности, внутренние function могут быть статическими без потери возможности доступа к ним "externally" из других исходных файлов в этом списке.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@char`.

```c
extern char * dmtxVersion ( void )
```

**Нативный результат:** `char *`.

**Форма вызова [`dmtxVersion`](../image.lm2#L1096):**

```lm2
image\barcode\libdmtx\dmtxVersion()
```

<a id="worked-capi_55b1ffb777e83f32"></a>
**Пример на LMX · `dmtxVersion`**

Сохраним адрес, возвращённый `dmtxVersion`, и проверим его перед обращением к данным.

```lm2
@char: address := image\barcode\libdmtx\dmtxVersion()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [dmtx.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-89)

Источник: [dmtx.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-55) · [dmtx.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-657) · [Адаптер LMX: image.lm2:1087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1087)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:657 (libdmtx: dmtxVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-657) · [Адаптер LMX: image.lm2:1087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1087)


<a id="method-capi_b51ca44463021d88"></a>
## `getSizeIdxFromSymbolDimension`

Получить index символа из строк и столбцов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rows` | `int` | Количество строк модулей символа. † |
| `cols` | `int` | Количество столбцов модулей символа. † |

**Тип результата LMX:** `int`.

```c
extern int getSizeIdxFromSymbolDimension ( int rows , int cols )
```

**Результат:** Значение sizeIdx

**Форма вызова [`getSizeIdxFromSymbolDimension`](../image.lm2#L284):**

```lm2
image\barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
```

**Реализация C:** [dmtxsymbol.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-26)

Источник: [dmtxsymbol.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-19) · [dmtx.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-645) · [Адаптер LMX: image.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-276) · [dmtx.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-645) · [Адаптер LMX: image.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-276)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:645 (libdmtx: getSizeIdxFromSymbolDimension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-645) · [Адаптер LMX: image.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-276)
