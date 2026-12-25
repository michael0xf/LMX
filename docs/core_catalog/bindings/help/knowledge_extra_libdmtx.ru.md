# knowledge_extra:libdmtx — справка по методам

Закреплённая версия исходников: `0.7.9 snapshot`. Лицензия: BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `dmtxVector2Mag`

На изображении конец ребра смещён от начала на 3 пикселя вправо и на 4 вниз. Зададим этот вектор двумя компонентами.

```lm2
EdgeLength:
    const: edge :@image.barcode\libdmtx\DmtxVector2
    return: double
    run:
        return: image.barcode\libdmtx\dmtxVector2Mag(edge)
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

**Форма вызова [`dmtxByteListBuild`](../image.lm2#L491):**

```lm2
image.barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
```

**Реализация C:** [dmtxbytelist.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-21)

Источник: [dmtx.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-647) · [LMX adapter: image.lm2:483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-483) · [dmtx.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-648) · [LMX adapter: image.lm2:483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-483) · [dmtx.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-648) · [LMX adapter: image.lm2:483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-483)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxByteListClear`](../image.lm2#L1086):**

```lm2
image.barcode\libdmtx\dmtxByteListClear(input_list)
```

**Реализация C:** [dmtxbytelist.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-56)

Источник: [dmtx.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-650) · [LMX adapter: image.lm2:1082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1082) · [dmtx.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-650) · [LMX adapter: image.lm2:1082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1082)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxByteListCopy`](../image.lm2#L478):**

```lm2
image.barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
```

**Реализация C:** [dmtxbytelist.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-77)

Источник: [dmtx.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-652) · [LMX adapter: image.lm2:470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-470) · [dmtx.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-652) · [LMX adapter: image.lm2:470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-470)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxByteListHasCapacity`](../image.lm2#L1078):**

```lm2
image.barcode\libdmtx\dmtxByteListHasCapacity(input_list)
```

<a id="worked-capi_be0ed761f58da80f"></a>
**Пример на LMX · `dmtxByteListHasCapacity`**

Соберём входные данные для `dmtxByteListHasCapacity` в одном описании метода.

```lm2
ReadDmtxByteListHasCapacity:
    list :@image.barcode\libdmtx\DmtxByteList
    return: image.barcode\libdmtx\DmtxBoolean
    run:
        return: image.barcode\libdmtx\dmtxByteListHasCapacity(list)
```

При вызове `run` получим значение типа `DmtxBoolean`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [dmtxbytelist.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-67)

Источник: [dmtx.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-651) · [LMX adapter: image.lm2:1073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1073) · [dmtx.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-651) · [LMX adapter: image.lm2:1073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1073)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxByteListInit`](../image.lm2#L442):**

```lm2
image.barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
```

**Реализация C:** [dmtxbytelist.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-37)

Источник: [dmtx.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-649) · [LMX adapter: image.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-432) · [dmtx.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-649) · [LMX adapter: image.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-432)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxByteListPop`](../image.lm2#L454):**

```lm2
image.barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
```

**Реализация C:** [dmtxbytelist.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-119)

Источник: [dmtx.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-654) · [LMX adapter: image.lm2:447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-447) · [dmtx.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-654) · [LMX adapter: image.lm2:447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-447)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxByteListPrint`](../image.lm2#L465):**

```lm2
image.barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
```

**Реализация C:** [dmtxbytelist.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-131)

Источник: [dmtx.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-655) · [LMX adapter: image.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-459) · [dmtx.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-655) · [LMX adapter: image.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-459)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxByteListPush`](../image.lm2#L427):**

```lm2
image.barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
```

**Реализация C:** [dmtxbytelist.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-101)

Источник: [dmtx.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-653) · [LMX adapter: image.lm2:419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-419) · [dmtx.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-653) · [LMX adapter: image.lm2:419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-419)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeCreate`](../image.lm2#L770):**

```lm2
image.barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Инициализировать структуру декодирования со значениями по умолчанию

</details>

**Реализация C:** [dmtxdecode.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-28)

Источник: [dmtxdecode.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-19) · [dmtx.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-570) · [LMX adapter: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-761) · [dmtx.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-571) · [LMX adapter: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-761) · [dmtx.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-571) · [LMX adapter: image.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-761)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeCreateDiagnostic`](../image.lm2#L667):**

```lm2
image.barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
```

**Реализация C:** [dmtxdecode.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-492)

Источник: [dmtx.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-580) · [LMX adapter: image.lm2:656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-656) · [dmtx.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-580) · [LMX adapter: image.lm2:656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-656)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeDestroy`](../image.lm2#L1146):**

```lm2
image.barcode\libdmtx\dmtxDecodeDestroy(input_dec)
```

**Реализация C:** [dmtxdecode.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-73)

Источник: [dmtxdecode.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-67) · [dmtx.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-572) · [LMX adapter: image.lm2:1139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1139) · [dmtx.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-572) · [LMX adapter: image.lm2:1139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1139)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeGetCache`](../image.lm2#L548):**

```lm2
image.barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
```

**Реализация C:** [dmtxdecode.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-205)

Источник: [dmtxdecode.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-197) · [dmtx.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-575) · [LMX adapter: image.lm2:538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-538) · [dmtx.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-575) · [LMX adapter: image.lm2:538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-538)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeGetPixelValue`](../image.lm2#L564):**

```lm2
image.barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
```

**Реализация C:** [dmtxdecode.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-228)

Источник: [dmtx.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-576) · [LMX adapter: image.lm2:553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-553) · [dmtx.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-576) · [LMX adapter: image.lm2:553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-553)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeGetProp`](../image.lm2#L505):**

```lm2
image.barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
```

<a id="worked-capi_13f85e5700306751"></a>
**Пример на LMX · `dmtxDecodeGetProp`**

Сверим ответ `dmtxDecodeGetProp` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image.barcode\libdmtx\dmtxDecodeGetProp(dec prop)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [dmtxdecode.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-159)

Источник: [dmtxdecode.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-152) · [dmtx.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-574) · [LMX adapter: image.lm2:496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-496) · [dmtx.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-574) · [LMX adapter: image.lm2:496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-496)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeMatrixRegion`](../image.lm2#L610):**

```lm2
image.barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
```

**Реализация C:** [dmtxdecode.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-331)

Источник: [dmtxdecode.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-323) · [dmtx.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-577) · [LMX adapter: image.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-598) · [dmtx.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-577) · [LMX adapter: image.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-598)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeMosaicRegion`](../image.lm2#L620):**

```lm2
image.barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
```

**Реализация C:** [dmtxdecode.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-428)

Источник: [dmtxdecode.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-420) · [dmtx.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-579) · [LMX adapter: image.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-598) · [dmtx.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-579) · [LMX adapter: image.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-598)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodePopulatedArray`](../image.lm2#L414):**

```lm2
image.barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Вам следует повторно воздействовать на сообщение с результатом этого вызова, поскольку результат NULL означает, что сообщение освобождается и больше не должно использоваться.
пример: сообщение = dmtxDecodePopulatedArray (sizeidx, сообщение, исправление);

</details>

**Реализация C:** [dmtxdecode.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-382)

Источник: [dmtxdecode.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-371) · [dmtx.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-578) · [LMX adapter: image.lm2:402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-402) · [dmtx.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-578) · [LMX adapter: image.lm2:402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-402)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDecodeSetProp`](../image.lm2#L520):**

```lm2
image.barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
```

**Реализация C:** [dmtxdecode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-96)

Источник: [dmtxdecode.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-88) · [dmtx.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-573) · [LMX adapter: image.lm2:510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-510) · [dmtx.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-573) · [LMX adapter: image.lm2:510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-510)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDistanceAlongRay2`](../image.lm2#L1006):**

```lm2
image.barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
```

**Реализация C:** [dmtxvector2.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-161)

Источник: [dmtx.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-620) · [LMX adapter: image.lm2:999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-999) · [dmtx.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-620) · [LMX adapter: image.lm2:999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-999)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxDistanceFromRay2`](../image.lm2#L1012):**

```lm2
image.barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
```

<a id="worked-capi_9bf6be919f125d2d"></a>
**Пример на LMX · `dmtxDistanceFromRay2`**

Измерим отклонение результата `dmtxDistanceFromRay2` от опорного значения `reference`.

```lm2
double:
    observed := image.barcode\libdmtx\dmtxDistanceFromRay2(r q)
    difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [dmtxvector2.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-146)

Источник: [dmtx.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-619) · [LMX adapter: image.lm2:999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-999) · [dmtx.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-619) · [LMX adapter: image.lm2:999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-999)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxEncodeCreate`](../image.lm2#L1056):**

```lm2
image.barcode\libdmtx\dmtxEncodeCreate()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Инициализировать структуру кодирования со значениями по умолчанию

</details>

**Реализация C:** [dmtxencode.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-29)

Источник: [dmtxencode.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-24) · [dmtx.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-558) · [LMX adapter: image.lm2:1049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1049) · [dmtx.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-559) · [LMX adapter: image.lm2:1049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1049)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxEncodeDataMatrix`](../image.lm2#L728):**

```lm2
image.barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
```

Источник: [dmtx.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-564) · [LMX adapter: image.lm2:717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-717) · [dmtx.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-564) · [LMX adapter: image.lm2:717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-717)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)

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
        input :[]char "box-42\0"
        encoder :@image.barcode\libdmtx\DmtxEncode image.barcode\dmtxEncodeCreate()
        standard.assert(encoder != 0)
        standard.assert(image.barcode\dmtxEncodeDataMatrix(encoder, 6, (cast: (@uchar) @input[0]), knowledge_extra_libdmtx.DmtxFalse()) = knowledge_extra_libdmtx.DmtxPass())
        decoder :@image.barcode\libdmtx\DmtxDecode image.barcode\dmtxDecodeCreate(encoder\image, 1)
        standard.assert(decoder != 0)
        limit :image.barcode\libdmtx\DmtxTime image.barcode\dmtxTimeAdd(image.barcode\dmtxTimeNow(), 2000)
        region :@image.barcode\libdmtx\DmtxRegion image.barcode\dmtxRegionFindNext(decoder, @limit)
        standard.assert(region != 0)
        message :@image.barcode\libdmtx\DmtxMessage image.barcode\dmtxDecodeMatrixRegion(decoder, region, knowledge_extra_libdmtx.DmtxUndefined())
        standard.assert(message != 0 && message\outputIdx = 6 && standard.memcmp(message\output, @input[0], 6) = 0)
        standard.assert(image.barcode\dmtxMessageDestroy(@message) = knowledge_extra_libdmtx.DmtxPass())
        standard.assert(image.barcode\dmtxRegionDestroy(@region) = knowledge_extra_libdmtx.DmtxPass())
        standard.assert(image.barcode\dmtxDecodeDestroy(@decoder) = knowledge_extra_libdmtx.DmtxPass())
        standard.assert(image.barcode\dmtxEncodeDestroy(@encoder) = knowledge_extra_libdmtx.DmtxPass())
        standard.puts("Data Matrix: box-42")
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

**Форма вызова [`dmtxEncodeDataMosaic`](../image.lm2#L712):**

```lm2
image.barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
```

<details>
<summary>Подробности из документации библиотеки</summary>

1) подсчитайте, сколько кодовых слов потребуется для кодирования всего этого 2) возьмите максимальное количество N количества кодовых слов, разделенное на 3
3) , используя минимальный размер символа, который может вместить N кодовых слов:
4) создайте несколько штрих-кодов с итерациями увеличения количества входных кодовых слов, пока не зайдете слишком далеко. 5) если кодовые слова остаются после заполнения штрих-кодов R, G и B, вернитесь к 3 и попробуйте использовать следующий больший размер 6) возьмите 3 разные созданные вами изображения и запишите новый штрих-код

</details>

**Реализация C:** [dmtxencode.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-282)

Источник: [dmtxencode.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-263) · [dmtx.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-568) · [LMX adapter: image.lm2:701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-701) · [dmtx.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-568) · [LMX adapter: image.lm2:701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-701)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxEncodeDestroy`](../image.lm2#L1158):**

```lm2
image.barcode\libdmtx\dmtxEncodeDestroy(input_enc)
```

**Реализация C:** [dmtxencode.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-67)

Источник: [dmtxencode.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-61) · [dmtx.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-560) · [LMX adapter: image.lm2:1151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1151) · [dmtx.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-560) · [LMX adapter: image.lm2:1151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1151)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxEncodeGetProp`](../image.lm2#L681):**

```lm2
image.barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
```

<a id="worked-capi_95e595b61076b3d5"></a>
**Пример на LMX · `dmtxEncodeGetProp`**

Сверим ответ `dmtxEncodeGetProp` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image.barcode\libdmtx\dmtxEncodeGetProp(enc prop)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [dmtxencode.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-144)

Источник: [dmtxencode.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-137) · [dmtx.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-562) · [LMX adapter: image.lm2:672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-672) · [dmtx.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-562) · [LMX adapter: image.lm2:672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-672)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxEncodeSetProp`](../image.lm2#L696):**

```lm2
image.barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
```

**Реализация C:** [dmtxencode.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-96)

Источник: [dmtxencode.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-88) · [dmtx.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-561) · [LMX adapter: image.lm2:686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-686) · [dmtx.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-561) · [LMX adapter: image.lm2:686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-686)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxGetBlockDataSize`](../image.lm2#L268):**

```lm2
image.barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
```

<a id="worked-capi_1ae0e69ff7a5d2c0"></a>
**Пример на LMX · `dmtxGetBlockDataSize`**

Сравним результат `dmtxGetBlockDataSize` с порогом 16, включая саму границу.

```lm2
int:
    measured := image.barcode\libdmtx\dmtxGetBlockDataSize(sizeIdx blockIdx)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [dmtxsymbol.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-148)

Источник: [dmtxsymbol.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-141) · [dmtx.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-644) · [LMX adapter: image.lm2:260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-260) · [dmtx.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-644) · [LMX adapter: image.lm2:260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-260)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxGetSymbolAttribute`](../image.lm2#L244):**

```lm2
image.barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
```

**Реализация C:** [dmtxsymbol.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-47)

Источник: [dmtxsymbol.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-40) · [dmtx.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-643) · [LMX adapter: image.lm2:236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-236) · [dmtx.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-643) · [LMX adapter: image.lm2:236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-236)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


<a id="method-capi_42365e4ea50f203a"></a>
## `dmtxHasReaderProgramming`

### Аргументы

Без аргументов.

**Тип результата LMX:** `DmtxBoolean`.

```c
extern DmtxBoolean dmtxHasReaderProgramming ( void )
```

**Нативный результат:** `DmtxBoolean`.

**Форма вызова [`dmtxHasReaderProgramming`](../image.lm2#L1037):**

```lm2
image.barcode\libdmtx\dmtxHasReaderProgramming()
```

**Реализация C:** [dmtx.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-95)

Источник: [dmtx.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-658) · [LMX adapter: image.lm2:1032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1032)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageContainsFloat`](../image.lm2#L743):**

```lm2
image.barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
```

**Реализация C:** [dmtximage.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-387)

Источник: [dmtximage.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-379) · [dmtx.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-606) · [LMX adapter: image.lm2:733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-733) · [dmtx.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-606) · [LMX adapter: image.lm2:733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-733)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageContainsInt`](../image.lm2#L827):**

```lm2
image.barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
```

**Реализация C:** [dmtximage.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-368)

Источник: [dmtximage.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-359) · [dmtx.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-605) · [LMX adapter: image.lm2:816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-816) · [dmtx.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-605) · [LMX adapter: image.lm2:816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-816)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageCreate`](../image.lm2#L1028):**

```lm2
image.barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
```

<details>
<summary>Подробности из документации библиотеки</summary>

XXX

</details>

**Реализация C:** [dmtximage.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-63)

Источник: [dmtximage.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-57) · [dmtx.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-596) · [LMX adapter: image.lm2:1017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1017) · [dmtx.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-597) · [LMX adapter: image.lm2:1017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1017) · [dmtx.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-597) · [LMX adapter: image.lm2:1017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1017)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageDestroy`](../image.lm2#L1170):**

```lm2
image.barcode\libdmtx\dmtxImageDestroy(input_img)
```

**Реализация C:** [dmtximage.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-151)

Источник: [dmtximage.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-145) · [dmtx.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-598) · [LMX adapter: image.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1163)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageGetByteOffset`](../image.lm2#L811):**

```lm2
image.barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
```

**Реализация C:** [dmtximage.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-255)

Источник: [dmtximage.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-247) · [dmtx.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-602) · [LMX adapter: image.lm2:801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-801) · [dmtx.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-602) · [LMX adapter: image.lm2:801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-801)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageGetPixelValue`](../image.lm2#L858):**

```lm2
image.barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
```

**Реализация C:** [dmtximage.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-274)

Источник: [dmtx.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-603) · [LMX adapter: image.lm2:847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-847) · [dmtx.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-603) · [LMX adapter: image.lm2:847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-847)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageGetProp`](../image.lm2#L757):**

```lm2
image.barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
```

<a id="worked-capi_dbf5a3fce9eee00e"></a>
**Пример на LMX · `dmtxImageGetProp`**

Сверим ответ `dmtxImageGetProp` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image.barcode\libdmtx\dmtxImageGetProp(img prop)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [dmtximage.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-216)

Источник: [dmtximage.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-210) · [dmtx.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-601) · [LMX adapter: image.lm2:748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-748) · [dmtx.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-601) · [LMX adapter: image.lm2:748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-748)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageSetChannel`](../image.lm2#L783):**

```lm2
image.barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
```

**Реализация C:** [dmtximage.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-168)

Источник: [dmtx.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-599) · [LMX adapter: image.lm2:775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-775) · [dmtx.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-599) · [LMX adapter: image.lm2:775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-775)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageSetPixelValue`](../image.lm2#L842):**

```lm2
image.barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
```

**Реализация C:** [dmtximage.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-319)

Источник: [dmtx.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-604) · [LMX adapter: image.lm2:832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-832) · [dmtx.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-604) · [LMX adapter: image.lm2:832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-832)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxImageSetProp`](../image.lm2#L797):**

```lm2
image.barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
```

**Реализация C:** [dmtximage.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-190)

Источник: [dmtximage.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-184) · [dmtx.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-600) · [LMX adapter: image.lm2:787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-787) · [dmtx.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-600) · [LMX adapter: image.lm2:787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-787)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3Copy`](../image.lm2#L181):**

```lm2
image.barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Копировать содержимое матрицы

</details>

**Реализация C:** [dmtxmatrix3.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-24)

Источник: [dmtxmatrix3.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-17) · [dmtx.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-624) · [LMX adapter: image.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-174) · [dmtx.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-625) · [LMX adapter: image.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-174)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3Identity`](../image.lm2#L212):**

```lm2
image.barcode\libdmtx\dmtxMatrix3Identity(input_m)
```

**Реализация C:** [dmtxmatrix3.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-49)

Источник: [dmtxmatrix3.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-29) · [dmtx.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-626) · [LMX adapter: image.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-205)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3LineSkewSide`](../image.lm2#L351):**

```lm2
image.barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
```

**Реализация C:** [dmtxmatrix3.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-232)

Источник: [dmtxmatrix3.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-223) · [dmtx.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-633) · [LMX adapter: image.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-341) · [dmtx.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-633) · [LMX adapter: image.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-341)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3LineSkewSideInv`](../image.lm2#L361):**

```lm2
image.barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
```

**Реализация C:** [dmtxmatrix3.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-251)

Источник: [dmtxmatrix3.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-242) · [dmtx.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-634) · [LMX adapter: image.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-341) · [dmtx.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-634) · [LMX adapter: image.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-341)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3LineSkewTop`](../image.lm2#L373):**

```lm2
image.barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
```

**Реализация C:** [dmtxmatrix3.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-194)

Источник: [dmtxmatrix3.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-167) · [dmtx.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-631) · [LMX adapter: image.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-341) · [dmtx.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-631) · [LMX adapter: image.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-341)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3LineSkewTopInv`](../image.lm2#L383):**

```lm2
image.barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
```

**Реализация C:** [dmtxmatrix3.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-213)

Источник: [dmtxmatrix3.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-204) · [dmtx.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-632) · [LMX adapter: image.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-341) · [dmtx.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-632) · [LMX adapter: image.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-341)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3Multiply`](../image.lm2#L201):**

```lm2
image.barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
```

**Реализация C:** [dmtxmatrix3.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-269)

Источник: [dmtxmatrix3.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-261) · [dmtx.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-635) · [LMX adapter: image.lm2:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-193) · [dmtx.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-635) · [LMX adapter: image.lm2:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-193)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3MultiplyBy`](../image.lm2#L189):**

```lm2
image.barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
```

**Реализация C:** [dmtxmatrix3.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-292)

Источник: [dmtxmatrix3.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-285) · [dmtx.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-636) · [LMX adapter: image.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-174) · [dmtx.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-636) · [LMX adapter: image.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-174)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3Print`](../image.lm2#L219):**

```lm2
image.barcode\libdmtx\dmtxMatrix3Print(input_m)
```

<a id="worked-capi_a127f70923637aac"></a>
**Пример на LMX · `dmtxMatrix3Print`**

Посчитаем вызовы `dmtxMatrix3Print` при обработке очередного элемента.

```lm2
if: hasItem
    image.barcode\libdmtx\dmtxMatrix3Print(m)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [dmtxmatrix3.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-349)

Источник: [dmtxmatrix3.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-343) · [dmtx.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-639) · [LMX adapter: image.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-205) · [dmtx.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-639) · [LMX adapter: image.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-205)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3Rotate`](../image.lm2#L294):**

```lm2
image.barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
```

**Реализация C:** [dmtxmatrix3.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-105)

Источник: [dmtxmatrix3.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-85) · [dmtx.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-628) · [LMX adapter: image.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-285) · [dmtx.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-628) · [LMX adapter: image.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-285)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3Scale`](../image.lm2#L322):**

```lm2
image.barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
```

**Реализация C:** [dmtxmatrix3.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-141)

Источник: [dmtxmatrix3.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-119) · [dmtx.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-629) · [LMX adapter: image.lm2:312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-312) · [dmtx.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-629) · [LMX adapter: image.lm2:312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-312)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3Shear`](../image.lm2#L308):**

```lm2
image.barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
```

**Реализация C:** [dmtxmatrix3.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-160)

Источник: [dmtxmatrix3.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-148) · [dmtx.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-630) · [LMX adapter: image.lm2:299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-299) · [dmtx.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-630) · [LMX adapter: image.lm2:299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-299)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3Translate`](../image.lm2#L336):**

```lm2
image.barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
```

**Реализация C:** [dmtxmatrix3.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-78)

Источник: [dmtxmatrix3.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-57) · [dmtx.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-627) · [LMX adapter: image.lm2:326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-326) · [dmtx.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-627) · [LMX adapter: image.lm2:326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-326)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3VMultiply`](../image.lm2#L914):**

```lm2
image.barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
```

**Реализация C:** [dmtxmatrix3.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-308)

Источник: [dmtxmatrix3.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-300) · [dmtx.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-637) · [LMX adapter: image.lm2:904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-904)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMatrix3VMultiplyBy`](../image.lm2#L887):**

```lm2
image.barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
```

**Реализация C:** [dmtxmatrix3.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-332)

Источник: [dmtxmatrix3.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-325) · [dmtx.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-638) · [LMX adapter: image.lm2:878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-878)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMessageCreate`](../image.lm2#L280):**

```lm2
image.barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделить memory для сообщения

</details>

**Реализация C:** [dmtxmessage.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-24)

Источник: [dmtxmessage.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-17) · [dmtx.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-592) · [LMX adapter: image.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-272) · [dmtx.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-593) · [LMX adapter: image.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-272) · [dmtx.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-593) · [LMX adapter: image.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-272)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxMessageDestroy`](../image.lm2#L1182):**

```lm2
image.barcode\libdmtx\dmtxMessageDestroy(input_msg)
```

**Реализация C:** [dmtxmessage.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-81)

Источник: [dmtxmessage.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-75) · [dmtx.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-594) · [LMX adapter: image.lm2:1175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1175) · [dmtx.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-594) · [LMX adapter: image.lm2:1175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1175)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxPointAlongRay2`](../image.lm2#L928):**

```lm2
image.barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
```

**Реализация C:** [dmtxvector2.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-200)

Источник: [dmtx.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-622) · [LMX adapter: image.lm2:919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-919) · [dmtx.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-622) · [LMX adapter: image.lm2:919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-919)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxRay2Intersect`](../image.lm2#L941):**

```lm2
image.barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
```

**Реализация C:** [dmtxvector2.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-180)

Источник: [dmtx.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-621) · [LMX adapter: image.lm2:933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-933) · [dmtx.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-621) · [LMX adapter: image.lm2:933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-933)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxRegionCreate`](../image.lm2#L1098):**

```lm2
image.barcode\libdmtx\dmtxRegionCreate(input_reg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создать копию существующей структуры региона

</details>

**Реализация C:** [dmtxregion.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-26)

Источник: [dmtxregion.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-20) · [dmtx.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-582) · [LMX adapter: image.lm2:1091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1091) · [dmtx.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-583) · [LMX adapter: image.lm2:1091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1091) · [dmtx.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-583) · [LMX adapter: image.lm2:1091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1091)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxRegionDestroy`](../image.lm2#L1194):**

```lm2
image.barcode\libdmtx\dmtxRegionDestroy(input_reg)
```

<a id="worked-capi_447baded7695bb22"></a>
**Пример на LMX · `dmtxRegionDestroy`**

Соберём входные данные для `dmtxRegionDestroy` в одном описании метода.

```lm2
ReadDmtxRegionDestroy:
    reg :@@image.barcode\libdmtx\DmtxRegion
    return: image.barcode\libdmtx\DmtxPassFail
    run:
        return: image.barcode\libdmtx\dmtxRegionDestroy(reg)
```

При вызове `run` получим значение типа `DmtxPassFail`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [dmtxregion.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-45)

Источник: [dmtxregion.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-39) · [dmtx.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-584) · [LMX adapter: image.lm2:1187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1187) · [dmtx.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-584) · [LMX adapter: image.lm2:1187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1187)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxRegionFindNext`](../image.lm2#L651):**

```lm2
image.barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
```

**Реализация C:** [dmtxregion.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-64)

Источник: [dmtxregion.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-57) · [dmtx.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-585) · [LMX adapter: image.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-642)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxRegionFindNextDeterministic`](../image.lm2#L637):**

```lm2
image.barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
```

**Реализация C:** [dmtxregion.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-94)

Источник: [dmtxregion.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-81) · [dmtx.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-586) · [LMX adapter: image.lm2:625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-625)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxRegionScanPixel`](../image.lm2#L534):**

```lm2
image.barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
```

**Реализация C:** [dmtxregion.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-147)

Источник: [dmtxregion.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-140) · [dmtx.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-587) · [LMX adapter: image.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-524) · [dmtx.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-587) · [LMX adapter: image.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-524)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxRegionUpdateCorners`](../image.lm2#L593):**

```lm2
image.barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
```

**Реализация C:** [dmtxregion.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-427)

Источник: [dmtx.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-588) · [LMX adapter: image.lm2:581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-581) · [dmtx.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-588) · [LMX adapter: image.lm2:581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-581)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxRegionUpdateXfrms`](../image.lm2#L576):**

```lm2
image.barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
```

**Реализация C:** [dmtxregion.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-530)

Источник: [dmtx.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-590) · [LMX adapter: image.lm2:569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-569) · [dmtx.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-590) · [LMX adapter: image.lm2:569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-569)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxSymbolModuleStatus`](../image.lm2#L873):**

```lm2
image.barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
```

<details>
<summary>Подробности из документации библиотеки</summary>

получает строку символа и столбец и возвращает статус. DmtxModuleOn / !DmtxModuleOn (DmtxModuleOff) DmtxModuleAssigned DmtxModuleVisited DmtxModuleData / !DmtxModuleData (DmtxModuleAlignment) строка и столбец выражаются в координатах символа, поэтому (0,0)  — пересечение "L"

</details>

**Реализация C:** [dmtxplacemod.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=ru#line-26)

Источник: [dmtxplacemod.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=ru#line-17) · [dmtx.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-641) · [LMX adapter: image.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-863) · [dmtx.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-642) · [LMX adapter: image.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-863) · [dmtx.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-642) · [LMX adapter: image.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-863)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxTimeAdd`](../image.lm2#L397):**

```lm2
image.barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
```

**Реализация C:** [dmtxtime.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-109)

Источник: [dmtxtime.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-102) · [dmtx.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-555) · [LMX adapter: image.lm2:388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-388) · [dmtx.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-555) · [LMX adapter: image.lm2:388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-388)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxTimeExceeded`](../image.lm2#L231):**

```lm2
image.barcode\libdmtx\dmtxTimeExceeded(input_timeout)
```

<a id="worked-capi_349fde8f40c73756"></a>
**Пример на LMX · `dmtxTimeExceeded`**

Сверим ответ `dmtxTimeExceeded` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := image.barcode\libdmtx\dmtxTimeExceeded(timeout)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [dmtxtime.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-138)

Источник: [dmtxtime.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-132) · [dmtx.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-556) · [LMX adapter: image.lm2:224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-224) · [dmtx.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-556) · [LMX adapter: image.lm2:224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-224)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxTimeNow`](../image.lm2#L1046):**

```lm2
image.barcode\libdmtx\dmtxTimeNow()
```

**Реализация C — варианты исходников:** [dmtxtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-30) · [dmtxtime.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-56) · [dmtxtime.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-85)

Источник: [dmtx.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-553) · [LMX adapter: image.lm2:1040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1040) · [dmtx.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-554) · [LMX adapter: image.lm2:1040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1040)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2Add`](../image.lm2#L987):**

```lm2
image.barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-35)

Источник: [dmtx.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-610) · [LMX adapter: image.lm2:979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-979) · [dmtx.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-610) · [LMX adapter: image.lm2:979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-979)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2AddTo`](../image.lm2#L954):**

```lm2
image.barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-22)

Источник: [dmtx.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-608) · [LMX adapter: image.lm2:946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-946) · [dmtx.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-609) · [LMX adapter: image.lm2:946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-946) · [dmtx.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-609) · [LMX adapter: image.lm2:946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-946)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2Cross`](../image.lm2#L1119):**

```lm2
image.barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-97)

Источник: [dmtx.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-615) · [LMX adapter: image.lm2:1113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1113) · [dmtx.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-615) · [LMX adapter: image.lm2:1113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1113)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2Dot`](../image.lm2#L1125):**

```lm2
image.barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-126)

Источник: [dmtx.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-617) · [LMX adapter: image.lm2:1113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1113) · [dmtx.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-617) · [LMX adapter: image.lm2:1113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1113)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2Mag`](../image.lm2#L1134):**

```lm2
image.barcode\libdmtx\dmtxVector2Mag(input_v)
```

**Реализация C:** [dmtxvector2.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-136)

Источник: [dmtx.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-618) · [LMX adapter: image.lm2:1129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1129) · [dmtx.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-618) · [LMX adapter: image.lm2:1129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1129)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2Norm`](../image.lm2#L1108):**

```lm2
image.barcode\libdmtx\dmtxVector2Norm(input_v)
```

<a id="worked-capi_9dba7c51be2d0216"></a>
**Пример на LMX · `dmtxVector2Norm`**

Вектор edge идёт вдоль стороны штрихкода и имеет координаты 3 и 4. Приведём его длину к единице.

```lm2
original :double image.barcode\libdmtx\dmtxVector2Norm(edge)
usable :int (original > 0.0)
```

Функция вернёт прежнюю длину 5. В самом векторе останутся координаты 0,6 и 0,8.

**Реализация C:** [dmtxvector2.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-107)

Источник: [dmtx.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-616) · [LMX adapter: image.lm2:1103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1103) · [dmtx.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-616) · [LMX adapter: image.lm2:1103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1103)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2Scale`](../image.lm2#L974):**

```lm2
image.barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
```

**Реализация C:** [dmtxvector2.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-85)

Источник: [dmtx.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-614) · [LMX adapter: image.lm2:965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-965) · [dmtx.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-614) · [LMX adapter: image.lm2:965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-965)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2ScaleBy`](../image.lm2#L899):**

```lm2
image.barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
```

**Реализация C:** [dmtxvector2.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-72)

Источник: [dmtx.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-613) · [LMX adapter: image.lm2:892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-892) · [dmtx.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-613) · [LMX adapter: image.lm2:892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-892)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2Sub`](../image.lm2#L994):**

```lm2
image.barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-60)

Источник: [dmtx.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-612) · [LMX adapter: image.lm2:979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-979) · [dmtx.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-612) · [LMX adapter: image.lm2:979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-979)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVector2SubFrom`](../image.lm2#L960):**

```lm2
image.barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
```

**Реализация C:** [dmtxvector2.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-47)

Источник: [dmtx.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-611) · [LMX adapter: image.lm2:946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-946) · [dmtx.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-611) · [LMX adapter: image.lm2:946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-946)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`dmtxVersion`](../image.lm2#L1068):**

```lm2
image.barcode\libdmtx\dmtxVersion()
```

<a id="worked-capi_55b1ffb777e83f32"></a>
**Пример на LMX · `dmtxVersion`**

Сохраним адрес, возвращённый `dmtxVersion`, и проверим его перед обращением к данным.

```lm2
address :@char image.barcode\libdmtx\dmtxVersion()
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [dmtx.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-89)

Источник: [dmtx.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-55) · [dmtx.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-657) · [LMX adapter: image.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1059)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)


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

**Форма вызова [`getSizeIdxFromSymbolDimension`](../image.lm2#L256):**

```lm2
image.barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
```

**Реализация C:** [dmtxsymbol.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-26)

Источник: [dmtxsymbol.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-19) · [dmtx.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-645) · [LMX adapter: image.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-248) · [dmtx.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-645) · [LMX adapter: image.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-248)

[По теме: Как QR code и Data Matrix записывают сообщение в клетках](../../../../html/read.html?doc=html/reading/barcodes.ru.md&lang=ru)
