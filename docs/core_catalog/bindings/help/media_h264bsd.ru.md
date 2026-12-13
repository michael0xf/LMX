# media:h264bsd — справка по методам

Закреплённая версия исходников: `42bcb5d753ad86d84903354bf3c68423c28adb7b`. Лицензия: Apache-2.0 AND MIT.

<a id="example"></a>
## Пример на LMX · `h264bsdCountLeadingZeros`

Прочитаем восьмибитное кодовое слово `00000001`. В функцию передадим его значение 1 и длину 8, чтобы сохранить информацию о старших нулях.

```lm2
LeadingZeros:
    return: video\h264bsd\u32
    run:
        video\h264bsd\u32: word := 1
        video\h264bsd\u32: bitCount := 8
        return: video\h264bsd\h264bsdCountLeadingZeros(word bitCount)
```

До первой единицы расположены семь нулей. Та же единица в четырёхбитном слове дала бы три нуля.

[`h264bsdCountLeadingZeros`](#method-capi_d95083c99fbd0633)

## Практические примеры

- [Прочитать три числа из битового потока H.264](#scenario-more_systems_h264_golomb)

## Примеры вызовов

[`h264bsdNumMbPart`](#worked-capi_8c122af9a1d95035) · [`h264bsdPicWidth`](#worked-capi_6d5be7998ad2af01)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_964cfbb9c1c94a4c"></a>
## `abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `i32` | Знаковое целое, модуль которого требуется получить. † |

**Тип результата LMX:** `i32`.

```c
i32 abs ( i32 a )
```

**Нативный результат:** `i32`.

**Форма вызова [`abs`](../video.lm2#L64):**

```lm2
video\h264bsd\abs(input_a)
```

Источник: [h264bsd_util.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-178) · [Адаптер LMX: video.lm2:59](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-59)

**По теме:** [DevDocs: abs (связанная операция C)](https://devdocs.io/c/numeric/math/abs) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_cd69c1cba3d2e1c3"></a>
## `clip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `i32` | Нижняя граница разрешённого интервала значений. † |
| `y` | `i32` | Верхняя граница разрешённого интервала значений. † |
| `z` | `i32` | Значение для ограничения нижней и верхней границами. † |

**Тип результата LMX:** `i32`.

```c
i32 clip ( i32 x , i32 y , i32 z )
```

**Нативный результат:** `i32`.

**Форма вызова [`clip`](../video.lm2#L75):**

```lm2
video\h264bsd\clip(input_x input_y input_z)
```

Источник: [h264bsd_util.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-179) · [Адаптер LMX: video.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-68)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_30389ad9f77b4304"></a>
## `h264bsdActivateParamSets`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `ppsId` | `u32` | Идентификатор набора параметров изображения, выбирающий PPS и связанные параметры последовательности. † |
| `isIdr` | `u32` | Флаг изображения мгновенного обновления декодера, сбрасывающего зависимости от опорных изображений. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdActivateParamSets ( storage_t * pStorage , u32 ppsId , u32 isIdr )
```

**Результат:** HANTRO_OK успех HANTRO_NOK несуществующая или неверная комбинация наборов параметров, попытка изменить SPS с изображением, отличным от IDR MEMORY_ALLOCATION_ERROR сбой при memory allocation

------------------------------------------------------------------------------

**Форма вызова [`h264bsdActivateParamSets`](../video.lm2#L787):**

```lm2
video\h264bsd\h264bsdActivateParamSets(input_pStorage input_ppsId input_isIdr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdActivateParamSets

Функциональное описание:
Активируйте определенную комбинацию SPS/PPS . Эта function должна вызываться в начале каждого изображения. Набор parameter изображения можно изменить по желанию, но набор parameter последовательности можно изменить только в том случае, если начальным изображением является изображение IDR.

Когда новый SPS активирован, function выделяет memory для хранилищ макроблоков и карты групп слайсов и (повторно) инициализирует buffer декодированных изображений. Если это не первая активация, старые выделения освобождаются, и FreeDpb вызывается перед новыми выделениями.

Входы:
pointer pStorage на structure данных storage ppsId идентифицирует PPS, который необходимо активировать, идентификатор SPS, полученный из flag PPS
isIdr           , указывающий, является ли изображение изображением IDR.

Выходы:
нет

</details>

**Реализация C:** [h264bsd_storage.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-297)

Источник: [h264bsd_storage.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-265) · [h264bsd_storage.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-164) · [Адаптер LMX: video.lm2:774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-774)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_5951aef988d939ad"></a>
## `h264bsdAlloc`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@storage_t`.

```c
storage_t * h264bsdAlloc ( )
```

**Нативный результат:** `storage_t *`.

**Форма вызова `h264bsdAlloc`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [h264bsd_decoder.c:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1110)

Источник: [h264bsd_decoder.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-88) · [Описание LMX: media_h264bsd.lmx:77](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_h264bsd.lmx&lang=ru#line-77)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:88 (h264bsd: h264bsdAlloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-88) · [Описание LMX: media_h264bsd.lmx:77](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_h264bsd.lmx&lang=ru#line-77)


<a id="method-capi_c493a317820c48d2"></a>
## `h264bsdAllocateDpbImage`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |

**Тип результата LMX:** `@u8`.

```c
u8 * h264bsdAllocateDpbImage ( dpbStorage_t * dpb )
```

**Результат:** pointer на область memory для изображения

------------------------------------------------------------------------------

**Форма вызова [`h264bsdAllocateDpbImage`](../video.lm2#L1655):**

```lm2
video\h264bsd\h264bsdAllocateDpbImage(input_dpb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdAllocateDpbImage

Функциональное описание:
function выделения memory для изображения. Эта function на самом деле не выделяет никакой memory, но резервирует одну из позиций buffer для декодирования текущего изображения.

</details>

**Реализация C:** [h264bsd_dpb.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-878)

Источник: [h264bsd_dpb.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-863) · [h264bsd_dpb.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-120) · [Адаптер LMX: video.lm2:1647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1647)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:120 (h264bsd: h264bsdAllocateDpbImage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-120) · [Адаптер LMX: video.lm2:1647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1647)


<a id="method-capi_579f9a88f15a1e05"></a>
## `h264bsdCheckAccessUnitBoundary`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `nuNext` | `@nalUnit_t` | Разобранный заголовок следующего блока NAL для определения начала новой единицы доступа. † |
| `storage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `accessUnitBoundaryFlag` | `@u32` | Принимает признак начала новой единицы доступа следующим блоком NAL. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckAccessUnitBoundary ( strmData_t * strm , nalUnit_t * nuNext , storage_t * storage , u32 * accessUnitBoundaryFlag )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, неверные данные stream PARAM_SET_ERROR использование неверного набора параметров

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckAccessUnitBoundary`](../video.lm2#L877):**

```lm2
video\h264bsd\h264bsdCheckAccessUnitBoundary(input_strm input_nuNext input_storage input_accessUnitBoundaryFlag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckAccessUnitBoundary

Функциональное описание:
Проверьте, запускает ли следующий блок NAL новый блок доступа. Следующие условия определяют запуск новой единицы доступа:

-NAL type агрегатов 6-11, 13-18 (e.g. SPS, PPS)

Следующие условия проверены только для блоков NAL, значения сравниваются со значениями, полученными из предыдущего фрагмента:

- type устройства NAL отличается (срез / срез IDR)
-frame_num отличается
-nal_ref_idc отличается, и одно из значений — 0
-POC Информация отличается.
-оба являются фрагментами IDR, а idr_pic_id отличается

Входы:
strm pointer на structure потоковых данных nuNext pointer на structure модуля NAL pointer на structure хранения

Выходы:
accessUnitBoundaryFlag здесь сохраняется результат, TRUE для границы блока доступа, FALSE в противном случае.

</details>

**Реализация C:** [h264bsd_storage.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-626)

Источник: [h264bsd_storage.c:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-591) · [h264bsd_storage.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-168) · [Адаптер LMX: video.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-863)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_0db8ed298694531d"></a>
## `h264bsdCheckDeltaPicOrderCnt`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pSeqParamSet` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |
| `nalUnitType` | `nalUnitType_e` | Категория блока NAL, определяющая наличие полей заголовка среза. † |
| `picOrderPresentFlag` | `u32` | Флаг набора параметров изображения, определяющий наличие второй поправки порядка изображения. † |
| `deltaPicOrderCnt` | `@i32` | Принимает значения поправок порядка изображения, просмотренные в заголовке среза. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckDeltaPicOrderCnt ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , u32 picOrderPresentFlag , i32 * deltaPicOrderCnt )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckDeltaPicOrderCnt`](../video.lm2#L967):**

```lm2
video\h264bsd\h264bsdCheckDeltaPicOrderCnt(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderPresentFlag input_deltaPicOrderCnt)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckDeltaPicOrderCnt

Функциональное описание:
Просмотрите значения delta_pic_order_cnt[0]  и delta_pic_order_cnt[1]
 из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream pSeqParamSet pointer на активный SPS
nalUnitType             type текущего модуля NAL picOrderPresentFlag flag, указывающий, присутствует ли delta_pic_order_cnt[1]
 в stream

Выходы:
Здесь хранятся значения deltaPicOrderCnt.

</details>

**Реализация C:** [h264bsd_slice_header.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1158)

Источник: [h264bsd_slice_header.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1132) · [h264bsd_slice_header.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-166) · [Адаптер LMX: video.lm2:950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-950)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1174148e5fbc6891"></a>
## `h264bsdCheckDeltaPicOrderCntBottom`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pSeqParamSet` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |
| `nalUnitType` | `nalUnitType_e` | Категория блока NAL, определяющая наличие полей заголовка среза. † |
| `deltaPicOrderCntBottom` | `@i32` | Принимает поправку порядка нижнего поля изображения из заголовка среза. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckDeltaPicOrderCntBottom ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , i32 * deltaPicOrderCntBottom )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckDeltaPicOrderCntBottom`](../video.lm2#L926):**

```lm2
video\h264bsd\h264bsdCheckDeltaPicOrderCntBottom(input_pStrmData input_pSeqParamSet input_nalUnitType input_deltaPicOrderCntBottom)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckDeltaPicOrderCntBottom

Функциональное описание:
Взгляните на значение delta_pic_order_cnt_bottom из заголовка среза.
function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream. pSeqParamSet pointer на активный type SPS
nalUnitType      текущего модуля NAL.

Выходы:
Здесь хранится значение deltaPicOrderCntBottom.

</details>

**Реализация C:** [h264bsd_slice_header.c:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1051)

Источник: [h264bsd_slice_header.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1027) · [h264bsd_slice_header.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-160) · [Адаптер LMX: video.lm2:912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-912)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_81591d8beefe24c3"></a>
## `h264bsdCheckFrameNum`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `maxFrameNum` | `u32` | Модуль номера кадра, определяющий диапазон кодируемых номеров и их циклический переход. † |
| `frameNum` | `@u32` | Принимает номер кадра, просмотренный в заголовке среза. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckFrameNum ( strmData_t * pStrmData , u32 maxFrameNum , u32 * frameNum )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckFrameNum`](../video.lm2#L1186):**

```lm2
video\h264bsd\h264bsdCheckFrameNum(input_pStrmData input_maxFrameNum input_frameNum)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckFrameNum

Функциональное описание:
Взгляните на значение frame_num из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream maxFrameNum

Выходы:
Здесь хранится значение frameNum.

</details>

**Реализация C:** [h264bsd_slice_header.c:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-791)

Источник: [h264bsd_slice_header.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-768) · [h264bsd_slice_header.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-143) · [Адаптер LMX: video.lm2:1174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1174)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_854002bebf34e96e"></a>
## `h264bsdCheckGapsInFrameNum`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |
| `frameNum` | `u32` | Текущий номер кадра для проверки пропуска относительно прежних опорных изображений. † |
| `isRefPic` | `u32` | Флаг использования текущего изображения как опорного. † |
| `gapsAllowed` | `u32` | Флаг параметров последовательности, разрешающий пропущенные номера кадров. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckGapsInFrameNum ( dpbStorage_t * dpb , u32 frameNum , u32 isRefPic , u32 gapsAllowed )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка в маркировке эталонного изображения скользящего окна или frameNum, равное предыдущему опорному frame, использованному для эталонного изображения

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckGapsInFrameNum`](../video.lm2#L241):**

```lm2
video\h264bsd\h264bsdCheckGapsInFrameNum(input_dpb input_frameNum input_isRefPic input_gapsAllowed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckGapsInFrameNum

Функциональное описание:
function для проверки пробелов в frame_num и создания несуществующих (краткосрочных) эталонных изображений при необходимости. Эту function следует вызывать только для изображений, отличных от IDR.

Входы:
pointer dpb на structure данных dpb frameNum Номер frame текущего изображения isRefPic flag, указывающий, является ли текущее изображение опорным или неэталонным изображением gapsAllowed flag, указывающий активную позицию SPS о том, разрешать ли пропуски

Выходы:
dpb 'buffer', возможно, изменен путем вставки несуществующих изображений с процессом маркировки скользящего окна.

</details>

**Реализация C:** [h264bsd_dpb.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1245)

Источник: [h264bsd_dpb.c:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1216) · [h264bsd_dpb.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-140) · [Адаптер LMX: video.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-228)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:140 (h264bsd: h264bsdCheckGapsInFrameNum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-140) · [Адаптер LMX: video.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-228)


<a id="method-capi_6db9ea50442da3cf"></a>
## `h264bsdCheckIdrPicId`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `maxFrameNum` | `u32` | Модуль номера кадра, определяющий диапазон кодируемых номеров и их циклический переход. † |
| `nalUnitType` | `nalUnitType_e` | Категория блока NAL, определяющая наличие полей заголовка среза. † |
| `idrPicId` | `@u32` | Принимает идентификатор изображения мгновенного обновления декодера из заголовка среза. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckIdrPicId ( strmData_t * pStrmData , u32 maxFrameNum , nalUnitType_e nalUnitType , u32 * idrPicId )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckIdrPicId`](../video.lm2#L1169):**

```lm2
video\h264bsd\h264bsdCheckIdrPicId(input_pStrmData input_maxFrameNum input_nalUnitType input_idrPicId)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckIdrPicId

Функциональное описание:
Взгляните на значение idr_pic_id из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream maxFrameNum максимальный номер frame из активного SPS
nalUnitType     type текущего модуля NAL

Выходы:
Здесь хранится значение idrPicId.

</details>

**Реализация C:** [h264bsd_slice_header.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-866)

Источник: [h264bsd_slice_header.c:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-842) · [h264bsd_slice_header.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-148) · [Адаптер LMX: video.lm2:1155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1155)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e9dd66b725dd4ab7"></a>
## `h264bsdCheckPicOrderCntLsb`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pSeqParamSet` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |
| `nalUnitType` | `nalUnitType_e` | Категория блока NAL, определяющая наличие полей заголовка среза. † |
| `picOrderCntLsb` | `@u32` | Принимает закодированную младшую часть счётчика порядка изображения. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckPicOrderCntLsb ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , u32 * picOrderCntLsb )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckPicOrderCntLsb`](../video.lm2#L945):**

```lm2
video\h264bsd\h264bsdCheckPicOrderCntLsb(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderCntLsb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckPicOrderCntLsb

Функциональное описание:
Взгляните на значение pic_order_cnt_lsb из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream. pSeqParamSet pointer на активный type SPS
nalUnitType      текущего модуля NAL.

Выходы:
Здесь хранится значение picOrderCntLsb.

</details>

**Реализация C:** [h264bsd_slice_header.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-951)

Источник: [h264bsd_slice_header.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-927) · [h264bsd_slice_header.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-154) · [Адаптер LMX: video.lm2:931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-931)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_cf139f0a061b16fd"></a>
## `h264bsdCheckPpsId`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `ppsId` | `@u32` | Принимает идентификатор набора параметров изображения, на который ссылается срез. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckPpsId ( strmData_t * pStrmData , u32 * ppsId )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckPpsId`](../video.lm2#L1062):**

```lm2
video\h264bsd\h264bsdCheckPpsId(input_pStrmData input_ppsId)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdCheckPpsId

Функциональное описание:
Взгляните на значение pic_parameter_set_id из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится значение picParamSetId.

</details>

**Реализация C:** [h264bsd_slice_header.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-731)

Источник: [h264bsd_slice_header.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-709) · [h264bsd_slice_header.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-141) · [Адаптер LMX: video.lm2:1052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1052)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_fefd7a42662d0e33"></a>
## `h264bsdCheckPriorPicsFlag`

lint -e715 отключить информацию о lint nalUnitType не упоминается

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `noOutputOfPriorPicsFlag` | `@u32` | Принимает флаг запрета вывода изображений, предшествующих обновляющему изображению. † |
| `pStrmData` | `const: @strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pSeqParamSet` | `const: @seqParamSet_t` | Набор параметров последовательности H.264. † |
| `pPicParamSet` | `const: @picParamSet_t` | Набор параметров изображения H.264. † |
| `nalUnitType` | `nalUnitType_e` | Категория блока NAL, определяющая наличие полей заголовка среза. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckPriorPicsFlag ( u32 * noOutputOfPriorPicsFlag , const strmData_t * pStrmData , const seqParamSet_t * pSeqParamSet , const picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdCheckPriorPicsFlag`](../video.lm2#L1206):**

```lm2
video\h264bsd\h264bsdCheckPriorPicsFlag(input_noOutputOfPriorPicsFlag input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType)
```

**Реализация C:** [h264bsd_slice_header.c:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1400)

Источник: [h264bsd_slice_header.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1399) · [h264bsd_slice_header.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-180) · [Адаптер LMX: video.lm2:1191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1191)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7b562c93a5e8138e"></a>
## `h264bsdCheckRedundantPicCnt`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pSeqParamSet` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |
| `pPicParamSet` | `@picParamSet_t` | Набор параметров изображения H.264. † |
| `nalUnitType` | `nalUnitType_e` | Категория блока NAL, определяющая наличие полей заголовка среза. † |
| `redundantPicCnt` | `@u32` | Принимает счётчик избыточного изображения из заголовка среза. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckRedundantPicCnt ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType , u32 * redundantPicCnt )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckRedundantPicCnt`](../video.lm2#L988):**

```lm2
video\h264bsd\h264bsdCheckRedundantPicCnt(input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType input_redundantPicCnt)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckRedundantPicCnt

Описание:
Читает значение redundant_pic_cnt из заголовка среза без изменения текущей позиции stream. Для доступа к данным используется копия structure данных stream в structure tmp.

Входы:
pStrmData — pointer на structure данных stream.
pSeqParamSet — pointer на активный SPS.
pPicParamSet — pointer на активный PPS.
nalUnitType — type текущего блока NAL.

Выходы:
redundantPicCnt — сюда записывается значение.

</details>

**Реализация C:** [h264bsd_slice_header.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1262)

Источник: [h264bsd_slice_header.c:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1237) · [h264bsd_slice_header.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-173) · [Адаптер LMX: video.lm2:972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-972)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_90e7a9011b0c9f94"></a>
## `h264bsdCheckValidParamSets`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCheckValidParamSets ( storage_t * pStorage )
```

**Результат:** 1 найдена хотя бы одна допустимая комбинация SPS/PPS  0 не найдено допустимых комбинаций наборов параметров

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCheckValidParamSets`](../video.lm2#L1716):**

```lm2
video\h264bsd\h264bsdCheckValidParamSets(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdCheckValidParamSets

Функциональное описание:
Проверьте, есть ли какие-либо допустимые комбинации наборов parameter (SPS/PPS) exists.

Входы:
pStorage pointer на structure хранения

</details>

**Реализация C:** [h264bsd_decoder.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-864)

Источник: [h264bsd_decoder.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-847) · [h264bsd_decoder.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-82) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:82 (h264bsd: h264bsdCheckValidParamSets)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-82) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)


<a id="method-capi_6088d056e53aaeea"></a>
## `h264bsdClearMbLayer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMbLayer` | `@macroblockLayer_t` | Записи слоя макроблоков, данные декодирования которых очищаются. † |
| `size` | `u32` | Число байтов очищаемой области памяти слоя макроблоков. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdClearMbLayer ( macroblockLayer_t * pMbLayer , u32 size )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdClearMbLayer`](../video.lm2#L390):**

```lm2
video\h264bsd\h264bsdClearMbLayer(input_pMbLayer input_size)
```

Источник: [h264bsd_macroblock_layer.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-208) · [Адаптер LMX: video.lm2:383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-383)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_6bc174804c2ab2a4"></a>
## `h264bsdCompareSeqParamSets`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSps1` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |
| `pSps2` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCompareSeqParamSets ( seqParamSet_t * pSps1 , seqParamSet_t * pSps2 )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdCompareSeqParamSets`](../video.lm2#L1703):**

```lm2
video\h264bsd\h264bsdCompareSeqParamSets(input_pSps1 input_pSps2)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdCompareSeqParamSets

Функциональное описание:
Сравните два набора parameter последовательности.

Входы:
pSps1 pointer на набор parameter последовательности pSps2 pointer на другой набор parameter последовательности

Выходы:
Наборы parameter последовательности 0 равны 1 в противном случае.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_seq_param_set.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=ru#line-509)

Источник: [h264bsd_seq_param_set.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=ru#line-492) · [h264bsd_seq_param_set.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.h&lang=ru#line-84) · [Адаптер LMX: video.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1696)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c7d4a661db36e98d"></a>
## `h264bsdComputeSliceGroupMap`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `sliceGroupChangeCycle` | `u32` | Значение цикла изменения групп срезов, определяющее текущую динамическую карту групп. † |

```c
void h264bsdComputeSliceGroupMap ( storage_t * pStorage , u32 sliceGroupChangeCycle )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdComputeSliceGroupMap`](../video.lm2#L769):**

```lm2
video\h264bsd\h264bsdComputeSliceGroupMap(input_pStorage input_sliceGroupChangeCycle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdComputeSliceGroupMap

Функциональное описание:
Вычислить карту группы срезов. Просто вызовите h264bsdDecodeSliceGroupMap с соответствующими parameter.

Входы:
pStorage pointer на structure хранения sliceGroupChangeCycle

Выходы:
нет

</details>

**Реализация C:** [h264bsd_storage.c:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-576)

Источник: [h264bsd_storage.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-556) · [h264bsd_storage.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-165) · [Адаптер LMX: video.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-761)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_01075c0dd3ed3069"></a>
## `h264bsdConceal`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `currImage` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `sliceType` | `u32` | Кодированная категория среза, выбирающая внутри- либо межкадровое декодирование или скрытие ошибок. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdConceal ( storage_t * pStorage , image_t * currImage , u32 sliceType )
```

**Результат:** HANTRO_OK

------------------------------------------------------------------------------

**Форма вызова [`h264bsdConceal`](../video.lm2#L594):**

```lm2
video\h264bsd\h264bsdConceal(input_pStorage input_currImage input_sliceType)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdConceal

Функциональное описание:
Выполните скрытие ошибок для изображения. Два type сокрытия выполняются на основе sliceType:
1) , копии предыдущего изображения для P-срезов.
2) сокрытие от соседних пикселей для I-срезов

Сокрытие I-type основано на идеях Ярно Тулкки.
Алгоритм маскирования определяет коэффициенты частотной области на основе соседних пикселей, применяет integer преобразование (то же самое преобразование, которое используется при остаточной обработке) и использует результаты в качестве значений пикселей для скрытых макроблоков. Transform создает array 4x4, и одно значение пикселя должно использоваться для блоков яркости 4x4 и блоков цветности 2x2.

Аналогичное сокрытие выполняется для всего изображения (выбор type основан на последнем успешно декодированном заголовке фрагмента изображения, но это обрабатывается вызывающей function). Понятно, что это может привести к неправильному type маскировки, когда изображение содержит оба type срезов. Однако определение type слайса макроблок за макроблоком невозможно выполнить из-за того, что невозможно узнать, какому слайсу принадлежит каждый поврежденный (не успешно декодированный) макроблок.

Маскирование ошибок начинается с поиска первого правильно декодированного макроблока и сокрытия строки, содержащей рассматриваемый макроблок. После этого все макроблоки над рассматриваемой строкой скроются. Наконец, выполняется скрытие строк ниже.
Порядок маскировки для изображения 4x4, где макроблок 9 является первым правильно декодированным, следующий (правильно декодированные макроблоки отмечены 'x', цифры указывают порядок маскирования):

4  6  8 10
3  5  7  9
1  x x 2
11 12 13 14

Если все макроблоки изображения потеряны, маскированием является копирование предыдущего изображения для P-type и установка изображения в постоянный серый цвет (значение пикселя 128) для I-type.

Скрытие устанавливает parameter квантования скрытых макроблоков на значение 40 и type макроблока на внутренний, чтобы включить фильтр деблокирования для сглаживания краев скрытых областей.

Входы:
pStorage pointer на structure хранения currImage pointer на текущую structure изображения sliceType type среза

Выходы:
Здесь будут записываться скрытые макроблоки currImage.

</details>

**Реализация C:** [h264bsd_conceal.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=ru#line-124)

Источник: [h264bsd_conceal.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=ru#line-61) · [h264bsd_conceal.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_98a5337727438e35"></a>
## `h264bsdConvertToBGRA`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `u32` | Ширина исходного изображения YCbCr в пикселях. † |
| `height` | `u32` | Высота исходного изображения YCbCr в пикселях. † |
| `data` | `@u8` | Декодированные плоские отсчёты YCbCr 4:2:0 для преобразования в выбранный упакованный цветовой формат. † |
| `pOutput` | `@u32` | Место для результата операции. † |

```c
void h264bsdConvertToBGRA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdConvertToBGRA`](../video.lm2#L1514):**

```lm2
video\h264bsd\h264bsdConvertToBGRA(input_width input_height input_data input_pOutput)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdConvertToBGRA

Функциональное описание:
Преобразование декодированных данных изображения в format BGRA.
BGRA — это цветовой format, наиболее часто используемый в Windows.
В format BGRA используются пиксели u32, где MSB — альфа.
Примечание* Хотя эта function доступна, она не сильно оптимизирована.
Если возможно, вам следует использовать декодированные данные изображения напрямую.
Эту function следует использовать только в том случае, если нет другого способа получить данные BGRA.

Входы:
ширина ширина изображения в пикселях высота высота изображения в пикселях данные pointer на декодированные данные изображения

Выходы:
pOutput pointer на buffer, куда будут записаны данные BGRA.

</details>

**Реализация C:** [h264bsd_decoder.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1244)

Источник: [h264bsd_decoder.c:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1219) · [h264bsd_decoder.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-92) · [Адаптер LMX: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:92 (h264bsd: h264bsdConvertToBGRA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-92) · [Адаптер LMX: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)


<a id="method-capi_264231cb63c00539"></a>
## `h264bsdConvertToRGBA`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `u32` | Ширина исходного изображения YCbCr в пикселях. † |
| `height` | `u32` | Высота исходного изображения YCbCr в пикселях. † |
| `data` | `@u8` | Декодированные плоские отсчёты YCbCr 4:2:0 для преобразования в выбранный упакованный цветовой формат. † |
| `pOutput` | `@u32` | Место для результата операции. † |

```c
void h264bsdConvertToRGBA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdConvertToRGBA`](../video.lm2#L1524):**

```lm2
video\h264bsd\h264bsdConvertToRGBA(input_width input_height input_data input_pOutput)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdConvertToRGBA

Функциональное описание:
Преобразование декодированных данных изображения в format RGBA.
RGBA — это цветовой format, наиболее часто используемый OpenGL.
В format RGBA используются пиксели u32, где MSB — альфа.
Примечание* Хотя эта function доступна, она не сильно оптимизирована.
Если возможно, вам следует использовать непосредственно декодированные данные изображения.
Эту function следует использовать только в том случае, если нет другого способа получить данные RGBA.

Входы:
ширина ширина изображения в пикселях высота высота изображения в пикселях данные pointer на декодированные данные изображения

Выходы:
pOutput pointer на buffer, куда будут записаны данные RGBA.

</details>

**Реализация C:** [h264bsd_decoder.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1163)

Источник: [h264bsd_decoder.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1138) · [h264bsd_decoder.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-91) · [Адаптер LMX: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:91 (h264bsd: h264bsdConvertToRGBA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-91) · [Адаптер LMX: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)


<a id="method-capi_29584b41e7b9e2a0"></a>
## `h264bsdConvertToYCbCrA`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `u32` | Ширина исходного изображения YCbCr в пикселях. † |
| `height` | `u32` | Высота исходного изображения YCbCr в пикселях. † |
| `data` | `@u8` | Декодированные плоские отсчёты YCbCr 4:2:0 для преобразования в выбранный упакованный цветовой формат. † |
| `pOutput` | `@u32` | Место для результата операции. † |

```c
void h264bsdConvertToYCbCrA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdConvertToYCbCrA`](../video.lm2#L1534):**

```lm2
video\h264bsd\h264bsdConvertToYCbCrA(input_width input_height input_data input_pOutput)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdConvertToYCbCrA

Функциональное описание:
Преобразование декодированных данных изображения в format YCbCrA.
YCbCrA — это format 4:4:4 , в котором используются пиксели u32, где MSB — альфа.
Примечание* Хотя эта function доступна, она не сильно оптимизирована.
Если возможно, вам следует использовать декодированные данные изображения напрямую.
Эту function следует использовать только в том случае, если нет другого способа получить данные YCbCrA.

Входы:
ширина ширина изображения в пикселях высота высота изображения в пикселях данные pointer на декодированные данные изображения

Выходы:
pOutput pointer на buffer, куда будут записаны данные YCbCrA

</details>

**Реализация C:** [h264bsd_decoder.c:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1324)

Источник: [h264bsd_decoder.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1300) · [h264bsd_decoder.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-93) · [Адаптер LMX: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:93 (h264bsd: h264bsdConvertToYCbCrA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-93) · [Адаптер LMX: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)


<a id="method-capi_d95083c99fbd0633"></a>
## `h264bsdCountLeadingZeros`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `u32` | Битовая последовательность, в которой подсчитывается начальная цепочка нулей выбранной разрядности. † |
| `length` | `u32` | Число младших битов, образующих просматриваемое поле, не более 32. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdCountLeadingZeros ( u32 value , u32 length )
```

**Результат:** количество ведущих нулей в кодовом слове

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCountLeadingZeros`](../video.lm2#L2022):**

```lm2
video\h264bsd\h264bsdCountLeadingZeros(input_value input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.1 function: h264bsdCountLeadingZeros

Функциональное описание:
Подсчитайте ведущие нули в кодовом слове. Предполагается, что кодовое слово выровнено по правому краю, последний bit кодового слова в младшем разряде значения.

Входы:
значение длины кодового слова количество bit в кодовом слове

Выходы:
нет

</details>

**Реализация C:** [h264bsd_util.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-81)

Источник: [h264bsd_util.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-61) · [h264bsd_util.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-166) · [Адаптер LMX: video.lm2:2013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2013)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_439d7a02394763d4"></a>
## `h264bsdCroppingParams`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `croppingFlag` | `@u32` | Принимает признак наличия обрезки изображения в действующих параметрах последовательности. † |
| `left` | `@u32` | Принимает смещение обрезки слева в пикселях. † |
| `width` | `@u32` | Принимает ширину обрезанного изображения в пикселях. † |
| `top` | `@u32` | Принимает смещение обрезки сверху в пикселях. † |
| `height` | `@u32` | Принимает высоту обрезанного изображения в пикселях. † |

```c
void h264bsdCroppingParams ( storage_t * pStorage , u32 * croppingFlag , u32 * left , u32 * width , u32 * top , u32 * height )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdCroppingParams`](../video.lm2#L709):**

```lm2
video\h264bsd\h264bsdCroppingParams(input_pStorage input_croppingFlag input_left input_width input_top input_height)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: hh264bsdCroppingParams

Функциональное описание:
Получить parameter обрезки активного SPS

Входы:
pStorage pointer на structure хранения

Выходы:
croppingFlag flag, указывающий, присутствуют ли здесь parameter обрезки. leftOffset Здесь хранится offset обрезки влево в пикселях. Здесь хранится ширина изображения после обрезки. topOffset Здесь хранится верхнее offset обрезки в пикселях. Высота. Здесь хранится высота изображения после обрезки.

</details>

**Реализация C:** [h264bsd_decoder.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-970)

Источник: [h264bsd_decoder.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-947) · [h264bsd_decoder.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-78) · [Адаптер LMX: video.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-697)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:78 (h264bsd: h264bsdCroppingParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-78) · [Адаптер LMX: video.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-697)


<a id="method-capi_c1b625c2f0adf553"></a>
## `h264bsdDecode`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `byteStrm` | `@u8` | Закодированный байтовый поток H.264, содержащий читаемый блок NAL. † |
| `len` | `u32` | Число доступных закодированных байтов в переданном буфере потока. † |
| `picId` | `u32` | Присвоенный приложением идентификатор изображения, сохраняемый для последующего вывода. † |
| `readBytes` | `@u32` | Принимает число использованных входных байтов. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecode ( storage_t * pStorage , u8 * byteStrm , u32 len , u32 picId , u32 * readBytes )
```

**Результат:** H264BSD_RDY декодирование завершено, ничего особенного H264BSD_PIC_RDY декодирование изображения завершено H264BSD_HDRS_RDY активированы наборы параметров, можно прочитать такую информацию, как размеры изображения и т. д. H264BSD_ERROR ошибка при декодировании H264BSD_PARAM_SET_ERROR серьезная ошибка при декодировании, не удалось активировать наборы параметров

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecode`](../video.lm2#L731):**

```lm2
video\h264bsd\h264bsdDecode(input_pStorage input_byteStrm input_len input_picId input_readBytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdDecode

Функциональное описание:
Раскодируйте модуль NAL. Эта function вызывает другие модули для выполнения таких задач, как извлечение и декодирование блока NAL из наборов parameter декодирования stream byte, декодирование заголовка среза и данных слайса, скрытие ошибок в изображении, выполнение фильтрации деблокирования.

Эта function содержит логику управления декодером верхнего уровня.

Входы:
pStorage pointer на structure данных storage byteStrm pointer на buffer stream, заданный приложением len длина buffer в byte picId идентификатор изображения, назначенный приложением

Выходы:
readBytes Здесь хранится количество byte, прочитанных из stream.

</details>

**Реализация C:** [h264bsd_decoder.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-152)

Источник: [h264bsd_decoder.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-115) · [h264bsd_decoder.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-65) · [Адаптер LMX: video.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-714)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:65 (h264bsd: h264bsdDecode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-65) · [Адаптер LMX: video.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-714)


<a id="method-capi_178837f759e78f26"></a>
## `h264bsdDecodeExpGolombMapped`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `value` | `@u32` | Принимает целое, декодированное из выбранного представления Экспоненты — Голомба. † |
| `isIntra` | `u32` | Выбирает таблицу кодированных блоков внутрикадрового макроблока вместо межкадрового. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeExpGolombMapped ( strmData_t * pStrmData , u32 * value , u32 isIntra )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeExpGolombMapped`](../video.lm2#L1110):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombMapped(input_pStrmData input_value input_isIntra)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.3 function: h264bsdDecodeExpGolombMapped

Функциональное описание:
Декодируйте отображенный код Экспа-Голомба. Номер кода определяется h264bsdDecodeExpGolombUnsigned, а затем сопоставляется с codedBlockPattern либо для внутреннего, либо для внешнего макроблока. Сопоставление реализуется с помощью справочных таблиц, определенных в начале файла.

Входы:
pStrmData pointer на structure данных stream. isIntra flag, указывающий, должно ли использоваться внутреннее или внешнее сопоставление.

Выходы:
здесь хранится значение декодированного кодового слова

</details>

**Реализация C:** [h264bsd_vlc.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-302)

Источник: [h264bsd_vlc.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-278) · [h264bsd_vlc.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=ru#line-57) · [Адаптер LMX: video.lm2:1098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1098)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_a0d615548b14b32e"></a>
## `h264bsdDecodeExpGolombSigned`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `value` | `@i32` | Принимает целое, декодированное из выбранного представления Экспоненты — Голомба. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeExpGolombSigned ( strmData_t * pStrmData , i32 * value )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeExpGolombSigned`](../video.lm2#L802):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombSigned(input_pStrmData input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.2 function: h264bsdDecodeExpGolombSigned

Функциональное описание:
Расшифруйте подписанный код Экспо-Голомба. Номер кода определяется h264bsdDecodeExpGolombUnsigned, а затем сопоставляется со signed представлением как

символ = (-1)^(codeNum+1) * (codeNum+1)/2

signed символы должны находиться в диапазоне [-2^31, 2^31 - 1]. Symbol -2^31 получается, когда codeNum 2^32, который не может быть выражен значением unsigned bit 32. Об этом сообщается как особый случай из h264bsdDecodeExpGolombUnsigned путем установки codeNum в BIG_CODE_NUM и возврата статуса HANTRO_NOK.

Входы:
pStrmData pointer на structure данных stream

Выходы:
здесь хранится значение декодированного кодового слова

</details>

**Реализация C:** [h264bsd_vlc.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-232)

Источник: [h264bsd_vlc.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-203) · [h264bsd_vlc.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=ru#line-55) · [Адаптер LMX: video.lm2:792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-792)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_79617c18407b9545"></a>
## `h264bsdDecodeExpGolombTruncated`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `value` | `@u32` | Принимает целое, декодированное из выбранного представления Экспоненты — Голомба. † |
| `greaterThanOne` | `u32` | Выбирает декодирование Экспоненты — Голомба при диапазоне больше единицы либо специальный однобитный случай. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeExpGolombTruncated ( strmData_t * pStrmData , u32 * value , u32 greaterThanOne )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeExpGolombTruncated`](../video.lm2#L1094):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombTruncated(input_pStrmData input_value input_greaterThanOne)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.4 function: h264bsdDecodeExpGolombTruncated

Функциональное описание:
Декодируйте усеченный код Экспа-Голомба. flag greaterThanOne указывает диапазон декодируемого символа следующим образом:
FALSE   ->  [0,1]
TRUE    ->  [0,2^32-1]

Если flag имеет значение false, декодирование выполняется путем чтения одного bit из stream с помощью h264bsdGetBits и сопоставления его с декодированным символом как символ = bit ? 0 : 1

В противном случае, т. е. когда flag равен TRUE, номер кода определяется h264bsdDecodeExpGolombUnsigned и используется в качестве декодированного символа.

Входы:
pStrmData pointer на structure потоковых данных. flag greaterThanOne, указывающий, шире ли диапазон, чем [0,1]

Outputs:
здесь хранится значение декодированного кодового слова

</details>

**Реализация C:** [h264bsd_vlc.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-365)

Источник: [h264bsd_vlc.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-333) · [h264bsd_vlc.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=ru#line-60) · [Адаптер LMX: video.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1081)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_a886825cfffaf152"></a>
## `h264bsdDecodeExpGolombUnsigned`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `value` | `@u32` | Принимает целое, декодированное из выбранного представления Экспоненты — Голомба. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeExpGolombUnsigned ( strmData_t * pStrmData , u32 * value )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово, обратите внимание на исключение с BIG_CODE_NUM

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeExpGolombUnsigned`](../video.lm2#L1076):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombUnsigned(input_pStrmData input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.1 function: h264bsdDecodeExpGolombUnsigned

Функциональное описание:
Декодируйте unsigned код Экспа-Голомба. Это то же самое, что codeNum, используемый в других сопоставлениях кода Exp-Golomb. Номер кода (т.е. декодированный символ) определяется как

codeNum = 2^leadingZeros - 1 + GetBits(leadingZeros)

Обычные декодированные символы находятся в диапазоне [0, 2^32 - 2]. Symbol 2^32-1 , указанный BIG_CODE_NUM с return value HANTRO_OK.
в то время как символ 2^32 обозначается BIG_CODE_NUM с return value HANTRO_NOK.  Эти два символа представляют собой особые случаи с длиной кода 65, т. е. 32 '0' bits, bit '1' и либо 0, либо 1, представленные bit 32.

Символ 2^32 находится вне диапазона unsigned bit 32, но необходим для DecodeExpGolombSigned для выражения значения -2^31.

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится декодированное кодовое слово codeNum.

</details>

**Реализация C:** [h264bsd_vlc.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-105)

Источник: [h264bsd_vlc.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-71) · [h264bsd_vlc.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=ru#line-53) · [Адаптер LMX: video.lm2:1066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1066)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

<a id="scenario-more_systems_h264_golomb"></a>
**Прочитать три числа из битового потока H.264**

Код Экспоненциального Голомба записывает малые целые короткими цепочками битов. Поместим коды 1, 010 и 011 в один байт 0xA6.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/media_h264bsd.lm2"

MoreSystemsH264Golomb:
    return: int
    run:
        []uchar: bytes := [0xa6]
        video\h264bsd\strmData_t: stream
        stream\pStrmBuffStart := @bytes[0]
        stream\pStrmCurrPos := @bytes[0]
        stream\bitPosInWord := 0
        stream\strmBuffSize := 1
        stream\strmBuffReadBits := 0
        uint:
            value := 99
            expected := 0
        while: expected < 3
            Standard\assert(video\h264bsd\h264bsdDecodeExpGolombUnsigned(@stream @value) = H264bsdNative\HANTRO_OK())
            Standard\assert(value = expected)
            expected += 1
        Standard\assert(stream\strmBuffReadBits = 7)
        Standard\assert(video\h264bsd\h264bsdGetBits(@stream 1) = 0)
        Standard\assert(stream\strmBuffReadBits = 8)
        Standard\puts("Exp-Golomb values = 0, 1, 2; bits = 7")
        return: 0
```

Декодер последовательно получает 0, 1 и 2 и расходует семь битов. Последний нулевой бит остаётся непрочитанным.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_golomb.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_golomb.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f127c7289ff61b3f"></a>
## `h264bsdDecodeMacroblock`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `pMbLayer` | `@macroblockLayer_t` | Разобранные данные слоя макроблока: режимы предсказания, сведения о движении и остаточные коэффициенты. † |
| `currImage` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |
| `qpY` | `@i32` | Входной и выходной параметр квантования яркости, наследуемый от среза и обновляемый для макроблока. † |
| `mbNum` | `u32` | Индекс текущего макроблока в растровом порядке изображения. † |
| `constrainedIntraPredFlag` | `u32` | Ненулевое значение запрещает использовать соседние межкадровые макроблоки для внутрикадрового предсказания. † |
| `data` | `@u8` | Буфер отсчётов макроблока для восстановленных либо предсказанных значений яркости и цветности. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeMacroblock ( mbStorage_t * pMb , macroblockLayer_t * pMbLayer , image_t * currImage , dpbStorage_t * dpb , i32 * qpY , u32 mbNum , u32 constrainedIntraPredFlag , u8 * data )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка при декодировании макроблока

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeMacroblock`](../video.lm2#L457):**

```lm2
video\h264bsd\h264bsdDecodeMacroblock(input_pMb input_pMbLayer input_currImage input_dpb input_qpY input_mbNum input_constrainedIntraPredFlag input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdDecodeMacroblock

Функциональное описание:
Декодируйте один макроблок и запишите его в выходное изображение.

Входы:
pMb pointer на информацию, специфичную для макроблока mbLayer pointer на текущие данные макроблока из stream currImage pointer на выходное изображение dpb pointer на buffer декодированного изображения qpY pointer на срез QP
mbNum         текущий номер макроблока constrainedIntraPred flag, указывающий, используются ли соседние промежуточные макроблоки во внутреннем прогнозировании

Выходы:
structure pMb обновляется текущим макроблоком. Декодированный макроблок currImage записывается в выходное изображение.

</details>

**Реализация C:** [h264bsd_macroblock_layer.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-965)

Источник: [h264bsd_macroblock_layer.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-938) · [h264bsd_macroblock_layer.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-200) · [Адаптер LMX: video.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-434)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1d8d36d391e6dd1d"></a>
## `h264bsdDecodeMacroblockLayer`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pMbLayer` | `@macroblockLayer_t` | Структура для декодированного синтаксиса макроблока, данных предсказания и остаточных коэффициентов. † |
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `sliceType` | `u32` | Кодированная категория среза, выбирающая внутри- либо межкадровое декодирование или скрытие ошибок. † |
| `numRefIdxActive` | `u32` | Число активных индексов опорных изображений, доступных срезу. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeMacroblockLayer ( strmData_t * pStrmData , macroblockLayer_t * pMbLayer , mbStorage_t * pMb , u32 sliceType , u32 numRefIdxActive )
```

**Результат:** HANTRO_OK успех HANTRO_NOK конец stream или ошибка в stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeMacroblockLayer`](../video.lm2#L843):**

```lm2
video\h264bsd\h264bsdDecodeMacroblockLayer(input_pStrmData input_pMbLayer input_pMb input_sliceType input_numRefIdxActive)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdDecodeMacroblockLayer

Функциональное описание:
Анализировать информацию, специфичную для макроблока, из битового stream.

Входы:
pStrmData pointer на structure данных stream pMb pointer на structure хранения макроблоков sliceType type текущего слайса numRefIdxActive максимальный опорный index

Выходы:
pMbLayer хранит данные макроблока, проанализированные из stream.

</details>

**Реализация C:** [h264bsd_macroblock_layer.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-134)

Источник: [h264bsd_macroblock_layer.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-112) · [h264bsd_macroblock_layer.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-191) · [Адаптер LMX: video.lm2:827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-827)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_6f60c16618fc31a5"></a>
## `h264bsdDecodeNalUnit`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pNalUnit` | `@nalUnit_t` | Принимает разобранный заголовок NAL, включая тип блока и приоритет опорного изображения. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeNalUnit ( strmData_t * pStrmData , nalUnit_t * pNalUnit )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверная информация заголовка модуля NAL

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeNalUnit`](../video.lm2#L858):**

```lm2
video\h264bsd\h264bsdDecodeNalUnit(input_pStrmData input_pNalUnit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdDecodeNalUnit

Функциональное описание:
Декодирование информации заголовка модуля NAL

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится информация заголовка pNalUnit        NAL unit.

</details>

**Реализация C:** [h264bsd_nal_unit.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=ru#line-69)

Источник: [h264bsd_nal_unit.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=ru#line-50) · [h264bsd_nal_unit.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-848)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_f39c65f309ebcf44"></a>
## `h264bsdDecodePicOrderCnt`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `poc` | `@pocStorage_t` | Входное и выходное состояние, сохраняющее прежние расчёты порядка для следующего изображения. † |
| `sps` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |
| `sliceHeader` | `@sliceHeader_t` | Заголовок текущего среза с номером кадра и полями счётчика порядка изображения. † |
| `pNalUnit` | `@nalUnit_t` | Текущий заголовок NAL, задающий тип блока и использование изображения как опорного. † |

**Тип результата LMX:** `i32`.

```c
i32 h264bsdDecodePicOrderCnt ( pocStorage_t * poc , seqParamSet_t * sps , sliceHeader_t * sliceHeader , nalUnit_t * pNalUnit )
```

**Результат:** количество заказов фотографий

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodePicOrderCnt`](../video.lm2#L578):**

```lm2
video\h264bsd\h264bsdDecodePicOrderCnt(input_poc input_sps input_sliceHeader input_pNalUnit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdDecodePicOrderCnt

Функциональное описание:
Вычислить количество порядков изображений для изображения. function реализует вычисление всех type POC (0, 1  и 2), type получается из sps. См. стандарт для описания type POC и того, как вычисляется POC для каждого type.

function возвращает минимальное количество порядков изображений в верхнем и нижнем field.

Входы:
pointer poc на предыдущие результаты pointer sps на набор parameter последовательности slicHeader pointer на заголовок текущего фрагмента, номер frame и другие parameter, необходимые для вычисления POC pNalUnit pointer на текущую структуру модуля NAL, function должна знать, является ли это изображением IDR, а также является ли это опорным изображением

Выходы:
Здесь хранятся результаты poc для расчета следующего POC.

</details>

**Реализация C:** [h264bsd_pic_order_cnt.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=ru#line-80)

Источник: [h264bsd_pic_order_cnt.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=ru#line-50) · [h264bsd_pic_order_cnt.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.h&lang=ru#line-65) · [Адаптер LMX: video.lm2:565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-565)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_be94eaeff1db64dd"></a>
## `h264bsdDecodePicParamSet`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pPicParamSet` | `@picParamSet_t` | Набор параметров изображения H.264. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodePicParamSet ( strmData_t * pStrmData , picParamSet_t * pPicParamSet )
```

**Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodePicParamSet`](../video.lm2#L892):**

```lm2
video\h264bsd\h264bsdDecodePicParamSet(input_pStrmData input_pPicParamSet)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdDecodePicParamSet

Функциональное описание:
Декодируйте информацию о наборе parameter изображения из stream.

function выделяет memory для
- длины серий, если type карты группы срезов — 0
- верхний левый и нижний правый array, если type карты 2
- для идентификаторов групп срезов, если type карты 6

Достоверность некоторой информации о сопоставлении группы срезов зависит от размеров изображения, которые здесь не известны. Поэтому достоверность необходимо проверить позже, в настоящее время на этапе активации набора parameter.

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится декодированная информация pPicParamSet.

</details>

**Реализация C:** [h264bsd_pic_param_set.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=ru#line-90)

Источник: [h264bsd_pic_param_set.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=ru#line-59) · [h264bsd_pic_param_set.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-882)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_020e9d6074e0b5d6"></a>
## `h264bsdDecodeResidualBlockCavlc`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `coeffLevel` | `@i32` | Буфер для декодированных уровней ненулевых коэффициентов преобразования. † |
| `nc` | `i32` | Контекст ненулевых коэффициентов из соседних блоков для выбора таблицы токенов CAVLC. † |
| `maxNumCoeff` | `u32` | Максимальное число коэффициентов декодируемого остаточного блока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeResidualBlockCavlc ( strmData_t * pStrmData , i32 * coeffLevel , i32 nc , u32 maxNumCoeff )
```

**Результат:** numCoeffs по bit [4,11]  в случае успеха coeffMap по bit [16,31]  в случае успеха, это битовая карта, где каждый bit указывает, был ли соответствующий коэффициент нулевым (0) или ненулевым (1)
HANTRO_NOK            end stream или ошибкой в stream)

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeResidualBlockCavlc`](../video.lm2#L822):**

```lm2
video\h264bsd\h264bsdDecodeResidualBlockCavlc(input_pStrmData input_coeffLevel input_nc input_maxNumCoeff)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: DecodeResidualBlockCavlc

Функциональное описание:
function для декодирования одного закодированного блока CAVLC. Это соответствует элементам синтаксиса residual_block_cavlc() в стандарте.

Входы:
pStrmData pointer на structure данных stream nc значение nC maxNumCoeff максимальное количество остаточных коэффициентов

Выходы:
coeffLevel хранит уровни декодированных коэффициентов.

</details>

**Реализация C:** [h264bsd_cavlc.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=ru#line-749)

Источник: [h264bsd_cavlc.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=ru#line-724) · [h264bsd_cavlc.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-807)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_797ef26fa893361f"></a>
## `h264bsdDecodeSeiMessage`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pSeqParamSet` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |
| `pSeiMessage` | `@seiMessage_t` | Структура для дополнительных сведений улучшения, декодированных из содержимого NAL. † |
| `numSliceGroups` | `u32` | Число групп срезов изображения для разбора дополнительных сведений о группах. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeSeiMessage ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , seiMessage_t * pSeiMessage , u32 numSliceGroups )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdDecodeSeiMessage`](../video.lm2#L1006):**

```lm2
video\h264bsd\h264bsdDecodeSeiMessage(input_pStrmData input_pSeqParamSet input_pSeiMessage input_numSliceGroups)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdDecodeSeiMessage

Функциональное описание:
<++>
Входы:
<++>
Выходы:
<++>

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_sei.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=ru#line-179)

Источник: [h264bsd_sei.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=ru#line-166) · [h264bsd_sei.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.h&lang=ru#line-246) · [Адаптер LMX: video.lm2:993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-993)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e90b532a937a7790"></a>
## `h264bsdDecodeSeqParamSet`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pSeqParamSet` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeSeqParamSet ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet )
```

**Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeSeqParamSet`](../video.lm2#L907):**

```lm2
video\h264bsd\h264bsdDecodeSeqParamSet(input_pStrmData input_pSeqParamSet)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdDecodeSeqParamSet

Функциональное описание:
Декодировать информацию о наборе parameter последовательности из stream.

function выделяет memory для array offsetForRefFrame, если type счетчика порядка изображений 1 и numRefFramesInPicOrderCntCycle больше нуля.

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится декодированная информация pSeqParamSet.

</details>

**Реализация C:** [h264bsd_seq_param_set.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=ru#line-84)

Источник: [h264bsd_seq_param_set.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=ru#line-60) · [h264bsd_seq_param_set.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.h&lang=ru#line-81) · [Адаптер LMX: video.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-897)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_9ba2b212d6e708d9"></a>
## `h264bsdDecodeSliceData`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `currImage` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `pSliceHeader` | `@sliceHeader_t` | Разобранный заголовок текущего среза, задающий тип, диапазон макроблоков и параметры декодирования. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeSliceData ( strmData_t * pStrmData , storage_t * pStorage , image_t * currImage , sliceHeader_t * pSliceHeader )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeSliceData`](../video.lm2#L1047):**

```lm2
video\h264bsd\h264bsdDecodeSliceData(input_pStrmData input_pStorage input_currImage input_pSliceHeader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.1 Имя function: h264bsdDecodeSliceData

Функциональное описание:
Расшифруйте один фрагмент. function декодирует потоковые данные, т.е. макроблоки и возможные field skip_run. function h264bsdDecodeMacroblock вызывается для обработки всей остальной обработки, связанной с макроблоками.
Сопоставление макроблока с группой срезов учитывается, когда определен следующий макроблок для обработки (function h264bsdNextMbAddress).

Входы:
pStrmData pointer на structure данных stream
pStorage pointer на structure хранения. currImage pointer на текущее обработанное изображение, необходимое для внутреннего предсказания макроблоков. pSliceHeader pointer на заголовок слайса текущего слайса.

Выходы:
currImage Обработанные макроблоки записываются в текущий образ pStorage        mbStorage  Здесь обновляется structure каждого обработанного макроблока

</details>

**Реализация C:** [h264bsd_slice_data.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=ru#line-86)

Источник: [h264bsd_slice_data.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=ru#line-56) · [h264bsd_slice_data.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.h&lang=ru#line-54) · [Адаптер LMX: video.lm2:1032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1032)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_b543ee9a4291dc61"></a>
## `h264bsdDecodeSliceGroupMap`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map` | `@u32` | Выходной массив, сопоставляющий каждому макроблоку изображения группу срезов. † |
| `pps` | `@picParamSet_t` | Набор параметров изображения H.264. † |
| `sliceGroupChangeCycle` | `u32` | Значение цикла изменения групп срезов, определяющее текущую динамическую карту групп. † |
| `picWidth` | `u32` | Ширина изображения, измеренная в макроблоках. † |
| `picHeight` | `u32` | Высота изображения, измеренная в макроблоках. † |

```c
void h264bsdDecodeSliceGroupMap ( u32 * map , picParamSet_t * pps , u32 sliceGroupChangeCycle , u32 picWidth , u32 picHeight )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeSliceGroupMap`](../video.lm2#L1223):**

```lm2
video\h264bsd\h264bsdDecodeSliceGroupMap(input_map input_pps input_sliceGroupChangeCycle input_picWidth input_picHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdDecodeSliceGroupMap

Функциональное описание:
function для декодирования макроблока в карту группы срезов. Создание различных type карт групп срезов осуществляется отдельными function, определенными выше. Подробную информацию о том, как вычисляются карты групп срезов, см. в стандарте.

Входы:
pps набор parameter активного изображения sliceGroupChangeCycle   slice_group_change_cycle
picWidth                 ширина изображения в макроблоках picHeight высота изображения в макроблоках

Выходы:
Здесь хранится карта группы фрагментов карты

</details>

**Реализация C:** [h264bsd_slice_group_map.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=ru#line-504)

Источник: [h264bsd_slice_group_map.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=ru#line-480) · [h264bsd_slice_group_map.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.h&lang=ru#line-53) · [Адаптер LMX: video.lm2:1211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1211)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c50b0b5fcf92f1b4"></a>
## `h264bsdDecodeSliceHeader`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pSliceHeader` | `@sliceHeader_t` | Структура для разобранных полей заголовка среза и указаний об опорных изображениях. † |
| `pSeqParamSet` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |
| `pPicParamSet` | `@picParamSet_t` | Набор параметров изображения H.264. † |
| `pNalUnit` | `@nalUnit_t` | Текущий заголовок NAL, задающий тип блока и использование изображения как опорного. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeSliceHeader ( strmData_t * pStrmData , sliceHeader_t * pSliceHeader , seqParamSet_t * pSeqParamSet , picParamSet_t * pPicParamSet , nalUnit_t * pNalUnit )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeSliceHeader`](../video.lm2#L1027):**

```lm2
video\h264bsd\h264bsdDecodeSliceHeader(input_pStrmData input_pSliceHeader input_pSeqParamSet input_pPicParamSet input_pNalUnit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdDecodeSliceHeader

Функциональное описание:
Декодируйте данные заголовка среза из stream.

Входы:
pStrmData pointer на structure данных stream pSeqParamSet pointer на активный набор parameter последовательности pPicParamSet pointer на активный набор parameter изображения pNalUnit pointer на текущую structure блока NAL

Выходы:
Здесь хранятся декодированные данные pSliceHeader.

</details>

**Реализация C:** [h264bsd_slice_header.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-96)

Источник: [h264bsd_slice_header.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-74) · [h264bsd_slice_header.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-135) · [Адаптер LMX: video.lm2:1011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1011)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1617ef3ec9108f8f"></a>
## `h264bsdDecodeVuiParameters`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `pVuiParameters` | `@vuiParameters_t` | Структура для сведений об использовании видео: пропорциях пикселя, цвете, времени и буферизации. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdDecodeVuiParameters ( strmData_t * pStrmData , vuiParameters_t * pVuiParameters )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDecodeVuiParameters`](../video.lm2#L1126):**

```lm2
video\h264bsd\h264bsdDecodeVuiParameters(input_pStrmData input_pVuiParameters)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdDecodeVuiParameters

Функциональное описание:
Декодируйте parameter VUI из stream. Подробности смотрите в стандарте.

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится декодированная информация pVuiParameters.

</details>

**Реализация C:** [h264bsd_vui.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=ru#line-82)

Источник: [h264bsd_vui.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=ru#line-63) · [h264bsd_vui.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.h&lang=ru#line-127) · [Адаптер LMX: video.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1115)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_56edf3d82b3b6999"></a>
## `h264bsdDpbOutputPicture`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |

**Тип результата LMX:** `@dpbOutPicture_t`.

```c
dpbOutPicture_t * h264bsdDpbOutputPicture ( dpbStorage_t * dpb )
```

**Результат:** pointer на structure выходного изображения, NULL, если нет изображений для отображения

------------------------------------------------------------------------------

**Форма вызова [`h264bsdDpbOutputPicture`](../video.lm2#L1643):**

```lm2
video\h264bsd\h264bsdDpbOutputPicture(input_dpb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdDpbOutputPicture

Функциональное описание:
function получения изображения следующего порядка отображения из output buffer.

</details>

**Реализация C:** [h264bsd_dpb.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1473)

Источник: [h264bsd_dpb.c:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1460) · [h264bsd_dpb.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-143) · [Адаптер LMX: video.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1635)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:143 (h264bsd: h264bsdDpbOutputPicture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-143) · [Адаптер LMX: video.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1635)


<a id="method-capi_425f413b59555bf9"></a>
## `h264bsdExtractNalUnit`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pByteStream` | `@u8` | Закодированный байтовый поток H.264, содержащий читаемый блок NAL. † |
| `len` | `u32` | Число доступных закодированных байтов в переданном буфере потока. † |
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `readBytes` | `@u32` | Принимает число использованных входных байтов. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdExtractNalUnit ( u8 * pByteStream , u32 len , strmData_t * pStrmData , u32 * readBytes )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка в stream byte

------------------------------------------------------------------------------

**Форма вызова [`h264bsdExtractNalUnit`](../video.lm2#L1498):**

```lm2
video\h264bsd\h264bsdExtractNalUnit(input_pByteStream input_len input_pStrmData input_readBytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: ExtractNalUnit

Функциональное описание:
Извлекает одну единицу NAL из buffer stream byte. Удаляет byte предотвращения эмуляции, если они присутствуют. Исходный buffer stream используется напрямую и поэтому модифицируется, если в stream присутствуют byte предотвращения эмуляции.

Предполагается, что buffer stream содержит либо ровно один блок NAL и ничего больше, либо один или несколько блоков NAL, встроенных в format stream byte, описанный в Приложении B стандарта. function определяет, какой из них используется, на основе первых byte в buffer.

Входы:
pByteStream pointer на buffer stream byte. Длина buffer stream (в byte).

Выходы:
Здесь хранится информация о stream pStrmData. readBytes количество byte "consumed" из buffer stream.

</details>

**Реализация C:** [h264bsd_byte_stream.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=ru#line-81)

Источник: [h264bsd_byte_stream.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=ru#line-52) · [h264bsd_byte_stream.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.h&lang=ru#line-51) · [Адаптер LMX: video.lm2:1484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1484)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7a04e6c7054e3e58"></a>
## `h264bsdFillBlock`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `fill` | `@u8` | Буфер для опорного блока, при необходимости продолженного крайними пикселями. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `blockWidth` | `u32` | Ширина выходного опорного блока в пикселях. † |
| `blockHeight` | `u32` | Высота выходного опорного блока в пикселях. † |
| `fillScanLength` | `u32` | Длина выходной строки в пикселях, задающая расстояние до следующей строки. † |

```c
void h264bsdFillBlock ( u8 * ref , u8 * fill , i32 x0 , i32 y0 , u32 width , u32 height , u32 blockWidth , u32 blockHeight , u32 fillScanLength )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdFillBlock`](../video.lm2#L1378):**

```lm2
video\h264bsd\h264bsdFillBlock(input_ref input_fill input_x0 input_y0 input_width input_height input_blockWidth input_blockHeight input_fillScanLength)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdFillBlock

Функциональное описание:
Эта function получает блок эталонных пикселей. Он определяет, необходимо ли переполнение или нет, и неоднократно вызывает соответствующую function (с помощью pointer function), которая заполняет одну строку блока.
Входы:
ref pointer на опорный frame x0 координата x для блока y0 координата y для блока ширина ширина опорного frame высота высота опорного frame blockWidth ширина блока blockHeight высота блока fillScanLength длина строки в выходном array (пиксели)
Выходы:
заполнить pointer на array, в котором записан выходной блок

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-2244)

Источник: [h264bsd_reconstruct.c:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-2222) · [h264bsd_reconstruct.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-72) · [Адаптер LMX: video.lm2:1363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1363)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:72 (h264bsd: h264bsdFillBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-72) · [Адаптер LMX: video.lm2:1363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1363)


<a id="method-capi_69a14b56f2011420"></a>
## `h264bsdFillRow7`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `fill` | `@u8` | Выходная строка для скопированных отсчётов и повторённых крайних пикселей. † |
| `left` | `i32` | Число пикселей, заполняемых повторением левого крайнего отсчёта. † |
| `center` | `i32` | Число центральных пикселей для копирования из опорной строки. † |
| `right` | `i32` | Число пикселей, заполняемых повторением правого крайнего отсчёта. † |

```c
void h264bsdFillRow7 ( u8 * ref , u8 * fill , i32 left , i32 center , i32 right )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdFillRow7`](../video.lm2#L1275):**

```lm2
video\h264bsd\h264bsdFillRow7(input_ref input_fill input_left input_center input_right)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdFillRow7

Функциональное описание:
Эта function получает ряд эталонных пикселей, когда горизонтальная координата частично отрицательна или частично больше ширины эталонного изображения (переполнение некоторых пикселей на левом и/или правом краю).
Входы:
ref pointer для ссылки на образцы левое количество пикселей для переполнения по левому краю центральное количество пикселей для копирования нужное количество пикселей для переполнения по правому краю
Выходы:
pointer заполнения, где хранятся образцы

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:2192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-2192)

Источник: [h264bsd_reconstruct.c:2174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-2174) · [h264bsd_reconstruct.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-203) · [Адаптер LMX: video.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1265)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:203 (h264bsd: h264bsdFillRow7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-203) · [Адаптер LMX: video.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1265)


<a id="method-capi_dc57902dcaabb57f"></a>
## `h264bsdFilterPicture`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `mb` | `@mbStorage_t` | Состояние макроблока H.264. † |

```c
void h264bsdFilterPicture ( image_t * image , mbStorage_t * mb )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdFilterPicture`](../video.lm2#L320):**

```lm2
video\h264bsd\h264bsdFilterPicture(input_image input_mb)
```

**Реализация C — варианты исходников:** [h264bsd_deblocking.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=ru#line-575) · [h264bsd_deblocking.c:1775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=ru#line-1775)

Источник: [h264bsd_deblocking.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-314)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_8868a3288054e45a"></a>
## `h264bsdFlushBits`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `numBits` | `u32` | Число битов для потребления из закодированного потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdFlushBits ( strmData_t * pStrmData , u32 numBits )
```

**Результат:** HANTRO_OK успех END_OF_STREAM осталось недостаточно bit

------------------------------------------------------------------------------

**Форма вызова [`h264bsdFlushBits`](../video.lm2#L1141):**

```lm2
video\h264bsd\h264bsdFlushBits(input_pStrmData input_numBits)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdFlushBits

Функциональное описание:
Удалить bit из buffer stream

Ввод:
pStrmData pointer на structure данных stream numBits количество bit, которые нужно удалить

Выход:
нет

</details>

**Реализация C:** [h264bsd_stream.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-189)

Источник: [h264bsd_stream.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-169) · [h264bsd_stream.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=ru#line-63) · [Адаптер LMX: video.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1131)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3f1b68bc2b3b62eb"></a>
## `h264bsdFlushBuffer`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

```c
void h264bsdFlushBuffer ( storage_t * pStorage )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdFlushBuffer`](../video.lm2#L1783):**

```lm2
video\h264bsd\h264bsdFlushBuffer(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdFlushBuffer

Функциональное описание:
Очистите buffer декодированного изображения, подробности см. в dpb.c.

Входы:
pStorage pointer на structure данных storage

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_decoder.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-834)

Источник: [h264bsd_decoder.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-822) · [h264bsd_decoder.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-84) · [Адаптер LMX: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:84 (h264bsd: h264bsdFlushBuffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-84) · [Адаптер LMX: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)


<a id="method-capi_acc63da2101fb572"></a>
## `h264bsdFlushDpb`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |

```c
void h264bsdFlushDpb ( dpbStorage_t * dpb )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdFlushDpb`](../video.lm2#L1664):**

```lm2
video\h264bsd\h264bsdFlushDpb(input_dpb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdFlushDpb

Функциональное описание:
function для очистки DPB. function помещает все изображения, необходимые для отображения, в output buffer. Эта function должна вызываться в конце stream для получения изображений, буферизованных для целей переупорядочения отображения.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_dpb.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1501)

Источник: [h264bsd_dpb.c:1489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1489) · [h264bsd_dpb.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-145) · [Адаптер LMX: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:145 (h264bsd: h264bsdFlushDpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-145) · [Адаптер LMX: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)


<a id="method-capi_c7c21b60f0282daa"></a>
## `h264bsdFree`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

```c
void h264bsdFree ( storage_t * pStorage )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdFree`](../video.lm2#L1790):**

```lm2
video\h264bsd\h264bsdFree(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdFree

Функциональное описание:
Бесплатное storage для декодера

Входы:
pStorage pointer на structure хранения

Выходы:
нет

</details>

**Реализация C:** [h264bsd_decoder.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1133)

Источник: [h264bsd_decoder.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1115) · [h264bsd_decoder.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-89) · [Адаптер LMX: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:89 (h264bsd: h264bsdFree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-89) · [Адаптер LMX: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)


<a id="method-capi_6c972a1f804afe88"></a>
## `h264bsdFreeDpb`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |

```c
void h264bsdFreeDpb ( dpbStorage_t * dpb )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdFreeDpb`](../video.lm2#L1670):**

```lm2
video\h264bsd\h264bsdFreeDpb(input_dpb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdFreeDpb

Функциональное описание:
function освобождения памяти, зарезервированной для DPB.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_dpb.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1524)

Источник: [h264bsd_dpb.c:1515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1515) · [h264bsd_dpb.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-147) · [Адаптер LMX: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:147 (h264bsd: h264bsdFreeDpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-147) · [Адаптер LMX: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)


<a id="method-capi_d9def4e63af4b46b"></a>
## `h264bsdGetBits`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |
| `numBits` | `u32` | Число битов для потребления из закодированного потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdGetBits ( strmData_t * pStrmData , u32 numBits )
```

**Результат:** bit читаются из stream END_OF_STREAM, если осталось недостаточно bit

------------------------------------------------------------------------------

**Форма вызова [`h264bsdGetBits`](../video.lm2#L1150):**

```lm2
video\h264bsd\h264bsdGetBits(input_pStrmData input_numBits)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdGetBits

Функциональное описание:
Чтение и удаление bit из buffer stream.

Ввод:
pStrmData pointer на structure потоковых данных numBits количество bit для чтения

Выход:
нет

</details>

**Реализация C:** [h264bsd_stream.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-73)

Источник: [h264bsd_stream.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-53) · [h264bsd_stream.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=ru#line-59) · [Адаптер LMX: video.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1131)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_fdbe85514e459fad"></a>
## `h264bsdGetNeighbourMb`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `neighbour` | `neighbourMb_e` | Относительное положение соседа, выбирающее просматриваемый макроблок. † |

**Тип результата LMX:** `@mbStorage_t`.

```c
mbStorage_t * h264bsdGetNeighbourMb ( mbStorage_t * pMb , neighbourMb_e neighbour )
```

**Результат:** pointer на соседний макроблок NULL, если недоступен

------------------------------------------------------------------------------

**Форма вызова [`h264bsdGetNeighbourMb`](../video.lm2#L405):**

```lm2
video\h264bsd\h264bsdGetNeighbourMb(input_pMb input_neighbour)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdGetNeighbourMb

Функциональное описание:
Получить pointer на соседний макроблок.

Входы:
pMb pointer на structure макроблока макроблока, сосед которого является желаемым. Сосед указывает, какой сосед требуется.

Выходы:
нет

</details>

**Реализация C:** [h264bsd_neighbour.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-199)

Источник: [h264bsd_neighbour.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-178) · [h264bsd_neighbour.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-69) · [Адаптер LMX: video.lm2:395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-395)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_687c36def289e346"></a>
## `h264bsdGetNeighbourPels`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `above` | `@u8` | Буфер для отсчётов макроблоков над текущим макроблоком. † |
| `left` | `@u8` | Буфер для отсчётов макроблоков слева от текущего макроблока. † |
| `mbNum` | `u32` | Индекс текущего макроблока в растровом порядке изображения. † |

```c
void h264bsdGetNeighbourPels ( image_t * image , u8 * above , u8 * left , u32 mbNum )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdGetNeighbourPels`](../video.lm2#L348):**

```lm2
video\h264bsd\h264bsdGetNeighbourPels(input_image input_above input_left input_mbNum)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdGetNeighbourPels

Функциональное описание:
Получите значения пикселей из соседних макроблоков в array 'above' и 'left'.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_intra_prediction.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-545)

Источник: [h264bsd_intra_prediction.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-535) · [h264bsd_intra_prediction.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-64) · [Адаптер LMX: video.lm2:338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-338)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_dfcb44ba833de815"></a>
## `h264bsdGetRefPicData`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |
| `index` | `u32` | Индекс для выбора опорного изображения из буфера декодированных изображений. † |

**Тип результата LMX:** `@u8`.

```c
u8 * h264bsdGetRefPicData ( dpbStorage_t * dpb , u32 index )
```

**Результат:** pointer на желаемые данные эталонного изображения NULL, если указан неверный index или несуществующее изображение

------------------------------------------------------------------------------

**Форма вызова [`h264bsdGetRefPicData`](../video.lm2#L223):**

```lm2
video\h264bsd\h264bsdGetRefPicData(input_dpb input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdGetRefPicData

Функциональное описание:
function для получения данных опорного изображения из списка опорных изображений

</details>

**Реализация C:** [h264bsd_dpb.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-847)

Источник: [h264bsd_dpb.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-833) · [h264bsd_dpb.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-122) · [Адаптер LMX: video.lm2:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-213)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:122 (h264bsd: h264bsdGetRefPicData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-122) · [Адаптер LMX: video.lm2:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-213)


<a id="method-capi_e999410b22010c2b"></a>
## `h264bsdInit`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `noOutputReordering` | `u32` | Ненулевое значение выключает переупорядочение декодированных изображений для показа. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdInit ( storage_t * pStorage , u32 noOutputReordering )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdInit`](../video.lm2#L757):**

```lm2
video\h264bsd\h264bsdInit(input_pStorage input_noOutputReordering)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdInit

Функциональное описание:
Инициализируйте декодер.

Входы:
flag noOutputReordering, указывающий декодеру, что ему не нужно выполнять переупорядочение отображаемых изображений.

Выходы:
pStorage pointer на инициализированную structure хранения

</details>

**Реализация C:** [h264bsd_decoder.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-90)

Источник: [h264bsd_decoder.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-71) · [h264bsd_decoder.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-64) · [Адаптер LMX: video.lm2:748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-748)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:64 (h264bsd: h264bsdInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-64) · [Адаптер LMX: video.lm2:748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-748)


<a id="method-capi_ad7b814ea506c5d5"></a>
## `h264bsdInitDpb`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |
| `picSizeInMbs` | `u32` | Полное число макроблоков одного изображения. † |
| `dpbSize` | `u32` | Длина или размер данных, на которые ссылается `dpb`. † |
| `numRefFrames` | `u32` | Максимальное число опорных изображений, сохраняемых буфером декодированных изображений. † |
| `maxFrameNum` | `u32` | Модуль номера кадра, определяющий диапазон кодируемых номеров и их циклический переход. † |
| `noReordering` | `u32` | Ненулевое значение выключает переупорядочение декодированных изображений для показа. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdInitDpb ( dpbStorage_t * dpb , u32 picSizeInMbs , u32 dpbSize , u32 numRefFrames , u32 maxFrameNum , u32 noReordering )
```

**Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR, если memory allocation не удалось

------------------------------------------------------------------------------

**Форма вызова [`h264bsdInitDpb`](../video.lm2#L260):**

```lm2
video\h264bsd\h264bsdInitDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInitDpb

Функциональное описание:
function для инициализации DPB. Резервирует память для buffer, списка опорных изображений и output buffer. dpbSize указывает максимальный размер DPB, указанный levelIdc в stream.
Если flag noReordering равен FALSE, то DPB сохраняет изображения dpbSize для целей изменения порядка отображения. С другой стороны, если flag TRUE, DPB хранит только эталонные изображения maxRefFrames.
и выводит все изображения сразу.

Входы:
picSizeInMbs размер изображения в макроблоках dpbSize размер DPB (количество изображений) maxRefFrames максимальное количество опорных frame maxFrameNum максимальное количество frame noReordering flag, указывающий, что DPB не нужно готовиться к изменению порядка frame для отображения

Выходы:
pointer dpb на storage данных dpb

</details>

**Реализация C:** [h264bsd_dpb.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-981)

Источник: [h264bsd_dpb.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-951) · [h264bsd_dpb.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-102) · [Адаптер LMX: video.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-246)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:102 (h264bsd: h264bsdInitDpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-102) · [Адаптер LMX: video.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-246)


<a id="method-capi_22238c7504f53c6d"></a>
## `h264bsdInitMbNeighbours`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMbStorage` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `picWidth` | `u32` | Ширина изображения, измеренная в макроблоках. † |
| `picSizeInMbs` | `u32` | Полное число макроблоков одного изображения. † |

```c
void h264bsdInitMbNeighbours ( mbStorage_t * pMbStorage , u32 picWidth , u32 picSizeInMbs )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdInitMbNeighbours`](../video.lm2#L560):**

```lm2
video\h264bsd\h264bsdInitMbNeighbours(input_pMbStorage input_picWidth input_picSizeInMbs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInitMbNeighbours

Функциональное описание:
Инициализируйте соседей макроблока. function устанавливает pointer соседних макроблоков в structure макроблоков так, чтобы они указывали на макроблоки слева, сверху, сверху справа и сверху слева.
pointer устанавливаются NULL, если сосед не вписывается в картинку.

Входы:
picWidth ширина картинки в макроблоках picSizeInMbs уточнять не нужно

Выходы:
Здесь хранятся pointer соседей pMbStorage каждой structure mbStorage.

</details>

**Реализация C:** [h264bsd_neighbour.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-128)

Источник: [h264bsd_neighbour.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-104) · [h264bsd_neighbour.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-66) · [Адаптер LMX: video.lm2:551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-551)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_72a3187b4728ae36"></a>
## `h264bsdInitRefPicList`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |

```c
void h264bsdInitRefPicList ( dpbStorage_t * dpb )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdInitRefPicList`](../video.lm2#L1677):**

```lm2
video\h264bsd\h264bsdInitRefPicList(input_dpb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInitRefPicList

Функциональное описание:
function для инициализации списка эталонных изображений. function просто устанавливает pointer в списке в соответствии с картинками в buffer.
Предполагается, что buffer содержит изображения, отсортированные в соответствии с тем, что стандарт H.264 говорит о исходном списке эталонных изображений.

Входы:
pointer dpb на structure данных dpb

Выходы:
field dpb 'list' инициализировано

</details>

**Реализация C:** [h264bsd_dpb.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1105)

Источник: [h264bsd_dpb.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1084) · [h264bsd_dpb.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-118) · [Адаптер LMX: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:118 (h264bsd: h264bsdInitRefPicList)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-118) · [Адаптер LMX: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)


<a id="method-capi_43ea02b036cd194e"></a>
## `h264bsdInitStorage`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

```c
void h264bsdInitStorage ( storage_t * pStorage )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdInitStorage`](../video.lm2#L1797):**

```lm2
video\h264bsd\h264bsdInitStorage(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя function: h264bsdInitStorage

Функциональное описание:
Инициализируйте structure storage. Устанавливает содержимое storage в '0', за исключением идентификаторов активных наборов parameter, которые инициализируются недопустимыми значениями.

Входы:

Выходы:
Здесь хранятся инициализированные данные pStorage.

</details>

**Реализация C:** [h264bsd_storage.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-87)

Источник: [h264bsd_storage.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-68) · [h264bsd_storage.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-158) · [Адаптер LMX: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_28e37bd1f0987b97"></a>
## `h264bsdInterPrediction`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `pMbLayer` | `@macroblockLayer_t` | Разобранные данные слоя макроблока: режимы предсказания, сведения о движении и остаточные коэффициенты. † |
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |
| `mbNum` | `u32` | Индекс текущего макроблока в растровом порядке изображения. † |
| `image` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `data` | `@u8` | Буфер отсчётов макроблока для восстановленных либо предсказанных значений яркости и цветности. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdInterPrediction ( mbStorage_t * pMb , macroblockLayer_t * pMbLayer , dpbStorage_t * dpb , u32 mbNum , image_t * image , u8 * data )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка в прогнозировании вектора движения

------------------------------------------------------------------------------

**Форма вызова [`h264bsdInterPrediction`](../video.lm2#L429):**

```lm2
video\h264bsd\h264bsdInterPrediction(input_pMb input_pMbLayer input_dpb input_mbNum input_image input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInterPrediction

Функциональное описание:
Обрабатывает один промежуточный макроблок. Выполняет прогнозирование вектора движения и восстанавливает макроблок прогнозирования. Записывает окончательный макроблок (прогноз + остаток) в выходное изображение (currImage).

Входы:
pMb pointer на информацию, специфичную для макроблока pMbLayer pointer на текущие данные макроблока из stream dpb pointer на buffer декодированного изображения mbNum текущий номер макроблока
currImage pointer на pointer выходных данных изображения, где будет храниться прогнозируемый макроблок

Выходы:
structure pMb обновляется текущим макроблоком. currImage текущий макроблок записывается в изображение. Прогноз данных сохраняется здесь.

</details>

**Реализация C — варианты исходников:** [h264bsd_inter_prediction.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=ru#line-198) · [h264bsd_inter_prediction.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=ru#line-361)

Источник: [h264bsd_inter_prediction.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=ru#line-171) · [h264bsd_inter_prediction.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.h&lang=ru#line-53) · [Адаптер LMX: video.lm2:410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-410)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_292820b9aef5ab22"></a>
## `h264bsdInterpolateChromaHor`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pRef` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `predPartChroma` | `@u8` | Буфер для интерполированных отсчётов цветности предсказываемой части. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `xFrac` | `u32` | Дробное горизонтальное смещение движения в восьмых долях отсчёта цветности. † |
| `chromaPartWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `chromaPartHeight` | `u32` | Высота предсказываемой части в отсчётах. † |

```c
void h264bsdInterpolateChromaHor ( u8 * pRef , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 xFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateChromaHor`](../video.lm2#L1340):**

```lm2
video\h264bsd\h264bsdInterpolateChromaHor(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_chromaPartWidth input_chromaPartHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInterpolateChromaHor

Функциональное описание:
Эта function выполняет интерполяцию цветности в горизонтальном направлении. Перелив производится только в случае необходимости. Опорное изображение (pRef) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).

Входы:
pRef pointer на опорный frame Cb верхний левый угол x0 integer координата x для прогнозирования y0 integer координата y для прогнозирования ширина ширина опорного frame цветность в пикселях высота высота цветности опорного frame в пикселях xFrac горизонтальная доля для прогнозирования в 1/8 пикселях chromaPartWidth ширина прогнозируемая часть в пикселях chromaPartHeight высота прогнозируемой части в пикселях
Выходы:
predPartChroma pointer, куда записывается предсказанная часть

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-109)

Источник: [h264bsd_reconstruct.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-86) · [h264bsd_reconstruct.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-83) · [Адаптер LMX: video.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1325)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:83 (h264bsd: h264bsdInterpolateChromaHor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-83) · [Адаптер LMX: video.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1325)


<a id="method-capi_8a07b90eb85010f2"></a>
## `h264bsdInterpolateChromaHorVer`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `predPartChroma` | `@u8` | Буфер для интерполированных отсчётов цветности предсказываемой части. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `xFrac` | `u32` | Дробное горизонтальное смещение движения в восьмых долях отсчёта цветности. † |
| `yFrac` | `u32` | Дробное вертикальное смещение движения в восьмых долях отсчёта цветности. † |
| `chromaPartWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `chromaPartHeight` | `u32` | Высота предсказываемой части в отсчётах. † |

```c
void h264bsdInterpolateChromaHorVer ( u8 * ref , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 xFrac , u32 yFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateChromaHorVer`](../video.lm2#L1479):**

```lm2
video\h264bsd\h264bsdInterpolateChromaHorVer(input_ref input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_yFrac input_chromaPartWidth input_chromaPartHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInterpolateChromaHorVer

Функциональное описание:
Эта function выполняет интерполяцию цветности в горизонтальном и вертикальном направлении. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-301)

Источник: [h264bsd_reconstruct.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-289) · [h264bsd_reconstruct.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-105) · [Адаптер LMX: video.lm2:1463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1463)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:105 (h264bsd: h264bsdInterpolateChromaHorVer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-105) · [Адаптер LMX: video.lm2:1463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1463)


<a id="method-capi_abc96977cdd27008"></a>
## `h264bsdInterpolateChromaVer`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pRef` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `predPartChroma` | `@u8` | Буфер для интерполированных отсчётов цветности предсказываемой части. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `yFrac` | `u32` | Дробное вертикальное смещение движения в восьмых долях отсчёта цветности. † |
| `chromaPartWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `chromaPartHeight` | `u32` | Высота предсказываемой части в отсчётах. † |

```c
void h264bsdInterpolateChromaVer ( u8 * pRef , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 yFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateChromaVer`](../video.lm2#L1359):**

```lm2
video\h264bsd\h264bsdInterpolateChromaVer(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_yFrac input_chromaPartWidth input_chromaPartHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInterpolateChromaVer

Функциональное описание:
Эта function выполняет интерполяцию цветности в вертикальном направлении.
Перелив производится только в случае необходимости. Опорное изображение (pRef) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-205)

Источник: [h264bsd_reconstruct.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-193) · [h264bsd_reconstruct.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-94) · [Адаптер LMX: video.lm2:1344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1344)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:94 (h264bsd: h264bsdInterpolateChromaVer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-94) · [Адаптер LMX: video.lm2:1344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1344)


<a id="method-capi_329ffed4f5c73b8b"></a>
## `h264bsdInterpolateHorHalf`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `mb` | `@u8` | Буфер макроблока для интерполированных отсчётов предсказания яркости. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |

```c
void h264bsdInterpolateHorHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateHorHalf`](../video.lm2#L1294):**

```lm2
video\h264bsd\h264bsdInterpolateHorHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInterpolateHorHalf

Функциональное описание:
function для выполнения горизонтальной интерполяции положения пикселя 'b' для блока. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-742)

Источник: [h264bsd_reconstruct.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-730) · [h264bsd_reconstruct.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-138) · [Адаптер LMX: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:138 (h264bsd: h264bsdInterpolateHorHalf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-138) · [Адаптер LMX: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)


<a id="method-capi_df782ee064db3416"></a>
## `h264bsdInterpolateHorQuarter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `mb` | `@u8` | Буфер макроблока для интерполированных отсчётов предсказания яркости. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |
| `horOffset` | `u32` | Выбирает горизонтальную четверть отсчёта по одну из сторон от полуотсчётного предсказания. † |

```c
void h264bsdInterpolateHorQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horOffset )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateHorQuarter`](../video.lm2#L1396):**

```lm2
video\h264bsd\h264bsdInterpolateHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
```

**Реализация C:** [h264bsd_reconstruct.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-865)

Источник: [h264bsd_reconstruct.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-148) · [Адаптер LMX: video.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1382)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:148 (h264bsd: h264bsdInterpolateHorQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-148) · [Адаптер LMX: video.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1382)


<a id="method-capi_c8d1cabd6db659b9"></a>
## `h264bsdInterpolateHorVerQuarter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `mb` | `@u8` | Буфер макроблока для интерполированных отсчётов предсказания яркости. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |
| `horVerOffset` | `u32` | Двухбитный выбор горизонтального и вертикального положения четверти отсчёта. † |

```c
void h264bsdInterpolateHorVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horVerOffset )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateHorVerQuarter`](../video.lm2#L1427):**

```lm2
video\h264bsd\h264bsdInterpolateHorVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horVerOffset)
```

**Реализация C:** [h264bsd_reconstruct.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1003)

Источник: [h264bsd_reconstruct.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-159) · [Адаптер LMX: video.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1413)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:159 (h264bsd: h264bsdInterpolateHorVerQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-159) · [Адаптер LMX: video.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1413)


<a id="method-capi_20e234fad4438fd9"></a>
## `h264bsdInterpolateMidHalf`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `mb` | `@u8` | Буфер макроблока для интерполированных отсчётов предсказания яркости. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |

```c
void h264bsdInterpolateMidHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateMidHalf`](../video.lm2#L1307):**

```lm2
video\h264bsd\h264bsdInterpolateMidHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInterpolateMidHalf

Функциональное описание:
function для выполнения горизонтальной и вертикальной интерполяции положения пикселя 'j' для блока. Перелив производится только в случае необходимости.
Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1209)

Источник: [h264bsd_reconstruct.c:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1197) · [h264bsd_reconstruct.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-170) · [Адаптер LMX: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:170 (h264bsd: h264bsdInterpolateMidHalf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-170) · [Адаптер LMX: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)


<a id="method-capi_cfa505135aa089d3"></a>
## `h264bsdInterpolateMidHorQuarter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `mb` | `@u8` | Буфер макроблока для интерполированных отсчётов предсказания яркости. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |
| `horOffset` | `u32` | Выбирает горизонтальную четверть отсчёта по одну из сторон от полуотсчётного предсказания. † |

```c
void h264bsdInterpolateMidHorQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horOffset )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateMidHorQuarter`](../video.lm2#L1409):**

```lm2
video\h264bsd\h264bsdInterpolateMidHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
```

**Реализация C:** [h264bsd_reconstruct.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1599)

Источник: [h264bsd_reconstruct.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-191) · [Адаптер LMX: video.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1382)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:191 (h264bsd: h264bsdInterpolateMidHorQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-191) · [Адаптер LMX: video.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1382)


<a id="method-capi_17d2cec8eb918880"></a>
## `h264bsdInterpolateMidVerQuarter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `mb` | `@u8` | Буфер макроблока для интерполированных отсчётов предсказания яркости. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |
| `verOffset` | `u32` | Выбирает вертикальную четверть отсчёта по одну из сторон от полуотсчётного предсказания. † |

```c
void h264bsdInterpolateMidVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 verOffset )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateMidVerQuarter`](../video.lm2#L1445):**

```lm2
video\h264bsd\h264bsdInterpolateMidVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
```

**Реализация C:** [h264bsd_reconstruct.c:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1395)

Источник: [h264bsd_reconstruct.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-180) · [Адаптер LMX: video.lm2:1431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1431)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:180 (h264bsd: h264bsdInterpolateMidVerQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-180) · [Адаптер LMX: video.lm2:1431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1431)


<a id="method-capi_b712f13b26b16e2b"></a>
## `h264bsdInterpolateVerHalf`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `mb` | `@u8` | Буфер макроблока для интерполированных отсчётов предсказания яркости. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |

```c
void h264bsdInterpolateVerHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateVerHalf`](../video.lm2#L1320):**

```lm2
video\h264bsd\h264bsdInterpolateVerHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdInterpolateVerHalf

Функциональное описание:
function для выполнения вертикальной интерполяции положения пикселя 'h' для блока. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-490)

Источник: [h264bsd_reconstruct.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-478) · [h264bsd_reconstruct.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-117) · [Адаптер LMX: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:117 (h264bsd: h264bsdInterpolateVerHalf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-117) · [Адаптер LMX: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)


<a id="method-capi_ef7fc9fd00a72f6b"></a>
## `h264bsdInterpolateVerQuarter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ref` | `@u8` | Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края. † |
| `mb` | `@u8` | Буфер макроблока для интерполированных отсчётов предсказания яркости. † |
| `x0` | `i32` | Целая горизонтальная координата требуемого блока предсказания либо опорного блока. † |
| `y0` | `i32` | Целая вертикальная координата требуемого блока предсказания либо опорного блока. † |
| `width` | `u32` | Ширина опорной плоскости отсчётов в пикселях. † |
| `height` | `u32` | Высота опорной плоскости отсчётов в пикселях. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |
| `verOffset` | `u32` | Выбирает вертикальную четверть отсчёта по одну из сторон от полуотсчётного предсказания. † |

```c
void h264bsdInterpolateVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 verOffset )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdInterpolateVerQuarter`](../video.lm2#L1458):**

```lm2
video\h264bsd\h264bsdInterpolateVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
```

**Реализация C:** [h264bsd_reconstruct.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-608)

Источник: [h264bsd_reconstruct.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-127) · [Адаптер LMX: video.lm2:1431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1431)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:127 (h264bsd: h264bsdInterpolateVerQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-127) · [Адаптер LMX: video.lm2:1431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1431)


<a id="method-capi_446275260a8f3a01"></a>
## `h264bsdIntra16x16Prediction`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `data` | `@u8` | Буфер отсчётов макроблока для восстановленных либо предсказанных значений яркости и цветности. † |
| `residual` | `@[][16]i32` | Остаточные блоки преобразования, добавляемые к предсказанным значениям отсчётов. † |
| `above` | `@u8` | Уже восстановленные отсчёты верхних соседей для внутрикадрового предсказания. † |
| `left` | `@u8` | Уже восстановленные отсчёты левых соседей для внутрикадрового предсказания. † |
| `constrainedIntraPred` | `u32` | Ненулевое значение запрещает использовать соседние межкадровые макроблоки для внутрикадрового предсказания. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdIntra16x16Prediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 constrainedIntraPred )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdIntra16x16Prediction`](../video.lm2#L502):**

```lm2
video\h264bsd\h264bsdIntra16x16Prediction(input_pMb input_data input_residual input_above input_left input_constrainedIntraPred)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: Intra16x16Prediction

Функциональное описание:
Выполните режим внутреннего прогнозирования 16x16 для пикселей яркости и добавьте остаток в прогноз. Полученные пиксели яркости сохраняются в array макроблоков 'data'.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_intra_prediction.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-627)

Источник: [h264bsd_intra_prediction.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-616) · [h264bsd_intra_prediction.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-58) · [Адаптер LMX: video.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-486)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3ba0fd1fdcdb8fbf"></a>
## `h264bsdIntra4x4Prediction`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `data` | `@u8` | Буфер отсчётов макроблока для восстановленных либо предсказанных значений яркости и цветности. † |
| `mbLayer` | `@macroblockLayer_t` | Разобранные данные слоя макроблока: режимы предсказания, сведения о движении и остаточные коэффициенты. † |
| `above` | `@u8` | Уже восстановленные отсчёты верхних соседей для внутрикадрового предсказания. † |
| `left` | `@u8` | Уже восстановленные отсчёты левых соседей для внутрикадрового предсказания. † |
| `constrainedIntraPred` | `u32` | Ненулевое значение запрещает использовать соседние межкадровые макроблоки для внутрикадрового предсказания. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdIntra4x4Prediction ( mbStorage_t * pMb , u8 * data , macroblockLayer_t * mbLayer , u8 * above , u8 * left , u32 constrainedIntraPred )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdIntra4x4Prediction`](../video.lm2#L546):**

```lm2
video\h264bsd\h264bsdIntra4x4Prediction(input_pMb input_data input_mbLayer input_above input_left input_constrainedIntraPred)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: Intra4x4Prediction

Функциональное описание:
Выполните внутреннее предсказание 4x4 для пикселей яркости и добавьте остаток в предсказание. Полученные пиксели яркости сохраняются в array макроблоков 'data'. Режим внутреннего прогнозирования 4x4 для каждого блока хранится в structure 'pMb'.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_intra_prediction.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-701)

Источник: [h264bsd_intra_prediction.c:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-689) · [h264bsd_intra_prediction.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-55) · [Адаптер LMX: video.lm2:529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-529)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4b894d0350c67b9c"></a>
## `h264bsdIntraChromaPrediction`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `data` | `@u8` | Буфер отсчётов макроблока для восстановленных либо предсказанных значений яркости и цветности. † |
| `residual` | `@[][16]i32` | Остаточные блоки преобразования, добавляемые к предсказанным значениям отсчётов. † |
| `above` | `@u8` | Уже восстановленные отсчёты верхних соседей для внутрикадрового предсказания. † |
| `left` | `@u8` | Уже восстановленные отсчёты левых соседей для внутрикадрового предсказания. † |
| `predMode` | `u32` | Режим внутрикадрового предсказания цветности, выбирающий направленное либо постоянное предсказание. † |
| `constrainedIntraPred` | `u32` | Ненулевое значение запрещает использовать соседние межкадровые макроблоки для внутрикадрового предсказания. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdIntraChromaPrediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 predMode , u32 constrainedIntraPred )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdIntraChromaPrediction`](../video.lm2#L524):**

```lm2
video\h264bsd\h264bsdIntraChromaPrediction(input_pMb input_data input_residual input_above input_left input_predMode input_constrainedIntraPred)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: IntraChromaPrediction

Функциональное описание:
Выполните внутреннее предсказание для пикселей цветности и добавьте остаток в предсказание. Полученные пиксели цветности сохраняются в 'data'.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_intra_prediction.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-845)

Источник: [h264bsd_intra_prediction.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-835) · [h264bsd_intra_prediction.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-61) · [Адаптер LMX: video.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-507)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_d905bc8433842a0e"></a>
## `h264bsdIntraPrediction`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `mbLayer` | `@macroblockLayer_t` | Разобранные данные слоя макроблока: режимы предсказания, сведения о движении и остаточные коэффициенты. † |
| `image` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `mbNum` | `u32` | Индекс текущего макроблока в растровом порядке изображения. † |
| `constrainedIntraPred` | `u32` | Ненулевое значение запрещает использовать соседние межкадровые макроблоки для внутрикадрового предсказания. † |
| `data` | `@u8` | Буфер отсчётов макроблока для восстановленных либо предсказанных значений яркости и цветности. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdIntraPrediction ( mbStorage_t * pMb , macroblockLayer_t * mbLayer , image_t * image , u32 mbNum , u32 constrainedIntraPred , u8 * data )
```

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка во внутреннем прогнозировании

------------------------------------------------------------------------------

**Форма вызова [`h264bsdIntraPrediction`](../video.lm2#L481):**

```lm2
video\h264bsd\h264bsdIntraPrediction(input_pMb input_mbLayer input_image input_mbNum input_constrainedIntraPred input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdIntraPrediction

Функциональное описание:
Обрабатывает один внутренний макроблок. Выполняет внутреннее прогнозирование, используя указанный режим прогнозирования. Записывает итоговый макроблок (прогноз + остаток) в выходное изображение (изображение)

Входы:
pMb pointer на информацию, специфичную для макроблока mbLayer pointer на текущие данные макроблока из изображения stream, pointer на выходное изображение mbNum текущий номер макроблока constrainedIntraPred flag, указывающий, используются ли соседние промежуточные макроблоки во внутреннем pointer данных прогнозирования, где будет храниться выходной макроблок

Выходы:
structure pMb обновляется с использованием текущего изображения макроблока. Текущий макроблок записывается в данные изображения. Здесь хранится текущий макроблок.

</details>

**Реализация C:** [h264bsd_intra_prediction.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-478)

Источник: [h264bsd_intra_prediction.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-450) · [h264bsd_intra_prediction.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-462)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_9d64f73680fc2cfa"></a>
## `h264bsdIsByteAligned`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdIsByteAligned ( strmData_t * )
```

**Результат:** stream TRUE выровнен по byte. stream FALSE не выровнен по byte.

------------------------------------------------------------------------------

**Форма вызова [`h264bsdIsByteAligned`](../video.lm2#L1824):**

```lm2
video\h264bsd\h264bsdIsByteAligned(input_arg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdIsByteAligned

Функциональное описание:
Проверьте, выровнена ли текущая позиция stream по byte.

Входы:
pStrmData pointer на structure данных stream

Выходы:
нет

</details>

**Реализация C:** [h264bsd_stream.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-230)

Источник: [h264bsd_stream.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-211) · [h264bsd_stream.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=ru#line-65) · [Адаптер LMX: video.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1816) · [h264bsd_stream.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-230)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_244dbf9ddb9f073f"></a>
## `h264bsdIsEndOfPicture`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdIsEndOfPicture ( storage_t * pStorage )
```

**Результат:** HANTRO_TRUE конец изображения HANTRO_FALSE нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdIsEndOfPicture`](../video.lm2#L1724):**

```lm2
video\h264bsd\h264bsdIsEndOfPicture(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdIsEndOfPicture

Функциональное описание:
Определите, находится ли декодер в конце изображения. Эта информация необходима для определения того, когда следует выполнять процессы деблокирующей фильтрации и маркировки опорного изображения.

Если декодер обрабатывает первичные фрагменты, return value определяется путем проверки значения numDecodedMbs в storage. С другой стороны, если декодер обрабатывает избыточные фрагменты, numDecodedMbs может не содержать достоверной информацииa, и каждый макроблок необходимо проверять отдельно.

Входы:
pStorage pointer на structure хранения

Выходы:
нет

</details>

**Реализация C:** [h264bsd_storage.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-528)

Источник: [h264bsd_storage.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-501) · [h264bsd_storage.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-161) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4ca6aeee957e07bd"></a>
## `h264bsdIsNeighbourAvailable`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMb` | `@mbStorage_t` | Состояние макроблока H.264. † |
| `pNeighbour` | `@mbStorage_t` | Состояние макроблока H.264. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdIsNeighbourAvailable ( mbStorage_t * pMb , mbStorage_t * pNeighbour )
```

**Результат:** Сосед TRUE доступен Сосед FALSE недоступен

------------------------------------------------------------------------------

**Форма вызова [`h264bsdIsNeighbourAvailable`](../video.lm2#L1691):**

```lm2
video\h264bsd\h264bsdIsNeighbourAvailable(input_pMb input_pNeighbour)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdIsNeighbourAvailable

Функциональное описание:
Проверьте, доступен ли соседний макроблок. Соседний макроблок считается доступным, если он находится внутри изображения и принадлежит тому же слайсу, что и текущий макроблок.

Входы:
pMb pointer на текущий макроблок pNeighbour pointer на соседний макроблок

Выходы:
нет

</details>

**Реализация C:** [h264bsd_neighbour.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-370)

Источник: [h264bsd_neighbour.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-348) · [h264bsd_neighbour.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-71) · [Адаптер LMX: video.lm2:1682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1682)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4f267c23a1fa8cd7"></a>
## `h264bsdIsStartOfPicture`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdIsStartOfPicture ( storage_t * pStorage )
```

**Результат:** HANTRO_TRUE новое изображение запускается HANTRO_FALSE не запускается

------------------------------------------------------------------------------

**Форма вызова [`h264bsdIsStartOfPicture`](../video.lm2#L1732):**

```lm2
video\h264bsd\h264bsdIsStartOfPicture(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdIsStartOfPicture

Функциональное описание:
Определите, находится ли декодер в начале изображения. Эта информация необходима для принятия решения о том, следует ли вызывать function h264bsdActivateParamSets и h264bsdCheckGapsInFrameNum. function считает, что новое изображение начинается, если заголовки слайсов не были успешно декодированы для текущей единицы доступа.

Входы:
pStorage pointer на structure хранения

Выходы:
нет

</details>

**Реализация C:** [h264bsd_storage.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-486)

Источник: [h264bsd_storage.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-463) · [h264bsd_storage.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-160) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_d0a5348bd356ca82"></a>
## `h264bsdMarkDecRefPic`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |
| `mark` | `@decRefPicMarking_t` | Разобранные указания пометки опорных изображений для хранения краткосрочных и долгосрочных опор. † |
| `image` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `frameNum` | `u32` | Кодированный номер кадра, назначенный опорному изображению. † |
| `picOrderCnt` | `i32` | Счётчик порядка изображения для его размещения в порядке показа. † |
| `isIdr` | `u32` | Флаг изображения мгновенного обновления декодера, сбрасывающего зависимости от опорных изображений. † |
| `picId` | `u32` | Присвоенный приложением идентификатор изображения, сохраняемый для последующего вывода. † |
| `numErrMbs` | `u32` | Число ошибочных макроблоков изображения, скрытых восстановлением. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdMarkDecRefPic ( dpbStorage_t * dpb , decRefPicMarking_t * mark , image_t * image , u32 frameNum , i32 picOrderCnt , u32 isIdr , u32 picId , u32 numErrMbs )
```

**Результат:** HANTRO_OK успех HANTRO_NOK неудача

------------------------------------------------------------------------------

**Форма вызова [`h264bsdMarkDecRefPic`](../video.lm2#L189):**

```lm2
video\h264bsd\h264bsdMarkDecRefPic(input_dpb input_mark input_image input_frameNum input_picOrderCnt input_isIdr input_picId input_numErrMbs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdMarkDecRefPic

Функциональное описание:
function для выполнения процесса маркировки эталонного изображения. Эту function следует вызывать как для эталонных, так и для неэталонных изображений.  Нестандартные изображения должны иметь pointer отметки, установленный на NULL.

Входы:
dpb pointer на structure данных DPB mark pointer на опорное изображение команды маркировки pointer изображения на текущее изображение, которое должно быть помещено в buffer frameNum номер frame текущего изображения picOrderCnt счетчик порядка изображений для текущего изображения isIdr flag, указывающий, является ли текущее изображение изображением IDR currentPicId идентификатор текущего изображения из приложения, сохраненный вместе с изображением numErrMbs количество скрытых макроблоков в текущем изображении, сохраненное вместе с изображением

Выходы:
dpb 'buffer' изменен, возможные выходные frame помещены в 'outBuf'.

</details>

**Реализация C:** [h264bsd_dpb.c:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-629)

Источник: [h264bsd_dpb.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-596) · [h264bsd_dpb.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-130) · [Адаптер LMX: video.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-167)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:130 (h264bsd: h264bsdMarkDecRefPic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-130) · [Адаптер LMX: video.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-167)


<a id="method-capi_4def623b1bb73491"></a>
## `h264bsdMarkSliceCorrupted`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `firstMbInSlice` | `u32` | Адрес первого макроблока среза, помечаемого как повреждённый. † |

```c
void h264bsdMarkSliceCorrupted ( storage_t * pStorage , u32 firstMbInSlice )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdMarkSliceCorrupted`](../video.lm2#L744):**

```lm2
video\h264bsd\h264bsdMarkSliceCorrupted(input_pStorage input_firstMbInSlice)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.3 Имя function: h264bsdMarkSliceCorrupted

Функциональное описание:
Пометить макроблоки среза как поврежденные. Если в storage слайсов установлен lastMbAddr -> picWidhtInMbs (или хотя бы 10), макроблоки обратно из lastMbAddr помечаются как поврежденные. Однако, если lastMbAddr не установлен -> помечаются все макроблоки среза.

Входы:
pStorage pointer на structure хранения firstMbInSlice адрес первого макроблока в слайсе, он идентифицирует слайс, который должен быть помечен как поврежденный

Выходы:
pStorage        mbStorage  для поврежденных макроблоков обновлено

</details>

**Реализация C:** [h264bsd_slice_data.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=ru#line-298)

Источник: [h264bsd_slice_data.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=ru#line-275) · [h264bsd_slice_data.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.h&lang=ru#line-57) · [Адаптер LMX: video.lm2:736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-736)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_18db15f107ca08ac"></a>
## `h264bsdMatrixCoefficients`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdMatrixCoefficients ( storage_t * pStorage )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdMatrixCoefficients`](../video.lm2#L1738):**

```lm2
video\h264bsd\h264bsdMatrixCoefficients(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdMatrixCoefficients

Функциональное описание:
Получите значение matrix_coefficients, полученное в данных VUI.

Входы:
pStorage pointer на structure хранения

Выходы:
значение matrix_coefficients, если получено 2, в противном случае (это значение по умолчанию)

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_decoder.c:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-928)

Источник: [h264bsd_decoder.c:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-912) · [h264bsd_decoder.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-77) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:77 (h264bsd: h264bsdMatrixCoefficients)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-77) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)


<a id="method-capi_a460881b55ccd7a0"></a>
## `h264bsdMbPartPredMode`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbType` | `mbType_e` | Кодированный тип макроблока, определяющий разбиение и режим предсказания. † |

**Тип результата LMX:** `mbPartPredMode_e`.

```c
mbPartPredMode_e h264bsdMbPartPredMode ( mbType_e mbType )
```

**Нативный результат:** `mbPartPredMode_e`.

**Форма вызова [`h264bsdMbPartPredMode`](../video.lm2#L146):**

```lm2
video\h264bsd\h264bsdMbPartPredMode(input_mbType)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdMbPartPredMode

Функциональное описание:
Возвращает режим прогнозирования type макроблока.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_macroblock_layer.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-254)

Источник: [h264bsd_macroblock_layer.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-245) · [h264bsd_macroblock_layer.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-206) · [Адаптер LMX: video.lm2:140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-140)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_2e010c3bc7e85ca7"></a>
## `h264bsdMoreRbspData`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdMoreRbspData ( strmData_t * strmData )
```

**Результат:** HANTRO_TRUE данных больше HANTRO_FALSE данных больше нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdMoreRbspData`](../video.lm2#L1847):**

```lm2
video\h264bsd\h264bsdMoreRbspData(input_strmData)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.3 function: h264bsdMoreRbspData

Функциональное описание:
Проверьте, есть ли еще данные в текущем RBSP. Стандарт определяет эту function так, чтобы было больше данных, если
-осталось более 8 bit или
-последние bit не являются завершающими bit RBSP

Входы:
pStrmData pointer на structure данных stream

Выходы:
нет

</details>

**Реализация C:** [h264bsd_util.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-172)

Источник: [h264bsd_util.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-150) · [h264bsd_util.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-172) · [Адаптер LMX: video.lm2:1839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1839)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7077fa7d821a036d"></a>
## `h264bsdNeighbour4x4BlockA`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blockIndex` | `u32` | Индекс текущего блока 4×4 для поиска требуемого соседа. † |

**Тип результата LMX:** `const: @neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockA ( u32 blockIndex )
```

**Результат:** pointer на соседнюю structure

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNeighbour4x4BlockA`](../video.lm2#L1985):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockA(input_blockIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNeighbour4x4BlockA

Функциональное описание:
Получите левый сосед блока. function возвращает pointer на таблицу, определенную в начале файла.

Входы:
blockIndex указывает блок, соседи которого нужны.

Выходы:

</details>

**Реализация C:** [h264bsd_neighbour.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-242)

Источник: [h264bsd_neighbour.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-224) · [h264bsd_neighbour.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-73) · [Адаптер LMX: video.lm2:1977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_441e5a3b61c0859f"></a>
## `h264bsdNeighbour4x4BlockB`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blockIndex` | `u32` | Индекс текущего блока 4×4 для поиска требуемого соседа. † |

**Тип результата LMX:** `const: @neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockB ( u32 blockIndex )
```

**Результат:** pointer на соседнюю structure

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNeighbour4x4BlockB`](../video.lm2#L1993):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockB(input_blockIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNeighbour4x4BlockB

Функциональное описание:
Поднимитесь выше соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

Входы:
blockIndex указывает блок, соседи которого нужны.

Выходы:

</details>

**Реализация C:** [h264bsd_neighbour.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-273)

Источник: [h264bsd_neighbour.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-255) · [h264bsd_neighbour.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:1977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_da7708e07403da08"></a>
## `h264bsdNeighbour4x4BlockC`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blockIndex` | `u32` | Индекс текущего блока 4×4 для поиска требуемого соседа. † |

**Тип результата LMX:** `const: @neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockC ( u32 blockIndex )
```

**Результат:** pointer на соседнюю structure

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNeighbour4x4BlockC`](../video.lm2#L2001):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockC(input_blockIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNeighbour4x4BlockC

Функциональное описание:
Найдите правого соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

Входы:
blockIndex указывает блок, соседи которого нужны.

Выходы:

</details>

**Реализация C:** [h264bsd_neighbour.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-304)

Источник: [h264bsd_neighbour.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-286) · [h264bsd_neighbour.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-75) · [Адаптер LMX: video.lm2:1977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7d5e1c50547e4214"></a>
## `h264bsdNeighbour4x4BlockD`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blockIndex` | `u32` | Индекс текущего блока 4×4 для поиска требуемого соседа. † |

**Тип результата LMX:** `const: @neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockD ( u32 blockIndex )
```

**Результат:** pointer на соседнюю structure

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNeighbour4x4BlockD`](../video.lm2#L2009):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockD(input_blockIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNeighbour4x4BlockD

Функциональное описание:
Получить верхнего левого соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

Входы:
blockIndex указывает блок, соседи которого нужны.

Выходы:

</details>

**Реализация C:** [h264bsd_neighbour.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-335)

Источник: [h264bsd_neighbour.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-317) · [h264bsd_neighbour.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-76) · [Адаптер LMX: video.lm2:1977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_5126d8296006af97"></a>
## `h264bsdNextMbAddress`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSliceGroupMap` | `@u32` | Карта соответствия адресов макроблоков идентификаторам групп срезов. † |
| `picSizeInMbs` | `u32` | Полное число макроблоков одного изображения. † |
| `currMbAddr` | `u32` | Текущий адрес макроблока, после которого ищется следующий участник той же группы срезов. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdNextMbAddress ( u32 * pSliceGroupMap , u32 picSizeInMbs , u32 currMbAddr )
```

**Результат:** адрес следующего макроблока 0, если ни один из следующих макроблоков не принадлежит той же группе слайсов, что и currMbAddr

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNextMbAddress`](../video.lm2#L1239):**

```lm2
video\h264bsd\h264bsdNextMbAddress(input_pSliceGroupMap input_picSizeInMbs input_currMbAddr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.4 function: h264bsdNextMbAddress

Функциональное описание:
Получить адрес следующего макроблока в текущей группе слайсов.

Входы:
pSliceGroupMap Группа слайсов для каждого макроблока picSizeInMbs Размер изображения currMbAddr с чего начать

Выходы:
нет

</details>

**Реализация C:** [h264bsd_util.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-219)

Источник: [h264bsd_util.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-197) · [h264bsd_util.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-174) · [Адаптер LMX: video.lm2:1228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1228)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c063a63c80af8cae"></a>
## `h264bsdNextOutputPicture`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `picId` | `@u32` | Принимает присвоенный приложением идентификатор возвращаемого изображения. † |
| `isIdrPic` | `@u32` | Принимает признак того, что возвращаемое изображение является изображением мгновенного обновления декодера. † |
| `numErrMbs` | `@u32` | Принимает число скрытых ошибочных макроблоков в возвращаемом изображении. † |

**Тип результата LMX:** `@u8`.

```c
u8 * h264bsdNextOutputPicture ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

**Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNextOutputPicture`](../video.lm2#L692):**

```lm2
video\h264bsd\h264bsdNextOutputPicture(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNextOutputPicture

Функциональное описание:
Получить следующее выходное изображение в порядке отображения.

Входы:
pStorage pointer на structure данных storage

Выходы:
picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

</details>

**Реализация C:** [h264bsd_decoder.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-599)

Источник: [h264bsd_decoder.c:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-577) · [h264bsd_decoder.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-69) · [Адаптер LMX: video.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-680)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:69 (h264bsd: h264bsdNextOutputPicture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-69) · [Адаптер LMX: video.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-680)


<a id="method-capi_bf0a65bd2bc1c67e"></a>
## `h264bsdNextOutputPictureBGRA`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `picId` | `@u32` | Принимает присвоенный приложением идентификатор возвращаемого изображения. † |
| `isIdrPic` | `@u32` | Принимает признак того, что возвращаемое изображение является изображением мгновенного обновления декодера. † |
| `numErrMbs` | `@u32` | Принимает число скрытых ошибочных макроблоков в возвращаемом изображении. † |

**Тип результата LMX:** `@u32`.

```c
u32 * h264bsdNextOutputPictureBGRA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

**Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNextOutputPictureBGRA`](../video.lm2#L654):**

```lm2
video\h264bsd\h264bsdNextOutputPictureBGRA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNextOutputPictureRGBA

Функциональное описание:
Получите следующее выходное изображение в порядке отображения, преобразованное в BGRA.
BGRA  — цветовой format, наиболее часто используемый Windows.

Входы:
pStorage pointer на structure данных storage

Выходы:
picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

</details>

**Реализация C:** [h264bsd_decoder.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-690)

Источник: [h264bsd_decoder.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-668) · [h264bsd_decoder.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-71) · [Адаптер LMX: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:71 (h264bsd: h264bsdNextOutputPictureBGRA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-71) · [Адаптер LMX: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)


<a id="method-capi_f7978bacba2f298c"></a>
## `h264bsdNextOutputPictureRGBA`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `picId` | `@u32` | Принимает присвоенный приложением идентификатор возвращаемого изображения. † |
| `isIdrPic` | `@u32` | Принимает признак того, что возвращаемое изображение является изображением мгновенного обновления декодера. † |
| `numErrMbs` | `@u32` | Принимает число скрытых ошибочных макроблоков в возвращаемом изображении. † |

**Тип результата LMX:** `@u32`.

```c
u32 * h264bsdNextOutputPictureRGBA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

**Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNextOutputPictureRGBA`](../video.lm2#L665):**

```lm2
video\h264bsd\h264bsdNextOutputPictureRGBA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNextOutputPictureRGBA

Функциональное описание:
Получите следующее выходное изображение в порядке отображения, преобразованное в RGBA.
RGBA  — цветовой format, наиболее часто используемый OpenGL.

Входы:
pStorage pointer на structure данных storage

Выходы:
picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

</details>

**Реализация C:** [h264bsd_decoder.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-648)

Источник: [h264bsd_decoder.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-626) · [h264bsd_decoder.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-70) · [Адаптер LMX: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:70 (h264bsd: h264bsdNextOutputPictureRGBA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-70) · [Адаптер LMX: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)


<a id="method-capi_15de9c4d105ffd52"></a>
## `h264bsdNextOutputPictureYCbCrA`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `picId` | `@u32` | Принимает присвоенный приложением идентификатор возвращаемого изображения. † |
| `isIdrPic` | `@u32` | Принимает признак того, что возвращаемое изображение является изображением мгновенного обновления декодера. † |
| `numErrMbs` | `@u32` | Принимает число скрытых ошибочных макроблоков в возвращаемом изображении. † |

**Тип результата LMX:** `@u32`.

```c
u32 * h264bsdNextOutputPictureYCbCrA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

**Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

------------------------------------------------------------------------------

**Форма вызова [`h264bsdNextOutputPictureYCbCrA`](../video.lm2#L676):**

```lm2
video\h264bsd\h264bsdNextOutputPictureYCbCrA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNextOutputPictureYCbCrA

Функциональное описание:
Получите следующее выходное изображение в порядке отображения, преобразованное в YCbCrA.
YCbCrA — это format 4:4:4 , в котором используются пиксели u32, где MSB — альфа.

Входы:
pStorage pointer на structure данных storage

Выходы:
picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

</details>

**Реализация C:** [h264bsd_decoder.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-732)

Источник: [h264bsd_decoder.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-710) · [h264bsd_decoder.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-72) · [Адаптер LMX: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:72 (h264bsd: h264bsdNextOutputPictureYCbCrA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-72) · [Адаптер LMX: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)


<a id="method-capi_8c122af9a1d95035"></a>
## `h264bsdNumMbPart`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbType` | `mbType_e` | Кодированный тип макроблока, определяющий разбиение и режим предсказания. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdNumMbPart ( mbType_e mbType )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdNumMbPart`](../video.lm2#L156):**

```lm2
video\h264bsd\h264bsdNumMbPart(input_mbType)
```

<a id="worked-capi_8c122af9a1d95035"></a>
**Пример на LMX · `h264bsdNumMbPart`**

Соберём входные данные для `h264bsdNumMbPart` в одном описании метода.

```lm2
ReadH264bsdNumMbPart:
    video\h264bsd\mbType_e: mbType
    return: video\h264bsd\u32
    run:
        return: video\h264bsd\h264bsdNumMbPart(mbType)
```

При вызове `run` получим значение типа `u32`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNumMbPart

Функциональное описание:
Возвращает количество разделов макроблока в type макроблока.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_macroblock_layer.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-282)

Источник: [h264bsd_macroblock_layer.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-273) · [h264bsd_macroblock_layer.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-195) · [Адаптер LMX: video.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-150)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4d9d9dcc53e87aab"></a>
## `h264bsdNumSubMbPart`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `subMbType` | `subMbType_e` | Кодированный тип подмакроблока, определяющий его части и режим предсказания. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdNumSubMbPart ( subMbType_e subMbType )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdNumSubMbPart`](../video.lm2#L1960):**

```lm2
video\h264bsd\h264bsdNumSubMbPart(input_subMbType)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdNumSubMbPart

Функциональное описание:
Возвращает количество подразделов в type субмакроблока.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_macroblock_layer.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-318)

Источник: [h264bsd_macroblock_layer.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-309) · [h264bsd_macroblock_layer.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-196) · [Адаптер LMX: video.lm2:1954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1954)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_286216f5492e4d39"></a>
## `h264bsdPicHeight`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdPicHeight ( storage_t * pStorage )
```

**Результат:** ширина изображения 0, если наборы parameter еще не активированы

------------------------------------------------------------------------------

**Форма вызова [`h264bsdPicHeight`](../video.lm2#L1746):**

```lm2
video\h264bsd\h264bsdPicHeight(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdPicHeight

Функциональное описание:
Получить высоту изображения в макроблоках

Входы:
pStorage pointer на structure данных storage

Выходы:
нет

</details>

**Реализация C:** [h264bsd_decoder.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-806)

Источник: [h264bsd_decoder.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-787) · [h264bsd_decoder.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-75) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:75 (h264bsd: h264bsdPicHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-75) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)


<a id="method-capi_6d5be7998ad2af01"></a>
## `h264bsdPicWidth`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdPicWidth ( storage_t * pStorage )
```

**Результат:** ширина изображения 0, если наборы parameter еще не активированы

------------------------------------------------------------------------------

**Форма вызова [`h264bsdPicWidth`](../video.lm2#L1754):**

```lm2
video\h264bsd\h264bsdPicWidth(input_pStorage)
```

<a id="worked-capi_6d5be7998ad2af01"></a>
**Пример на LMX · `h264bsdPicWidth`**

Соберём входные данные для `h264bsdPicWidth` в одном описании метода.

```lm2
ReadH264bsdPicWidth:
    @video\h264bsd\storage_t: pStorage
    return: video\h264bsd\u32
    run:
        return: video\h264bsd\h264bsdPicWidth(pStorage)
```

При вызове `run` получим значение типа `u32`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdPicWidth

Функциональное описание:
Получить ширину изображения в макроблоках

Входы:
pStorage pointer на structure данных storage

Выходы:
нет

</details>

**Реализация C:** [h264bsd_decoder.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-771)

Источник: [h264bsd_decoder.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-752) · [h264bsd_decoder.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:74 (h264bsd: h264bsdPicWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)


<a id="method-capi_dc0ed52d2cdfae7c"></a>
## `h264bsdPredModeIntra16x16`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbType` | `mbType_e` | Кодированный тип макроблока, определяющий разбиение и режим предсказания. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdPredModeIntra16x16 ( mbType_e mbType )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdPredModeIntra16x16`](../video.lm2#L162):**

```lm2
video\h264bsd\h264bsdPredModeIntra16x16(input_mbType)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdPredModeIntra16x16

Функциональное описание:
Возвращает режим прогнозирования для внутреннего макроблока 16x16.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_macroblock_layer.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-919)

Источник: [h264bsd_macroblock_layer.c:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-910) · [h264bsd_macroblock_layer.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-204) · [Адаптер LMX: video.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-150)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e25035e4e205a74f"></a>
## `h264bsdPredictSamples`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@u8` | Буфер отсчётов макроблока для восстановленных либо предсказанных значений яркости и цветности. † |
| `mv` | `@mv_t` | Вектор движения, выбирающий положение опорных отсчётов для этой части. † |
| `refPic` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `xA` | `u32` | Горизонтальная координата текущего макроблока в пикселях. † |
| `yA` | `u32` | Вертикальная координата текущего макроблока в пикселях. † |
| `partX` | `u32` | Горизонтальное смещение предсказываемой части внутри макроблока. † |
| `partY` | `u32` | Вертикальное смещение предсказываемой части внутри макроблока. † |
| `partWidth` | `u32` | Ширина предсказываемой части в отсчётах. † |
| `partHeight` | `u32` | Высота предсказываемой части в отсчётах. † |

```c
void h264bsdPredictSamples ( u8 * data , mv_t * mv , image_t * refPic , u32 xA , u32 yA , u32 partX , u32 partY , u32 partWidth , u32 partHeight )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdPredictSamples`](../video.lm2#L1260):**

```lm2
video\h264bsd\h264bsdPredictSamples(input_data input_mv input_refPic input_xA input_yA input_partX input_partY input_partWidth input_partHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdPredictSamples

Функциональное описание:
Эта function восстанавливает прогноз для раздела макроблока. Прогноз либо копируется, либо интерполируется с использованием опорного frame и вектора движения. Прогнозируются как яркость, так и цветность.

Прогноз сохраняется в заданном array макроблоков (данных). Входы:
pointer данных на array макроблоков (byte 384) для вывода mv pointer на вектор движения, используемый для прогнозирования refPic pointer на structure опорного изображения xA координата x для текущего макроблока yA координата y для текущего макроблока partX offset x для раздела в макроблоке partY offset по оси Y для раздела в макроблоке partWidth Ширина раздела partHeight Высота раздела
Выходы:
array макроблоков данных (16x16+8x8+8x8), где прогнозируемый раздел сохраняется в правильной позиции

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_reconstruct.c:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1818)

Источник: [h264bsd_reconstruct.c:1793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1793) · [h264bsd_reconstruct.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:1244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1244)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:52 (h264bsd: h264bsdPredictSamples)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:1244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1244)


<a id="method-capi_7601d609de7ec625"></a>
## `h264bsdProcessBlock`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@i32` | Входные и выходные коэффициенты, заменяемые остаточными данными после обратного масштабирования и преобразования. † |
| `qp` | `u32` | Параметр квантования для обратного масштабирования остаточных коэффициентов. † |
| `skip` | `u32` | Ненулевое значение пропускает нулевой коэффициент, если постоянная компонента обрабатывается отдельно. † |
| `coeffMap` | `u32` | Младшие 16 битов отмечают ненулевые коэффициенты: бит i соответствует коэффициенту i. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdProcessBlock ( i32 * data , u32 qp , u32 skip , u32 coeffMap )
```

**Результат:** HANTRO_OK успешно обработанные данные HANTRO_NOK находятся за пределами допустимого диапазона [-512, 511]

------------------------------------------------------------------------------

**Форма вызова [`h264bsdProcessBlock`](../video.lm2#L309):**

```lm2
video\h264bsd\h264bsdProcessBlock(input_data input_qp input_skip input_coeffMap)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdProcessBlock

Функциональное описание:
function выполняет обратное зигзагообразное сканирование, обратное масштабирование и обратное преобразование для остаточного блока яркости или цветности.

Входы:
pointer данных на данные, подлежащие обработке. parameter квантования qp. Пропустить обработку данных[0], установить ненулевое значение, если коэффициент постоянного тока обрабатывается отдельно. coeffMap        16 lsb указывает, какие коэффициенты ненулевые, bit 0 (lsb) для коэффициента 0, bit 1 для коэффициента 1 и т. д.

Выходы:
данные обработанные данные

</details>

**Реализация C:** [h264bsd_transform.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-97)

Источник: [h264bsd_transform.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-73) · [h264bsd_transform.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=ru#line-50) · [Адаптер LMX: video.lm2:297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-297)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3d41c472e7d9f2f5"></a>
## `h264bsdProcessChromaDc`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@i32` | Входные и выходные коэффициенты, заменяемые остаточными данными после обратного масштабирования и преобразования. † |
| `qp` | `u32` | Параметр квантования для обратного масштабирования остаточных коэффициентов. † |

```c
void h264bsdProcessChromaDc ( i32 * data , u32 qp )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdProcessChromaDc`](../video.lm2#L284):**

```lm2
video\h264bsd\h264bsdProcessChromaDc(input_data input_qp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdProcessChromaDc

Функциональное описание:
function выполняет обратное преобразование и обратное масштабирование для блока коэффициентов цветности DC.

Входы:
pointer данных на данные, подлежащие обработке, parameter квантования qp

Выходы:
данные обработанные данные

</details>

**Реализация C:** [h264bsd_transform.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-359)

Источник: [h264bsd_transform.c:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-340) · [h264bsd_transform.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-276)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c41a555846e8967f"></a>
## `h264bsdProcessLumaDc`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@i32` | Входные и выходные коэффициенты, заменяемые остаточными данными после обратного масштабирования и преобразования. † |
| `qp` | `u32` | Параметр квантования для обратного масштабирования остаточных коэффициентов. † |

```c
void h264bsdProcessLumaDc ( i32 * data , u32 qp )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdProcessLumaDc`](../video.lm2#L292):**

```lm2
video\h264bsd\h264bsdProcessLumaDc(input_data input_qp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdProcessLumaDc

Функциональное описание:
function выполняет обратное зигзагообразное сканирование, обратное преобразование и обратное масштабирование для блока коэффициентов яркости DC.

Входы:
pointer данных на данные, подлежащие обработке, parameter квантования qp

Выходы:
данные обработанные данные

</details>

**Реализация C:** [h264bsd_transform.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-255)

Источник: [h264bsd_transform.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-236) · [h264bsd_transform.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=ru#line-51) · [Адаптер LMX: video.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-276)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_615725e872c3fa2a"></a>
## `h264bsdProfile`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdProfile ( storage_t * pStorage )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdProfile`](../video.lm2#L1760):**

```lm2
video\h264bsd\h264bsdProfile(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdProfile

Функциональное описание:
Получить информацию профиля от активного SPS

Входы:
pStorage pointer на structure хранения

Выходы:
profile — текущий profile

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_decoder.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1084)

Источник: [h264bsd_decoder.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1070) · [h264bsd_decoder.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-86) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:86 (h264bsd: h264bsdProfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-86) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)


<a id="method-capi_caa7d5da9a81d948"></a>
## `h264bsdRbspTrailingBits`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdRbspTrailingBits ( strmData_t * strmData )
```

**Результат:** HANTRO_OK      RBSP обнаружены конечные bit HANTRO_NOK в противном случае

------------------------------------------------------------------------------

**Форма вызова [`h264bsdRbspTrailingBits`](../video.lm2#L1855):**

```lm2
video\h264bsd\h264bsdRbspTrailingBits(input_strmData)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.2 function: h264bsdRbspTrailingBits

Функциональное описание:
Проверьте конечные bit payload необработанного байтового stream (RBSP), т. е. заполнение.
Остальная часть текущего byte (весь byte, если byte уже выровнен) в buffer stream должна содержать bit '1', за которым следуют ноль или более bit '0'.

Входы:
pStrmData pointer на structure данных stream

Выходы:
нет

</details>

**Реализация C:** [h264bsd_util.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-124)

Источник: [h264bsd_util.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-102) · [h264bsd_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-170) · [Адаптер LMX: video.lm2:1839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1839)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_72f3c6d65475bb8e"></a>
## `h264bsdReorderRefPicList`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |
| `order` | `@refPicListReordering_t` | Указания заголовка среза об изменении порядка списка опорных изображений. † |
| `currFrameNum` | `u32` | Текущий кодированный номер кадра для разбора относительных номеров опорных изображений. † |
| `numRefIdxActive` | `u32` | Число активных индексов опорных изображений, доступных срезу. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdReorderRefPicList ( dpbStorage_t * dpb , refPicListReordering_t * order , u32 currFrameNum , u32 numRefIdxActive )
```

**Результат:** HANTRO_OK успех HANTRO_NOK, если в командах изменения порядка указаны несуществующие изображения.

------------------------------------------------------------------------------

**Форма вызова [`h264bsdReorderRefPicList`](../video.lm2#L208):**

```lm2
video\h264bsd\h264bsdReorderRefPicList(input_dpb input_order input_currFrameNum input_numRefIdxActive)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdReorderRefPicList

Функциональное описание:
function для выполнения изменения порядка списка опорных изображений на основе команд изменения порядка, полученных в заголовке фрагмента. Подробности процесса см. в стандарте H.264.

Входы:
pointer dpb на structure хранения dpb, pointer порядка на команды изменения порядка currFrameNum номер текущего frame numRefIdxActive количество активных опорных index для текущего изображения

Выходы:
dpb 'list' field structure переупорядочено

</details>

**Реализация C:** [h264bsd_dpb.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-225)

Источник: [h264bsd_dpb.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-199) · [h264bsd_dpb.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-124) · [Адаптер LMX: video.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-194)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:124 (h264bsd: h264bsdReorderRefPicList)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-124) · [Адаптер LMX: video.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-194)


<a id="method-capi_c1d16e32da79d3d5"></a>
## `h264bsdResetDpb`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Буфер декодированных изображений с опорными и выходными изображениями. † |
| `picSizeInMbs` | `u32` | Полное число макроблоков одного изображения. † |
| `dpbSize` | `u32` | Длина или размер данных, на которые ссылается `dpb`. † |
| `numRefFrames` | `u32` | Максимальное число опорных изображений, сохраняемых буфером декодированных изображений. † |
| `maxFrameNum` | `u32` | Модуль номера кадра, определяющий диапазон кодируемых номеров и их циклический переход. † |
| `noReordering` | `u32` | Ненулевое значение выключает переупорядочение декодированных изображений для показа. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdResetDpb ( dpbStorage_t * dpb , u32 picSizeInMbs , u32 dpbSize , u32 numRefFrames , u32 maxFrameNum , u32 noReordering )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdResetDpb`](../video.lm2#L271):**

```lm2
video\h264bsd\h264bsdResetDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdResetDpb

Функциональное описание:
function сброса DPB. Эту function следует вызывать, когда слайс IDR (кроме первого) активирует новый набор parameter последовательности.
function вызывает h264bsdFreeDpb для освобождения старой выделенной памяти и h264bsdInitDpb для повторной инициализации DPB. Те же входные, выходные и возвращаемые данные, что и для h264bsdInitDpb.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_dpb.c:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1061)

Источник: [h264bsd_dpb.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1048) · [h264bsd_dpb.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-110) · [Адаптер LMX: video.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-246)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:110 (h264bsd: h264bsdResetDpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-110) · [Адаптер LMX: video.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-246)


<a id="method-capi_6045a21513f85652"></a>
## `h264bsdResetStorage`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

```c
void h264bsdResetStorage ( storage_t * pStorage )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdResetStorage`](../video.lm2#L1804):**

```lm2
video\h264bsd\h264bsdResetStorage(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdResetStorage

Функциональное описание:
Сбросить содержимое storage. Это следует вызывать до начала обработки нового изображения.

Входы:
pStorage pointer на structure хранения

Выходы:
нет

</details>

**Реализация C:** [h264bsd_storage.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-441)

Источник: [h264bsd_storage.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-421) · [h264bsd_storage.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-159) · [Адаптер LMX: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_183b82f896aae20d"></a>
## `h264bsdSampleAspectRatio`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `sarWidth` | `@u32` | Принимает горизонтальную компоненту отношения сторон отсчёта. † |
| `sarHeight` | `@u32` | Принимает вертикальную компоненту отношения сторон отсчёта. † |

```c
void h264bsdSampleAspectRatio ( storage_t * pStorage , u32 * sarWidth , u32 * sarHeight )
```

**Нативный результат:** `void`.

**Форма вызова [`h264bsdSampleAspectRatio`](../video.lm2#L637):**

```lm2
video\h264bsd\h264bsdSampleAspectRatio(input_pStorage input_sarWidth input_sarHeight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdSampleAspectRatio

Функциональное описание:
Получить соотношение сторон, полученное в данных VUI.

Входы:
pStorage pointer на structure хранения

Выходы:
sarWidth образец соотношения сторон, высота sarHeight образец соотношения сторон, ширина

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_decoder.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1019)

Источник: [h264bsd_decoder.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1003) · [h264bsd_decoder.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-80) · [Адаптер LMX: video.lm2:629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-629)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:80 (h264bsd: h264bsdSampleAspectRatio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-80) · [Адаптер LMX: video.lm2:629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-629)


<a id="method-capi_01bb584f85f220df"></a>
## `h264bsdSetCurrImageMbPointers`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `mbNum` | `u32` | Индекс текущего макроблока в растровом порядке изображения. † |

```c
void h264bsdSetCurrImageMbPointers ( image_t * image , u32 mbNum )
```

**Результат:** нет
------------------------------------------------------------------------------

**Форма вызова [`h264bsdSetCurrImageMbPointers`](../video.lm2#L361):**

```lm2
video\h264bsd\h264bsdSetCurrImageMbPointers(input_image input_mbNum)
```

<details>
<summary>Подробности из документации библиотеки</summary>

5.5 function: h264bsdSetCurrImageMbPointers

Функциональное описание:
Установите pointer яркости и цветности в image_t для текущего MB.

Входы:
изображение Текущее изображение mbNum номер текущего изображения MB

Выходы:
нет

</details>

**Реализация C:** [h264bsd_util.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-265)

Источник: [h264bsd_util.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-248) · [h264bsd_util.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-176) · [Адаптер LMX: video.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-353)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_8e743eec98933d86"></a>
## `h264bsdShowBits32`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStrmData` | `@strmData_t` | Состояние чтения битового потока H.264 и текущая битовая позиция. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdShowBits32 ( strmData_t * pStrmData )
```

**Результат:** bit, считанные из stream

------------------------------------------------------------------------------

**Форма вызова [`h264bsdShowBits32`](../video.lm2#L1835):**

```lm2
video\h264bsd\h264bsdShowBits32(input_pStrmData)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdShowBits32

Функциональное описание:
Считайте bit 32 из buffer stream. buffer оставляется как есть, т.е.
никакие bit не удаляются. Первый bit, считанный из stream, — это MSB return value. Если в buffer недостаточно bit -> bit за концом stream в return value устанавливаются в '0'.

Ввод:
pStrmData pointer на structure данных stream

Выход:
нет

</details>

**Реализация C:** [h264bsd_stream.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-116)

Источник: [h264bsd_stream.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-94) · [h264bsd_stream.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=ru#line-61) · [Адаптер LMX: video.lm2:1828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1828)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_f9ff8ff378b7025d"></a>
## `h264bsdShutdown`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

```c
void h264bsdShutdown ( storage_t * pStorage )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdShutdown`](../video.lm2#L1811):**

```lm2
video\h264bsd\h264bsdShutdown(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdShutdown

Функциональное описание:
Завершите работу instance декодера. function освобождает всю память, выделенную для instance декодера.

Входы:
pStorage pointer на structure данных storage

</details>

**Реализация C:** [h264bsd_decoder.c:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-534)

Источник: [h264bsd_decoder.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-517) · [h264bsd_decoder.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-67) · [Адаптер LMX: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:67 (h264bsd: h264bsdShutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-67) · [Адаптер LMX: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)


<a id="method-capi_4c539e78770fd624"></a>
## `h264bsdStorePicParamSet`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `pPicParamSet` | `@picParamSet_t` | Набор параметров изображения H.264. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdStorePicParamSet ( storage_t * pStorage , picParamSet_t * pPicParamSet )
```

**Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

------------------------------------------------------------------------------

**Форма вызова [`h264bsdStorePicParamSet`](../video.lm2#L609):**

```lm2
video\h264bsd\h264bsdStorePicParamSet(input_pStorage input_pPicParamSet)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdStorePicParamSet

Функциональное описание:
Сохраните набор parameter изображения в storage. Если активный PPS перезаписан -> проверьте, изменяется ли активный SPS, и если да, -> установите parameter для принудительной повторной активации наборов parameter.

Входы:
pStorage pointer на structure хранения pPicParamSet pointer на набор parameter для сохранения

Выходы:
нет

</details>

**Реализация C:** [h264bsd_storage.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-210)

Источник: [h264bsd_storage.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-188) · [h264bsd_storage.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-163) · [Адаптер LMX: video.lm2:599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-599)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_09fdf163378b50fa"></a>
## `h264bsdStoreSeqParamSet`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |
| `pSeqParamSet` | `@seqParamSet_t` | Набор параметров последовательности H.264. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdStoreSeqParamSet ( storage_t * pStorage , seqParamSet_t * pSeqParamSet )
```

**Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

------------------------------------------------------------------------------

**Форма вызова [`h264bsdStoreSeqParamSet`](../video.lm2#L624):**

```lm2
video\h264bsd\h264bsdStoreSeqParamSet(input_pStorage input_pSeqParamSet)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdStoreSeqParamSet

Функциональное описание:
Сохраните набор parameter последовательности в storage. Если активный SPS перезаписан -> проверьте, изменилось ли содержимое, и если да, установите parameter, чтобы принудительно повторно активировать наборы parameter.

Входы:
pStorage pointer на structure хранения pSeqParamSet pointer на набор parameter для сохранения

Выходы:
нет

</details>

**Реализация C:** [h264bsd_storage.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-127)

Источник: [h264bsd_storage.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-104) · [h264bsd_storage.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-162) · [Адаптер LMX: video.lm2:614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e48290d94100ed56"></a>
## `h264bsdSubMbPartMode`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `subMbType` | `subMbType_e` | Кодированный тип подмакроблока, определяющий его части и режим предсказания. † |

**Тип результата LMX:** `subMbPartMode_e`.

```c
subMbPartMode_e h264bsdSubMbPartMode ( subMbType_e subMbType )
```

**Нативный результат:** `subMbPartMode_e`.

**Форма вызова [`h264bsdSubMbPartMode`](../video.lm2#L1950):**

```lm2
video\h264bsd\h264bsdSubMbPartMode(input_subMbType)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdSubMbPartMode

Функциональное описание:
Возвращает режим подраздела макроблока.

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_macroblock_layer.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-1433)

Источник: [h264bsd_macroblock_layer.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-1424) · [h264bsd_macroblock_layer.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-198) · [Адаптер LMX: video.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1944)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_88a711d626c8030a"></a>
## `h264bsdValidParamSets`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdValidParamSets ( storage_t * pStorage )
```

**Нативный результат:** `u32`.

**Форма вызова [`h264bsdValidParamSets`](../video.lm2#L1766):**

```lm2
video\h264bsd\h264bsdValidParamSets(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdValidParamSets

Функциональное описание:
Проверьте, существует ли в storage допустимая комбинация SPS/PPS .
function пробует каждый PPS в buffer и проверяет, существует ли соответствующий SPS, и вызывает CheckPps, чтобы определить, соответствует ли PPS размерам изображения SPS.

Входы:
pStorage pointer на structure хранения

Выходы:
HANTRO_OK есть хотя бы одна допустимая комбинация HANTRO_NOK действительные комбинации не найдены

------------------------------------------------------------------------------

</details>

**Реализация C:** [h264bsd_storage.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-863)

Источник: [h264bsd_storage.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-843) · [h264bsd_storage.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-174) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_2dfffe7cd461e528"></a>
## `h264bsdVideoRange`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStorage` | `@storage_t` | Состояние декодера H.264 для обработки текущего изображения и битового потока. † |

**Тип результата LMX:** `u32`.

```c
u32 h264bsdVideoRange ( storage_t * pStorage )
```

**Результат:** 1   video_full_range_flag получен и значение 1
0   в противном случае

------------------------------------------------------------------------------

**Форма вызова [`h264bsdVideoRange`](../video.lm2#L1774):**

```lm2
video\h264bsd\h264bsdVideoRange(input_pStorage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdVideoRange

Функциональное описание:
Получите значение video_full_range_flag, полученное в данных VUI.

Входы:
pStorage pointer на structure хранения

</details>

**Реализация C:** [h264bsd_decoder.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-893)

Источник: [h264bsd_decoder.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-877) · [h264bsd_decoder.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-76) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:76 (h264bsd: h264bsdVideoRange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-76) · [Адаптер LMX: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)


<a id="method-capi_d31a2e527fceba26"></a>
## `h264bsdWriteMacroblock`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `data` | `@u8` | Массив восстановленных отсчётов макроблока для копирования в выходное изображение. † |

```c
void h264bsdWriteMacroblock ( image_t * image , u8 * data )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdWriteMacroblock`](../video.lm2#L333):**

```lm2
video\h264bsd\h264bsdWriteMacroblock(input_image input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdWriteMacroblock

Функциональное описание:
Запишите в изображение один макроблок. Компоненты яркости и цветности будут записаны одновременно.

Входы:
pointer данных на данные макроблока, которые необходимо записать, значения 256 для яркости, за которыми следуют значения 64 для обоих компонентов цветности

Выходы:
pointer изображения на изображение, куда будет записан макроблок

</details>

**Реализация C:** [h264bsd_image.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=ru#line-81)

Источник: [h264bsd_image.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=ru#line-61) · [h264bsd_image.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.h&lang=ru#line-61) · [Адаптер LMX: video.lm2:325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-325)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_15865c2a605ca3ba"></a>
## `h264bsdWriteOutputBlocks`

------------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `image` | `@image_t` | Плоскости и размеры декодированного изображения H.264. † |
| `mbNum` | `u32` | Индекс текущего макроблока в растровом порядке изображения. † |
| `data` | `@u8` | Массив восстановленных отсчётов макроблока для копирования в выходное изображение. † |
| `residual` | `@[][16]i32` | Остаточные блоки преобразования, добавляемые к предсказанным значениям отсчётов. † |

```c
void h264bsdWriteOutputBlocks ( image_t * image , u32 mbNum , u8 * data , i32 residual [ ] [ 16 ] )
```

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова [`h264bsdWriteOutputBlocks`](../video.lm2#L378):**

```lm2
video\h264bsd\h264bsdWriteOutputBlocks(input_image input_mbNum input_data input_residual)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function: h264bsdWriteOutputBlocks

Функциональное описание:
Запишите в изображение один макроблок. Прогноз для макроблока и остатка даются отдельно и будут объединены при записи данных в изображение.

Входы:
pointer данных на данные прогнозирования макроблока, значения 256 для яркости, за которыми следуют значения 64 для обоих компонентов цветности. mbNum номер остаточного pointer макроблока на остаточные данные, array 16 16-element для яркости, за которыми следуют array 4 16-element для обоих компонентов цветности.

Выходы:
pointer изображения на изображение, куда будут записаны данные

</details>

**Реализация C:** [h264bsd_image.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=ru#line-172)

Источник: [h264bsd_image.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=ru#line-147) · [h264bsd_image.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.h&lang=ru#line-64) · [Адаптер LMX: video.lm2:366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-366)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)
