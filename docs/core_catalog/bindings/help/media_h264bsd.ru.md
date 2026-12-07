# media:h264bsd — справка по методам

Закреплённая версия исходников: `42bcb5d753ad86d84903354bf3c68423c28adb7b`. Лицензия: Apache-2.0 AND MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_964cfbb9c1c94a4c"></a>
## `abs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `i32` | Параметр исходного C-объявления. |

```c
i32 abs ( i32 a )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
video\h264bsd\abs(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_util.h:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L178)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd69c1cba3d2e1c3"></a>
## `clip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `i32` | Параметр исходного C-объявления. |
| `y` | `i32` | Параметр исходного C-объявления. |
| `z` | `i32` | Параметр исходного C-объявления. |

```c
i32 clip ( i32 x , i32 y , i32 z )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
video\h264bsd\clip(x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_util.h:179](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L179)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30389ad9f77b4304"></a>
## `h264bsdActivateParamSets`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `ppsId` | `u32` | Параметр исходного C-объявления. |
| `isIdr` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdActivateParamSets ( storage_t * pStorage , u32 ppsId , u32 isIdr )
```

------------------------------------------------------------------------------

function: h264bsdActivateParamSets

Функциональное описание:
Активируйте определенную комбинацию SPS/PPS . Эта function должна вызываться в начале каждого изображения. Набор parameter изображения можно изменить по желанию, но набор parameter последовательности можно изменить только в том случае, если начальным изображением является изображение IDR.

Когда новый SPS активирован, function выделяет memory для хранилищ макроблоков и карты групп слайсов и (повторно) инициализирует buffer декодированных изображений. Если это не первая активация, старые выделения освобождаются, и FreeDpb вызывается перед новыми выделениями.

Входы:
pointer pStorage на structure данных storage ppsId идентифицирует PPS, который необходимо активировать, идентификатор SPS, полученный из flag PPS
isIdr           , указывающий, является ли изображение изображением IDR.

Выходы:
нет

**Результат:** HANTRO_OK успех HANTRO_NOK несуществующая или неверная комбинация наборов параметров, попытка изменить SPS с изображением, отличным от IDR MEMORY_ALLOCATION_ERROR сбой при memory allocation

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdActivateParamSets(pStorage := input_pStorage; ppsId := input_ppsId; isIdr := input_isIdr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:265](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L265) · [h264bsd_storage.h:164](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L164)


<a id="method-capi_5951aef988d939ad"></a>
## `h264bsdAlloc`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
storage_t * h264bsdAlloc ( )
```

**Native result:** `storage_t *`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [h264bsd_decoder.h:88](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c493a317820c48d2"></a>
## `h264bsdAllocateDpbImage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |

```c
u8 * h264bsdAllocateDpbImage ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

function: h264bsdAllocateDpbImage

Функциональное описание:
function выделения memory для изображения. Эта function на самом деле не выделяет никакой memory, но резервирует одну из позиций buffer для декодирования текущего изображения.

**Результат:** pointer на область memory для изображения

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdAllocateDpbImage(dpb := input_dpb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:863](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L863) · [h264bsd_dpb.h:120](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L120)


<a id="method-capi_579f9a88f15a1e05"></a>
## `h264bsdCheckAccessUnitBoundary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `strm` | `strmData_t *` | Параметр исходного C-объявления. |
| `nuNext` | `nalUnit_t *` | Параметр исходного C-объявления. |
| `storage` | `storage_t *` | Параметр исходного C-объявления. |
| `accessUnitBoundaryFlag` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckAccessUnitBoundary ( strmData_t * strm , nalUnit_t * nuNext , storage_t * storage , u32 * accessUnitBoundaryFlag )
```

------------------------------------------------------------------------------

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

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, неверные данные stream PARAM_SET_ERROR использование неверного набора параметров

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckAccessUnitBoundary(strm := input_strm; nuNext := input_nuNext; storage := input_storage; accessUnitBoundaryFlag := input_accessUnitBoundaryFlag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:591](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L591) · [h264bsd_storage.h:168](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L168)


<a id="method-capi_0db8ed298694531d"></a>
## `h264bsdCheckDeltaPicOrderCnt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `seqParamSet_t *` | Параметр исходного C-объявления. |
| `nalUnitType` | `nalUnitType_e` | Параметр исходного C-объявления. |
| `picOrderPresentFlag` | `u32` | Параметр исходного C-объявления. |
| `deltaPicOrderCnt` | `i32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckDeltaPicOrderCnt ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , u32 picOrderPresentFlag , i32 * deltaPicOrderCnt )
```

------------------------------------------------------------------------------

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

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckDeltaPicOrderCnt(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; nalUnitType := input_nalUnitType; picOrderPresentFlag := input_picOrderPresentFlag; deltaPicOrderCnt := input_deltaPicOrderCnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:1132](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1132) · [h264bsd_slice_header.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L166)


<a id="method-capi_1174148e5fbc6891"></a>
## `h264bsdCheckDeltaPicOrderCntBottom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `seqParamSet_t *` | Параметр исходного C-объявления. |
| `nalUnitType` | `nalUnitType_e` | Параметр исходного C-объявления. |
| `deltaPicOrderCntBottom` | `i32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckDeltaPicOrderCntBottom ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , i32 * deltaPicOrderCntBottom )
```

------------------------------------------------------------------------------

function: h264bsdCheckDeltaPicOrderCntBottom

Функциональное описание:
Взгляните на значение delta_pic_order_cnt_bottom из заголовка среза.
function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream. pSeqParamSet pointer на активный type SPS
nalUnitType      текущего модуля NAL.

Выходы:
Здесь хранится значение deltaPicOrderCntBottom.

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckDeltaPicOrderCntBottom(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; nalUnitType := input_nalUnitType; deltaPicOrderCntBottom := input_deltaPicOrderCntBottom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:1027](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1027) · [h264bsd_slice_header.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L160)


<a id="method-capi_81591d8beefe24c3"></a>
## `h264bsdCheckFrameNum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `maxFrameNum` | `u32` | Параметр исходного C-объявления. |
| `frameNum` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckFrameNum ( strmData_t * pStrmData , u32 maxFrameNum , u32 * frameNum )
```

------------------------------------------------------------------------------

function: h264bsdCheckFrameNum

Функциональное описание:
Взгляните на значение frame_num из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream maxFrameNum

Выходы:
Здесь хранится значение frameNum.

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckFrameNum(pStrmData := input_pStrmData; maxFrameNum := input_maxFrameNum; frameNum := input_frameNum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:768](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L768) · [h264bsd_slice_header.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L143)


<a id="method-capi_854002bebf34e96e"></a>
## `h264bsdCheckGapsInFrameNum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |
| `frameNum` | `u32` | Параметр исходного C-объявления. |
| `isRefPic` | `u32` | Параметр исходного C-объявления. |
| `gapsAllowed` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckGapsInFrameNum ( dpbStorage_t * dpb , u32 frameNum , u32 isRefPic , u32 gapsAllowed )
```

------------------------------------------------------------------------------

function: h264bsdCheckGapsInFrameNum

Функциональное описание:
function для проверки пробелов в frame_num и создания несуществующих (краткосрочных) эталонных изображений при необходимости. Эту function следует вызывать только для изображений, отличных от IDR.

Входы:
pointer dpb на structure данных dpb frameNum Номер frame текущего изображения isRefPic flag, указывающий, является ли текущее изображение опорным или неэталонным изображением gapsAllowed flag, указывающий активную позицию SPS о том, разрешать ли пропуски

Выходы:
dpb 'buffer', возможно, изменен путем вставки несуществующих изображений с процессом маркировки скользящего окна.

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка в маркировке эталонного изображения скользящего окна или frameNum, равное предыдущему опорному frame, использованному для эталонного изображения

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckGapsInFrameNum(dpb := input_dpb; frameNum := input_frameNum; isRefPic := input_isRefPic; gapsAllowed := input_gapsAllowed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:1216](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1216) · [h264bsd_dpb.h:140](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L140)


<a id="method-capi_6db9ea50442da3cf"></a>
## `h264bsdCheckIdrPicId`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `maxFrameNum` | `u32` | Параметр исходного C-объявления. |
| `nalUnitType` | `nalUnitType_e` | Параметр исходного C-объявления. |
| `idrPicId` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckIdrPicId ( strmData_t * pStrmData , u32 maxFrameNum , nalUnitType_e nalUnitType , u32 * idrPicId )
```

------------------------------------------------------------------------------

function: h264bsdCheckIdrPicId

Функциональное описание:
Взгляните на значение idr_pic_id из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream maxFrameNum максимальный номер frame из активного SPS
nalUnitType     type текущего модуля NAL

Выходы:
Здесь хранится значение idrPicId.

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckIdrPicId(pStrmData := input_pStrmData; maxFrameNum := input_maxFrameNum; nalUnitType := input_nalUnitType; idrPicId := input_idrPicId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:842](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L842) · [h264bsd_slice_header.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L148)


<a id="method-capi_e9dd66b725dd4ab7"></a>
## `h264bsdCheckPicOrderCntLsb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `seqParamSet_t *` | Параметр исходного C-объявления. |
| `nalUnitType` | `nalUnitType_e` | Параметр исходного C-объявления. |
| `picOrderCntLsb` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckPicOrderCntLsb ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , u32 * picOrderCntLsb )
```

------------------------------------------------------------------------------

function: h264bsdCheckPicOrderCntLsb

Функциональное описание:
Взгляните на значение pic_order_cnt_lsb из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream. pSeqParamSet pointer на активный type SPS
nalUnitType      текущего модуля NAL.

Выходы:
Здесь хранится значение picOrderCntLsb.

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckPicOrderCntLsb(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; nalUnitType := input_nalUnitType; picOrderCntLsb := input_picOrderCntLsb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:927](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L927) · [h264bsd_slice_header.h:154](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L154)


<a id="method-capi_cf139f0a061b16fd"></a>
## `h264bsdCheckPpsId`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `ppsId` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckPpsId ( strmData_t * pStrmData , u32 * ppsId )
```

------------------------------------------------------------------------------

Имя function: h264bsdCheckPpsId

Функциональное описание:
Взгляните на значение pic_parameter_set_id из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится значение picParamSetId.

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckPpsId(pStrmData := input_pStrmData; ppsId := input_ppsId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:709](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L709) · [h264bsd_slice_header.h:141](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L141)


<a id="method-capi_fefd7a42662d0e33"></a>
## `h264bsdCheckPriorPicsFlag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `noOutputOfPriorPicsFlag` | `u32 *` | Параметр исходного C-объявления. |
| `pStrmData` | `const strmData_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `const seqParamSet_t *` | Параметр исходного C-объявления. |
| `pPicParamSet` | `const picParamSet_t *` | Параметр исходного C-объявления. |
| `nalUnitType` | `nalUnitType_e` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckPriorPicsFlag ( u32 * noOutputOfPriorPicsFlag , const strmData_t * pStrmData , const seqParamSet_t * pSeqParamSet , const picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType )
```

lint -e715 отключить информацию о lint nalUnitType не упоминается

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckPriorPicsFlag(noOutputOfPriorPicsFlag := input_noOutputOfPriorPicsFlag; pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; pPicParamSet := input_pPicParamSet; nalUnitType := input_nalUnitType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:1399](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1399) · [h264bsd_slice_header.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L180)


<a id="method-capi_7b562c93a5e8138e"></a>
## `h264bsdCheckRedundantPicCnt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `seqParamSet_t *` | Параметр исходного C-объявления. |
| `pPicParamSet` | `picParamSet_t *` | Параметр исходного C-объявления. |
| `nalUnitType` | `nalUnitType_e` | Параметр исходного C-объявления. |
| `redundantPicCnt` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckRedundantPicCnt ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType , u32 * redundantPicCnt )
```

------------------------------------------------------------------------------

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

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckRedundantPicCnt(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; pPicParamSet := input_pPicParamSet; nalUnitType := input_nalUnitType; redundantPicCnt := input_redundantPicCnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:1237](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1237) · [h264bsd_slice_header.h:173](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L173)


<a id="method-capi_90e7a9011b0c9f94"></a>
## `h264bsdCheckValidParamSets`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCheckValidParamSets ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdCheckValidParamSets

Функциональное описание:
Проверьте, есть ли какие-либо допустимые комбинации наборов parameter (SPS/PPS) exists.

Входы:
pStorage pointer на structure хранения

**Результат:** 1 найдена хотя бы одна допустимая комбинация SPS/PPS  0 не найдено допустимых комбинаций наборов параметров

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCheckValidParamSets(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:847](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L847) · [h264bsd_decoder.h:82](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L82)


<a id="method-capi_6088d056e53aaeea"></a>
## `h264bsdClearMbLayer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMbLayer` | `macroblockLayer_t *` | Параметр исходного C-объявления. |
| `size` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdClearMbLayer ( macroblockLayer_t * pMbLayer , u32 size )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdClearMbLayer(pMbLayer := input_pMbLayer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_macroblock_layer.h:208](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6bc174804c2ab2a4"></a>
## `h264bsdCompareSeqParamSets`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSps1` | `seqParamSet_t *` | Параметр исходного C-объявления. |
| `pSps2` | `seqParamSet_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdCompareSeqParamSets ( seqParamSet_t * pSps1 , seqParamSet_t * pSps2 )
```

------------------------------------------------------------------------------

Имя function: h264bsdCompareSeqParamSets

Функциональное описание:
Сравните два набора parameter последовательности.

Входы:
pSps1 pointer на набор parameter последовательности pSps2 pointer на другой набор parameter последовательности

Выходы:
Наборы parameter последовательности 0 равны 1 в противном случае.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCompareSeqParamSets(pSps1 := input_pSps1; pSps2 := input_pSps2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_seq_param_set.c:492](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L492) · [h264bsd_seq_param_set.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L84)


<a id="method-capi_c7d4a661db36e98d"></a>
## `h264bsdComputeSliceGroupMap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `sliceGroupChangeCycle` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdComputeSliceGroupMap ( storage_t * pStorage , u32 sliceGroupChangeCycle )
```

------------------------------------------------------------------------------

function: h264bsdComputeSliceGroupMap

Функциональное описание:
Вычислить карту группы срезов. Просто вызовите h264bsdDecodeSliceGroupMap с соответствующими parameter.

Входы:
pStorage pointer на structure хранения sliceGroupChangeCycle

Выходы:
нет

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdComputeSliceGroupMap(pStorage := input_pStorage; sliceGroupChangeCycle := input_sliceGroupChangeCycle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:556](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L556) · [h264bsd_storage.h:165](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L165)


<a id="method-capi_01075c0dd3ed3069"></a>
## `h264bsdConceal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `currImage` | `image_t *` | Параметр исходного C-объявления. |
| `sliceType` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdConceal ( storage_t * pStorage , image_t * currImage , u32 sliceType )
```

------------------------------------------------------------------------------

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

**Результат:** HANTRO_OK

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdConceal(pStorage := input_pStorage; currImage := input_currImage; sliceType := input_sliceType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_conceal.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.c#L61) · [h264bsd_conceal.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.h#L52)


<a id="method-capi_98a5337727438e35"></a>
## `h264bsdConvertToBGRA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |
| `pOutput` | `u32 *` | Параметр исходного C-объявления. |

```c
void h264bsdConvertToBGRA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

------------------------------------------------------------------------------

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

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdConvertToBGRA(width := input_width; height := input_height; data := input_data; pOutput := input_pOutput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:1219](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1219) · [h264bsd_decoder.h:92](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L92)


<a id="method-capi_264231cb63c00539"></a>
## `h264bsdConvertToRGBA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |
| `pOutput` | `u32 *` | Параметр исходного C-объявления. |

```c
void h264bsdConvertToRGBA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

------------------------------------------------------------------------------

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

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdConvertToRGBA(width := input_width; height := input_height; data := input_data; pOutput := input_pOutput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:1138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1138) · [h264bsd_decoder.h:91](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L91)


<a id="method-capi_29584b41e7b9e2a0"></a>
## `h264bsdConvertToYCbCrA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |
| `pOutput` | `u32 *` | Параметр исходного C-объявления. |

```c
void h264bsdConvertToYCbCrA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

------------------------------------------------------------------------------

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

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdConvertToYCbCrA(width := input_width; height := input_height; data := input_data; pOutput := input_pOutput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:1300](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1300) · [h264bsd_decoder.h:93](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L93)


<a id="method-capi_d95083c99fbd0633"></a>
## `h264bsdCountLeadingZeros`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `u32` | Параметр исходного C-объявления. |
| `length` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdCountLeadingZeros ( u32 value , u32 length )
```

------------------------------------------------------------------------------

5.1 function: h264bsdCountLeadingZeros

Функциональное описание:
Подсчитайте ведущие нули в кодовом слове. Предполагается, что кодовое слово выровнено по правому краю, последний bit кодового слова в младшем разряде значения.

Входы:
значение длины кодового слова количество bit в кодовом слове

Выходы:
нет

**Результат:** количество ведущих нулей в кодовом слове

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCountLeadingZeros(value := input_value; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_util.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L61) · [h264bsd_util.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L166)


<a id="method-capi_439d7a02394763d4"></a>
## `h264bsdCroppingParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `croppingFlag` | `u32 *` | Параметр исходного C-объявления. |
| `left` | `u32 *` | Параметр исходного C-объявления. |
| `width` | `u32 *` | Параметр исходного C-объявления. |
| `top` | `u32 *` | Параметр исходного C-объявления. |
| `height` | `u32 *` | Параметр исходного C-объявления. |

```c
void h264bsdCroppingParams ( storage_t * pStorage , u32 * croppingFlag , u32 * left , u32 * width , u32 * top , u32 * height )
```

------------------------------------------------------------------------------

function: hh264bsdCroppingParams

Функциональное описание:
Получить parameter обрезки активного SPS

Входы:
pStorage pointer на structure хранения

Выходы:
croppingFlag flag, указывающий, присутствуют ли здесь parameter обрезки. leftOffset Здесь хранится offset обрезки влево в пикселях. Здесь хранится ширина изображения после обрезки. topOffset Здесь хранится верхнее offset обрезки в пикселях. Высота. Здесь хранится высота изображения после обрезки.

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdCroppingParams(pStorage := input_pStorage; croppingFlag := input_croppingFlag; left := input_left; width := input_width; top := input_top; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:947](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L947) · [h264bsd_decoder.h:78](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L78)


<a id="method-capi_c1b625c2f0adf553"></a>
## `h264bsdDecode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `byteStrm` | `u8 *` | Параметр исходного C-объявления. |
| `len` | `u32` | Параметр исходного C-объявления. |
| `picId` | `u32` | Параметр исходного C-объявления. |
| `readBytes` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecode ( storage_t * pStorage , u8 * byteStrm , u32 len , u32 picId , u32 * readBytes )
```

------------------------------------------------------------------------------

function: h264bsdDecode

Функциональное описание:
Раскодируйте модуль NAL. Эта function вызывает другие модули для выполнения таких задач, как извлечение и декодирование блока NAL из наборов parameter декодирования stream byte, декодирование заголовка среза и данных слайса, скрытие ошибок в изображении, выполнение фильтрации деблокирования.

Эта function содержит логику управления декодером верхнего уровня.

Входы:
pStorage pointer на structure данных storage byteStrm pointer на buffer stream, заданный приложением len длина buffer в byte picId идентификатор изображения, назначенный приложением

Выходы:
readBytes Здесь хранится количество byte, прочитанных из stream.

**Результат:** H264BSD_RDY декодирование завершено, ничего особенного H264BSD_PIC_RDY декодирование изображения завершено H264BSD_HDRS_RDY активированы наборы параметров, можно прочитать такую информацию, как размеры изображения и т. д. H264BSD_ERROR ошибка при декодировании H264BSD_PARAM_SET_ERROR серьезная ошибка при декодировании, не удалось активировать наборы параметров

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecode(pStorage := input_pStorage; byteStrm := input_byteStrm; len := input_len; picId := input_picId; readBytes := input_readBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L115) · [h264bsd_decoder.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L65)


<a id="method-capi_178837f759e78f26"></a>
## `h264bsdDecodeExpGolombMapped`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `value` | `u32 *` | Параметр исходного C-объявления. |
| `isIntra` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeExpGolombMapped ( strmData_t * pStrmData , u32 * value , u32 isIntra )
```

------------------------------------------------------------------------------

5.3 function: h264bsdDecodeExpGolombMapped

Функциональное описание:
Декодируйте отображенный код Экспа-Голомба. Номер кода определяется h264bsdDecodeExpGolombUnsigned, а затем сопоставляется с codedBlockPattern либо для внутреннего, либо для внешнего макроблока. Сопоставление реализуется с помощью справочных таблиц, определенных в начале файла.

Входы:
pStrmData pointer на structure данных stream. isIntra flag, указывающий, должно ли использоваться внутреннее или внешнее сопоставление.

Выходы:
здесь хранится значение декодированного кодового слова

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeExpGolombMapped(pStrmData := input_pStrmData; value := input_value; isIntra := input_isIntra)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_vlc.c:278](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L278) · [h264bsd_vlc.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L57)


<a id="method-capi_a0d615548b14b32e"></a>
## `h264bsdDecodeExpGolombSigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `value` | `i32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeExpGolombSigned ( strmData_t * pStrmData , i32 * value )
```

------------------------------------------------------------------------------

5.2 function: h264bsdDecodeExpGolombSigned

Функциональное описание:
Расшифруйте подписанный код Экспо-Голомба. Номер кода определяется h264bsdDecodeExpGolombUnsigned, а затем сопоставляется со signed представлением как

символ = (-1)^(codeNum+1) * (codeNum+1)/2

signed символы должны находиться в диапазоне [-2^31, 2^31 - 1]. Symbol -2^31 получается, когда codeNum 2^32, который не может быть выражен значением unsigned bit 32. Об этом сообщается как особый случай из h264bsdDecodeExpGolombUnsigned путем установки codeNum в BIG_CODE_NUM и возврата статуса HANTRO_NOK.

Входы:
pStrmData pointer на structure данных stream

Выходы:
здесь хранится значение декодированного кодового слова

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeExpGolombSigned(pStrmData := input_pStrmData; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_vlc.c:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L203) · [h264bsd_vlc.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L55)


<a id="method-capi_79617c18407b9545"></a>
## `h264bsdDecodeExpGolombTruncated`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `value` | `u32 *` | Параметр исходного C-объявления. |
| `greaterThanOne` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeExpGolombTruncated ( strmData_t * pStrmData , u32 * value , u32 greaterThanOne )
```

------------------------------------------------------------------------------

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

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeExpGolombTruncated(pStrmData := input_pStrmData; value := input_value; greaterThanOne := input_greaterThanOne)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_vlc.c:333](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L333) · [h264bsd_vlc.h:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L60)


<a id="method-capi_a886825cfffaf152"></a>
## `h264bsdDecodeExpGolombUnsigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `value` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeExpGolombUnsigned ( strmData_t * pStrmData , u32 * value )
```

------------------------------------------------------------------------------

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

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово, обратите внимание на исключение с BIG_CODE_NUM

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeExpGolombUnsigned(pStrmData := input_pStrmData; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_vlc.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L71) · [h264bsd_vlc.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L53)


<a id="method-capi_f127c7289ff61b3f"></a>
## `h264bsdDecodeMacroblock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `pMbLayer` | `macroblockLayer_t *` | Параметр исходного C-объявления. |
| `currImage` | `image_t *` | Параметр исходного C-объявления. |
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |
| `qpY` | `i32 *` | Параметр исходного C-объявления. |
| `mbNum` | `u32` | Параметр исходного C-объявления. |
| `constrainedIntraPredFlag` | `u32` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeMacroblock ( mbStorage_t * pMb , macroblockLayer_t * pMbLayer , image_t * currImage , dpbStorage_t * dpb , i32 * qpY , u32 mbNum , u32 constrainedIntraPredFlag , u8 * data )
```

------------------------------------------------------------------------------

function: h264bsdDecodeMacroblock

Функциональное описание:
Декодируйте один макроблок и запишите его в выходное изображение.

Входы:
pMb pointer на информацию, специфичную для макроблока mbLayer pointer на текущие данные макроблока из stream currImage pointer на выходное изображение dpb pointer на buffer декодированного изображения qpY pointer на срез QP
mbNum         текущий номер макроблока constrainedIntraPred flag, указывающий, используются ли соседние промежуточные макроблоки во внутреннем прогнозировании

Выходы:
structure pMb обновляется текущим макроблоком. Декодированный макроблок currImage записывается в выходное изображение.

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка при декодировании макроблока

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeMacroblock(pMb := input_pMb; pMbLayer := input_pMbLayer; currImage := input_currImage; dpb := input_dpb; qpY := input_qpY; mbNum := input_mbNum; constrainedIntraPredFlag := input_constrainedIntraPredFlag; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_macroblock_layer.c:938](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L938) · [h264bsd_macroblock_layer.h:200](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L200)


<a id="method-capi_1d8d36d391e6dd1d"></a>
## `h264bsdDecodeMacroblockLayer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pMbLayer` | `macroblockLayer_t *` | Параметр исходного C-объявления. |
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `sliceType` | `u32` | Параметр исходного C-объявления. |
| `numRefIdxActive` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeMacroblockLayer ( strmData_t * pStrmData , macroblockLayer_t * pMbLayer , mbStorage_t * pMb , u32 sliceType , u32 numRefIdxActive )
```

------------------------------------------------------------------------------

Имя function: h264bsdDecodeMacroblockLayer

Функциональное описание:
Анализировать информацию, специфичную для макроблока, из битового stream.

Входы:
pStrmData pointer на structure данных stream pMb pointer на structure хранения макроблоков sliceType type текущего слайса numRefIdxActive максимальный опорный index

Выходы:
pMbLayer хранит данные макроблока, проанализированные из stream.

**Результат:** HANTRO_OK успех HANTRO_NOK конец stream или ошибка в stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeMacroblockLayer(pStrmData := input_pStrmData; pMbLayer := input_pMbLayer; pMb := input_pMb; sliceType := input_sliceType; numRefIdxActive := input_numRefIdxActive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_macroblock_layer.c:112](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L112) · [h264bsd_macroblock_layer.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L191)


<a id="method-capi_6f60c16618fc31a5"></a>
## `h264bsdDecodeNalUnit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pNalUnit` | `nalUnit_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeNalUnit ( strmData_t * pStrmData , nalUnit_t * pNalUnit )
```

------------------------------------------------------------------------------

Имя function: h264bsdDecodeNalUnit

Функциональное описание:
Декодирование информации заголовка модуля NAL

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится информация заголовка pNalUnit        NAL unit.

**Результат:** HANTRO_OK успех HANTRO_NOK неверная информация заголовка модуля NAL

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeNalUnit(pStrmData := input_pStrmData; pNalUnit := input_pNalUnit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_nal_unit.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.c#L50) · [h264bsd_nal_unit.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.h#L74)


<a id="method-capi_f39c65f309ebcf44"></a>
## `h264bsdDecodePicOrderCnt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `poc` | `pocStorage_t *` | Параметр исходного C-объявления. |
| `sps` | `seqParamSet_t *` | Параметр исходного C-объявления. |
| `sliceHeader` | `sliceHeader_t *` | Параметр исходного C-объявления. |
| `pNalUnit` | `nalUnit_t *` | Параметр исходного C-объявления. |

```c
i32 h264bsdDecodePicOrderCnt ( pocStorage_t * poc , seqParamSet_t * sps , sliceHeader_t * sliceHeader , nalUnit_t * pNalUnit )
```

------------------------------------------------------------------------------

function: h264bsdDecodePicOrderCnt

Функциональное описание:
Вычислить количество порядков изображений для изображения. function реализует вычисление всех type POC (0, 1  и 2), type получается из sps. См. стандарт для описания type POC и того, как вычисляется POC для каждого type.

function возвращает минимальное количество порядков изображений в верхнем и нижнем field.

Входы:
pointer poc на предыдущие результаты pointer sps на набор parameter последовательности slicHeader pointer на заголовок текущего фрагмента, номер frame и другие parameter, необходимые для вычисления POC pNalUnit pointer на текущую структуру модуля NAL, function должна знать, является ли это изображением IDR, а также является ли это опорным изображением

Выходы:
Здесь хранятся результаты poc для расчета следующего POC.

**Результат:** количество заказов фотографий

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodePicOrderCnt(poc := input_poc; sps := input_sps; sliceHeader := input_sliceHeader; pNalUnit := input_pNalUnit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_pic_order_cnt.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.c#L50) · [h264bsd_pic_order_cnt.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.h#L65)


<a id="method-capi_be94eaeff1db64dd"></a>
## `h264bsdDecodePicParamSet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pPicParamSet` | `picParamSet_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodePicParamSet ( strmData_t * pStrmData , picParamSet_t * pPicParamSet )
```

------------------------------------------------------------------------------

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

**Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodePicParamSet(pStrmData := input_pStrmData; pPicParamSet := input_pPicParamSet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_pic_param_set.c:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.c#L59) · [h264bsd_pic_param_set.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.h#L74)


<a id="method-capi_020e9d6074e0b5d6"></a>
## `h264bsdDecodeResidualBlockCavlc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `coeffLevel` | `i32 *` | Параметр исходного C-объявления. |
| `nc` | `i32` | Параметр исходного C-объявления. |
| `maxNumCoeff` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeResidualBlockCavlc ( strmData_t * pStrmData , i32 * coeffLevel , i32 nc , u32 maxNumCoeff )
```

------------------------------------------------------------------------------

function: DecodeResidualBlockCavlc

Функциональное описание:
function для декодирования одного закодированного блока CAVLC. Это соответствует элементам синтаксиса residual_block_cavlc() в стандарте.

Входы:
pStrmData pointer на structure данных stream nc значение nC maxNumCoeff максимальное количество остаточных коэффициентов

Выходы:
coeffLevel хранит уровни декодированных коэффициентов.

**Результат:** numCoeffs по bit [4,11]  в случае успеха coeffMap по bit [16,31]  в случае успеха, это битовая карта, где каждый bit указывает, был ли соответствующий коэффициент нулевым (0) или ненулевым (1)
HANTRO_NOK            end stream или ошибкой в stream)

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeResidualBlockCavlc(pStrmData := input_pStrmData; coeffLevel := input_coeffLevel; nc := input_nc; maxNumCoeff := input_maxNumCoeff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_cavlc.c:724](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.c#L724) · [h264bsd_cavlc.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.h#L52)


<a id="method-capi_797ef26fa893361f"></a>
## `h264bsdDecodeSeiMessage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `seqParamSet_t *` | Параметр исходного C-объявления. |
| `pSeiMessage` | `seiMessage_t *` | Параметр исходного C-объявления. |
| `numSliceGroups` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeSeiMessage ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , seiMessage_t * pSeiMessage , u32 numSliceGroups )
```

------------------------------------------------------------------------------

function: h264bsdDecodeSeiMessage

Функциональное описание:
<++>
Входы:
<++>
Выходы:
<++>

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeSeiMessage(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; pSeiMessage := input_pSeiMessage; numSliceGroups := input_numSliceGroups)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_sei.c:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.c#L166) · [h264bsd_sei.h:246](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.h#L246)


<a id="method-capi_e90b532a937a7790"></a>
## `h264bsdDecodeSeqParamSet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `seqParamSet_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeSeqParamSet ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet )
```

------------------------------------------------------------------------------

Имя function: h264bsdDecodeSeqParamSet

Функциональное описание:
Декодировать информацию о наборе parameter последовательности из stream.

function выделяет memory для array offsetForRefFrame, если type счетчика порядка изображений 1 и numRefFramesInPicOrderCntCycle больше нуля.

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится декодированная информация pSeqParamSet.

**Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeSeqParamSet(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_seq_param_set.c:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L60) · [h264bsd_seq_param_set.h:81](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L81)


<a id="method-capi_9ba2b212d6e708d9"></a>
## `h264bsdDecodeSliceData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `currImage` | `image_t *` | Параметр исходного C-объявления. |
| `pSliceHeader` | `sliceHeader_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeSliceData ( strmData_t * pStrmData , storage_t * pStorage , image_t * currImage , sliceHeader_t * pSliceHeader )
```

------------------------------------------------------------------------------

5.1 Имя function: h264bsdDecodeSliceData

Функциональное описание:
Расшифруйте один фрагмент. function декодирует потоковые данные, т.е. макроблоки и возможные field skip_run. function h264bsdDecodeMacroblock вызывается для обработки всей остальной обработки, связанной с макроблоками.
Сопоставление макроблока с группой срезов учитывается, когда определен следующий макроблок для обработки (function h264bsdNextMbAddress).

Входы:
pStrmData pointer на structure данных stream
pStorage pointer на structure хранения. currImage pointer на текущее обработанное изображение, необходимое для внутреннего предсказания макроблоков. pSliceHeader pointer на заголовок слайса текущего слайса.

Выходы:
currImage Обработанные макроблоки записываются в текущий образ pStorage        mbStorage  Здесь обновляется structure каждого обработанного макроблока

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeSliceData(pStrmData := input_pStrmData; pStorage := input_pStorage; currImage := input_currImage; pSliceHeader := input_pSliceHeader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_data.c:56](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L56) · [h264bsd_slice_data.h:54](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L54)


<a id="method-capi_b543ee9a4291dc61"></a>
## `h264bsdDecodeSliceGroupMap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `map` | `u32 *` | Параметр исходного C-объявления. |
| `pps` | `picParamSet_t *` | Параметр исходного C-объявления. |
| `sliceGroupChangeCycle` | `u32` | Параметр исходного C-объявления. |
| `picWidth` | `u32` | Параметр исходного C-объявления. |
| `picHeight` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdDecodeSliceGroupMap ( u32 * map , picParamSet_t * pps , u32 sliceGroupChangeCycle , u32 picWidth , u32 picHeight )
```

------------------------------------------------------------------------------

function: h264bsdDecodeSliceGroupMap

Функциональное описание:
function для декодирования макроблока в карту группы срезов. Создание различных type карт групп срезов осуществляется отдельными function, определенными выше. Подробную информацию о том, как вычисляются карты групп срезов, см. в стандарте.

Входы:
pps набор parameter активного изображения sliceGroupChangeCycle   slice_group_change_cycle
picWidth                 ширина изображения в макроблоках picHeight высота изображения в макроблоках

Выходы:
Здесь хранится карта группы фрагментов карты

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeSliceGroupMap(map := input_map; pps := input_pps; sliceGroupChangeCycle := input_sliceGroupChangeCycle; picWidth := input_picWidth; picHeight := input_picHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_group_map.c:480](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.c#L480) · [h264bsd_slice_group_map.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.h#L53)


<a id="method-capi_c50b0b5fcf92f1b4"></a>
## `h264bsdDecodeSliceHeader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pSliceHeader` | `sliceHeader_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `seqParamSet_t *` | Параметр исходного C-объявления. |
| `pPicParamSet` | `picParamSet_t *` | Параметр исходного C-объявления. |
| `pNalUnit` | `nalUnit_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeSliceHeader ( strmData_t * pStrmData , sliceHeader_t * pSliceHeader , seqParamSet_t * pSeqParamSet , picParamSet_t * pPicParamSet , nalUnit_t * pNalUnit )
```

------------------------------------------------------------------------------

Имя function: h264bsdDecodeSliceHeader

Функциональное описание:
Декодируйте данные заголовка среза из stream.

Входы:
pStrmData pointer на structure данных stream pSeqParamSet pointer на активный набор parameter последовательности pPicParamSet pointer на активный набор parameter изображения pNalUnit pointer на текущую structure блока NAL

Выходы:
Здесь хранятся декодированные данные pSliceHeader.

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeSliceHeader(pStrmData := input_pStrmData; pSliceHeader := input_pSliceHeader; pSeqParamSet := input_pSeqParamSet; pPicParamSet := input_pPicParamSet; pNalUnit := input_pNalUnit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_header.c:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L74) · [h264bsd_slice_header.h:135](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L135)


<a id="method-capi_1617ef3ec9108f8f"></a>
## `h264bsdDecodeVuiParameters`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `pVuiParameters` | `vuiParameters_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdDecodeVuiParameters ( strmData_t * pStrmData , vuiParameters_t * pVuiParameters )
```

------------------------------------------------------------------------------

function: h264bsdDecodeVuiParameters

Функциональное описание:
Декодируйте parameter VUI из stream. Подробности смотрите в стандарте.

Входы:
pStrmData pointer на structure данных stream

Выходы:
Здесь хранится декодированная информация pVuiParameters.

**Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDecodeVuiParameters(pStrmData := input_pStrmData; pVuiParameters := input_pVuiParameters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_vui.c:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.c#L63) · [h264bsd_vui.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.h#L127)


<a id="method-capi_56edf3d82b3b6999"></a>
## `h264bsdDpbOutputPicture`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |

```c
dpbOutPicture_t * h264bsdDpbOutputPicture ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

function: h264bsdDpbOutputPicture

Функциональное описание:
function получения изображения следующего порядка отображения из output buffer.

**Результат:** pointer на structure выходного изображения, NULL, если нет изображений для отображения

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdDpbOutputPicture(dpb := input_dpb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:1460](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1460) · [h264bsd_dpb.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L143)


<a id="method-capi_425f413b59555bf9"></a>
## `h264bsdExtractNalUnit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pByteStream` | `u8 *` | Параметр исходного C-объявления. |
| `len` | `u32` | Параметр исходного C-объявления. |
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `readBytes` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdExtractNalUnit ( u8 * pByteStream , u32 len , strmData_t * pStrmData , u32 * readBytes )
```

------------------------------------------------------------------------------

Имя function: ExtractNalUnit

Функциональное описание:
Извлекает одну единицу NAL из buffer stream byte. Удаляет byte предотвращения эмуляции, если они присутствуют. Исходный buffer stream используется напрямую и поэтому модифицируется, если в stream присутствуют byte предотвращения эмуляции.

Предполагается, что buffer stream содержит либо ровно один блок NAL и ничего больше, либо один или несколько блоков NAL, встроенных в format stream byte, описанный в Приложении B стандарта. function определяет, какой из них используется, на основе первых byte в buffer.

Входы:
pByteStream pointer на buffer stream byte. Длина buffer stream (в byte).

Выходы:
Здесь хранится информация о stream pStrmData. readBytes количество byte "consumed" из buffer stream.

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка в stream byte

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdExtractNalUnit(pByteStream := input_pByteStream; len := input_len; pStrmData := input_pStrmData; readBytes := input_readBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_byte_stream.c:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.c#L52) · [h264bsd_byte_stream.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.h#L51)


<a id="method-capi_7a04e6c7054e3e58"></a>
## `h264bsdFillBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `fill` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `blockWidth` | `u32` | Параметр исходного C-объявления. |
| `blockHeight` | `u32` | Параметр исходного C-объявления. |
| `fillScanLength` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdFillBlock ( u8 * ref , u8 * fill , i32 x0 , i32 y0 , u32 width , u32 height , u32 blockWidth , u32 blockHeight , u32 fillScanLength )
```

------------------------------------------------------------------------------

function: h264bsdFillBlock

Функциональное описание:
Эта function получает блок эталонных пикселей. Он определяет, необходимо ли переполнение или нет, и неоднократно вызывает соответствующую function (с помощью pointer function), которая заполняет одну строку блока.
Входы:
ref pointer на опорный frame x0 координата x для блока y0 координата y для блока ширина ширина опорного frame высота высота опорного frame blockWidth ширина блока blockHeight высота блока fillScanLength длина строки в выходном array (пиксели)
Выходы:
заполнить pointer на array, в котором записан выходной блок

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdFillBlock(ref := input_ref; fill := input_fill; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; blockWidth := input_blockWidth; blockHeight := input_blockHeight; fillScanLength := input_fillScanLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:2222](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2222) · [h264bsd_reconstruct.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L72)


<a id="method-capi_69a14b56f2011420"></a>
## `h264bsdFillRow7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `fill` | `u8 *` | Параметр исходного C-объявления. |
| `left` | `i32` | Параметр исходного C-объявления. |
| `center` | `i32` | Параметр исходного C-объявления. |
| `right` | `i32` | Параметр исходного C-объявления. |

```c
void h264bsdFillRow7 ( u8 * ref , u8 * fill , i32 left , i32 center , i32 right )
```

------------------------------------------------------------------------------

function: h264bsdFillRow7

Функциональное описание:
Эта function получает ряд эталонных пикселей, когда горизонтальная координата частично отрицательна или частично больше ширины эталонного изображения (переполнение некоторых пикселей на левом и/или правом краю).
Входы:
ref pointer для ссылки на образцы левое количество пикселей для переполнения по левому краю центральное количество пикселей для копирования нужное количество пикселей для переполнения по правому краю
Выходы:
pointer заполнения, где хранятся образцы

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdFillRow7(ref := input_ref; fill := input_fill; left := input_left; center := input_center; right := input_right)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:2174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2174) · [h264bsd_reconstruct.h:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L203)


<a id="method-capi_dc57902dcaabb57f"></a>
## `h264bsdFilterPicture`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `image_t *` | Параметр исходного C-объявления. |
| `mb` | `mbStorage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdFilterPicture ( image_t * image , mbStorage_t * mb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdFilterPicture(image := input_image; mb := input_mb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_deblocking.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_deblocking.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8868a3288054e45a"></a>
## `h264bsdFlushBits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `numBits` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdFlushBits ( strmData_t * pStrmData , u32 numBits )
```

------------------------------------------------------------------------------

function: h264bsdFlushBits

Функциональное описание:
Удалить bit из buffer stream

Ввод:
pStrmData pointer на structure данных stream numBits количество bit, которые нужно удалить

Выход:
нет

**Результат:** HANTRO_OK успех END_OF_STREAM осталось недостаточно bit

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdFlushBits(pStrmData := input_pStrmData; numBits := input_numBits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_stream.c:169](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L169) · [h264bsd_stream.h:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L63)


<a id="method-capi_3f1b68bc2b3b62eb"></a>
## `h264bsdFlushBuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdFlushBuffer ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdFlushBuffer

Функциональное описание:
Очистите buffer декодированного изображения, подробности см. в dpb.c.

Входы:
pStorage pointer на structure данных storage

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdFlushBuffer(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:822](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L822) · [h264bsd_decoder.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L84)


<a id="method-capi_acc63da2101fb572"></a>
## `h264bsdFlushDpb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdFlushDpb ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

function: h264bsdFlushDpb

Функциональное описание:
function для очистки DPB. function помещает все изображения, необходимые для отображения, в output buffer. Эта function должна вызываться в конце stream для получения изображений, буферизованных для целей переупорядочения отображения.

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdFlushDpb(dpb := input_dpb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:1489](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1489) · [h264bsd_dpb.h:145](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L145)


<a id="method-capi_c7c21b60f0282daa"></a>
## `h264bsdFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdFree ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Имя function: h264bsdFree

Функциональное описание:
Бесплатное storage для декодера

Входы:
pStorage pointer на structure хранения

Выходы:
нет

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdFree(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:1115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1115) · [h264bsd_decoder.h:89](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L89)


<a id="method-capi_6c972a1f804afe88"></a>
## `h264bsdFreeDpb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdFreeDpb ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

function: h264bsdFreeDpb

Функциональное описание:
function освобождения памяти, зарезервированной для DPB.

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdFreeDpb(dpb := input_dpb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:1515](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1515) · [h264bsd_dpb.h:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L147)


<a id="method-capi_d9def4e63af4b46b"></a>
## `h264bsdGetBits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |
| `numBits` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdGetBits ( strmData_t * pStrmData , u32 numBits )
```

------------------------------------------------------------------------------

function: h264bsdGetBits

Функциональное описание:
Чтение и удаление bit из buffer stream.

Ввод:
pStrmData pointer на structure потоковых данных numBits количество bit для чтения

Выход:
нет

**Результат:** bit читаются из stream END_OF_STREAM, если осталось недостаточно bit

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdGetBits(pStrmData := input_pStrmData; numBits := input_numBits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_stream.c:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L53) · [h264bsd_stream.h:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L59)


<a id="method-capi_fdbe85514e459fad"></a>
## `h264bsdGetNeighbourMb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `neighbour` | `neighbourMb_e` | Параметр исходного C-объявления. |

```c
mbStorage_t * h264bsdGetNeighbourMb ( mbStorage_t * pMb , neighbourMb_e neighbour )
```

------------------------------------------------------------------------------

function: h264bsdGetNeighbourMb

Функциональное описание:
Получить pointer на соседний макроблок.

Входы:
pMb pointer на structure макроблока макроблока, сосед которого является желаемым. Сосед указывает, какой сосед требуется.

Выходы:
нет

**Результат:** pointer на соседний макроблок NULL, если недоступен

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdGetNeighbourMb(pMb := input_pMb; neighbour := input_neighbour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_neighbour.c:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L178) · [h264bsd_neighbour.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L69)


<a id="method-capi_687c36def289e346"></a>
## `h264bsdGetNeighbourPels`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `image_t *` | Параметр исходного C-объявления. |
| `above` | `u8 *` | Параметр исходного C-объявления. |
| `left` | `u8 *` | Параметр исходного C-объявления. |
| `mbNum` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdGetNeighbourPels ( image_t * image , u8 * above , u8 * left , u32 mbNum )
```

------------------------------------------------------------------------------

function: h264bsdGetNeighbourPels

Функциональное описание:
Получите значения пикселей из соседних макроблоков в array 'above' и 'left'.

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdGetNeighbourPels(image := input_image; above := input_above; left := input_left; mbNum := input_mbNum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_intra_prediction.c:535](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L535) · [h264bsd_intra_prediction.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L64)


<a id="method-capi_dfcb44ba833de815"></a>
## `h264bsdGetRefPicData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |
| `index` | `u32` | Параметр исходного C-объявления. |

```c
u8 * h264bsdGetRefPicData ( dpbStorage_t * dpb , u32 index )
```

------------------------------------------------------------------------------

function: h264bsdGetRefPicData

Функциональное описание:
function для получения данных опорного изображения из списка опорных изображений

**Результат:** pointer на желаемые данные эталонного изображения NULL, если указан неверный index или несуществующее изображение

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdGetRefPicData(dpb := input_dpb; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:833](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L833) · [h264bsd_dpb.h:122](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L122)


<a id="method-capi_e999410b22010c2b"></a>
## `h264bsdInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `noOutputReordering` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdInit ( storage_t * pStorage , u32 noOutputReordering )
```

------------------------------------------------------------------------------

Имя function: h264bsdInit

Функциональное описание:
Инициализируйте декодер.

Входы:
flag noOutputReordering, указывающий декодеру, что ему не нужно выполнять переупорядочение отображаемых изображений.

Выходы:
pStorage pointer на инициализированную structure хранения

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInit(pStorage := input_pStorage; noOutputReordering := input_noOutputReordering)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L71) · [h264bsd_decoder.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L64)


<a id="method-capi_ad7b814ea506c5d5"></a>
## `h264bsdInitDpb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |
| `picSizeInMbs` | `u32` | Параметр исходного C-объявления. |
| `dpbSize` | `u32` | Параметр исходного C-объявления. |
| `numRefFrames` | `u32` | Параметр исходного C-объявления. |
| `maxFrameNum` | `u32` | Параметр исходного C-объявления. |
| `noReordering` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdInitDpb ( dpbStorage_t * dpb , u32 picSizeInMbs , u32 dpbSize , u32 numRefFrames , u32 maxFrameNum , u32 noReordering )
```

------------------------------------------------------------------------------

function: h264bsdInitDpb

Функциональное описание:
function для инициализации DPB. Резервирует память для buffer, списка опорных изображений и output buffer. dpbSize указывает максимальный размер DPB, указанный levelIdc в stream.
Если flag noReordering равен FALSE, то DPB сохраняет изображения dpbSize для целей изменения порядка отображения. С другой стороны, если flag TRUE, DPB хранит только эталонные изображения maxRefFrames.
и выводит все изображения сразу.

Входы:
picSizeInMbs размер изображения в макроблоках dpbSize размер DPB (количество изображений) maxRefFrames максимальное количество опорных frame maxFrameNum максимальное количество frame noReordering flag, указывающий, что DPB не нужно готовиться к изменению порядка frame для отображения

Выходы:
pointer dpb на storage данных dpb

**Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR, если memory allocation не удалось

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInitDpb(dpb := input_dpb; picSizeInMbs := input_picSizeInMbs; dpbSize := input_dpbSize; numRefFrames := input_numRefFrames; maxFrameNum := input_maxFrameNum; noReordering := input_noReordering)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:951](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L951) · [h264bsd_dpb.h:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L102)


<a id="method-capi_22238c7504f53c6d"></a>
## `h264bsdInitMbNeighbours`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMbStorage` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `picWidth` | `u32` | Параметр исходного C-объявления. |
| `picSizeInMbs` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInitMbNeighbours ( mbStorage_t * pMbStorage , u32 picWidth , u32 picSizeInMbs )
```

------------------------------------------------------------------------------

function: h264bsdInitMbNeighbours

Функциональное описание:
Инициализируйте соседей макроблока. function устанавливает pointer соседних макроблоков в structure макроблоков так, чтобы они указывали на макроблоки слева, сверху, сверху справа и сверху слева.
pointer устанавливаются NULL, если сосед не вписывается в картинку.

Входы:
picWidth ширина картинки в макроблоках picSizeInMbs уточнять не нужно

Выходы:
Здесь хранятся pointer соседей pMbStorage каждой structure mbStorage.

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInitMbNeighbours(pMbStorage := input_pMbStorage; picWidth := input_picWidth; picSizeInMbs := input_picSizeInMbs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_neighbour.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L104) · [h264bsd_neighbour.h:66](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L66)


<a id="method-capi_72a3187b4728ae36"></a>
## `h264bsdInitRefPicList`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdInitRefPicList ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

function: h264bsdInitRefPicList

Функциональное описание:
function для инициализации списка эталонных изображений. function просто устанавливает pointer в списке в соответствии с картинками в buffer.
Предполагается, что buffer содержит изображения, отсортированные в соответствии с тем, что стандарт H.264 говорит о исходном списке эталонных изображений.

Входы:
pointer dpb на structure данных dpb

Выходы:
field dpb 'list' инициализировано

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInitRefPicList(dpb := input_dpb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:1084](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1084) · [h264bsd_dpb.h:118](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L118)


<a id="method-capi_43ea02b036cd194e"></a>
## `h264bsdInitStorage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdInitStorage ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Имя function: h264bsdInitStorage

Функциональное описание:
Инициализируйте structure storage. Устанавливает содержимое storage в '0', за исключением идентификаторов активных наборов parameter, которые инициализируются недопустимыми значениями.

Входы:

Выходы:
Здесь хранятся инициализированные данные pStorage.

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInitStorage(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:68](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L68) · [h264bsd_storage.h:158](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L158)


<a id="method-capi_28e37bd1f0987b97"></a>
## `h264bsdInterPrediction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `pMbLayer` | `macroblockLayer_t *` | Параметр исходного C-объявления. |
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |
| `mbNum` | `u32` | Параметр исходного C-объявления. |
| `image` | `image_t *` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdInterPrediction ( mbStorage_t * pMb , macroblockLayer_t * pMbLayer , dpbStorage_t * dpb , u32 mbNum , image_t * image , u8 * data )
```

------------------------------------------------------------------------------

function: h264bsdInterPrediction

Функциональное описание:
Обрабатывает один промежуточный макроблок. Выполняет прогнозирование вектора движения и восстанавливает макроблок прогнозирования. Записывает окончательный макроблок (прогноз + остаток) в выходное изображение (currImage).

Входы:
pMb pointer на информацию, специфичную для макроблока pMbLayer pointer на текущие данные макроблока из stream dpb pointer на buffer декодированного изображения mbNum текущий номер макроблока
currImage pointer на pointer выходных данных изображения, где будет храниться прогнозируемый макроблок

Выходы:
structure pMb обновляется текущим макроблоком. currImage текущий макроблок записывается в изображение. Прогноз данных сохраняется здесь.

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка в прогнозировании вектора движения

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterPrediction(pMb := input_pMb; pMbLayer := input_pMbLayer; dpb := input_dpb; mbNum := input_mbNum; image := input_image; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_inter_prediction.c:171](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.c#L171) · [h264bsd_inter_prediction.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.h#L53)


<a id="method-capi_292820b9aef5ab22"></a>
## `h264bsdInterpolateChromaHor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pRef` | `u8 *` | Параметр исходного C-объявления. |
| `predPartChroma` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `xFrac` | `u32` | Параметр исходного C-объявления. |
| `chromaPartWidth` | `u32` | Параметр исходного C-объявления. |
| `chromaPartHeight` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateChromaHor ( u8 * pRef , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 xFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

------------------------------------------------------------------------------

function: h264bsdInterpolateChromaHor

Функциональное описание:
Эта function выполняет интерполяцию цветности в горизонтальном направлении.
Перелив производится только в случае необходимости. Опорное изображение (pRef) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).
Входы:
pRef pointer на опорный frame Cb верхний левый угол x0 integer координата x для прогнозирования y0 integer координата y для прогнозирования ширина ширина опорного frame цветность в пикселях высота высота цветности опорного frame в пикселях xFrac горизонтальная доля для прогнозирования в 1/8 пикселях chromaPartWidth ширина прогнозируемая часть в пикселях chromaPartHeight высота прогнозируемой части в пикселях
Выходы:
predPartChroma pointer, куда записывается предсказанная часть

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateChromaHor(pRef := input_pRef; predPartChroma := input_predPartChroma; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; xFrac := input_xFrac; chromaPartWidth := input_chromaPartWidth; chromaPartHeight := input_chromaPartHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L86) · [h264bsd_reconstruct.h:83](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L83)


<a id="method-capi_8a07b90eb85010f2"></a>
## `h264bsdInterpolateChromaHorVer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `predPartChroma` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `xFrac` | `u32` | Параметр исходного C-объявления. |
| `yFrac` | `u32` | Параметр исходного C-объявления. |
| `chromaPartWidth` | `u32` | Параметр исходного C-объявления. |
| `chromaPartHeight` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateChromaHorVer ( u8 * ref , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 xFrac , u32 yFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

------------------------------------------------------------------------------

function: h264bsdInterpolateChromaHorVer

Функциональное описание:
Эта function выполняет интерполяцию цветности в горизонтальном и вертикальном направлении. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateChromaHorVer(ref := input_ref; predPartChroma := input_predPartChroma; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; xFrac := input_xFrac; yFrac := input_yFrac; chromaPartWidth := input_chromaPartWidth; chromaPartHeight := input_chromaPartHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:289](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L289) · [h264bsd_reconstruct.h:105](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L105)


<a id="method-capi_abc96977cdd27008"></a>
## `h264bsdInterpolateChromaVer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pRef` | `u8 *` | Параметр исходного C-объявления. |
| `predPartChroma` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `yFrac` | `u32` | Параметр исходного C-объявления. |
| `chromaPartWidth` | `u32` | Параметр исходного C-объявления. |
| `chromaPartHeight` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateChromaVer ( u8 * pRef , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 yFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

------------------------------------------------------------------------------

function: h264bsdInterpolateChromaVer

Функциональное описание:
Эта function выполняет интерполяцию цветности в вертикальном направлении.
Перелив производится только в случае необходимости. Опорное изображение (pRef) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateChromaVer(pRef := input_pRef; predPartChroma := input_predPartChroma; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; yFrac := input_yFrac; chromaPartWidth := input_chromaPartWidth; chromaPartHeight := input_chromaPartHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:193](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L193) · [h264bsd_reconstruct.h:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L94)


<a id="method-capi_329ffed4f5c73b8b"></a>
## `h264bsdInterpolateHorHalf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `mb` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateHorHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

------------------------------------------------------------------------------

function: h264bsdInterpolateHorHalf

Функциональное описание:
function для выполнения горизонтальной интерполяции положения пикселя 'b' для блока. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateHorHalf(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:730](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L730) · [h264bsd_reconstruct.h:138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L138)


<a id="method-capi_df782ee064db3416"></a>
## `h264bsdInterpolateHorQuarter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `mb` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |
| `horOffset` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateHorQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horOffset )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateHorQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; horOffset := input_horOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8d1cabd6db659b9"></a>
## `h264bsdInterpolateHorVerQuarter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `mb` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |
| `horVerOffset` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateHorVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horVerOffset )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateHorVerQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; horVerOffset := input_horVerOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20e234fad4438fd9"></a>
## `h264bsdInterpolateMidHalf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `mb` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateMidHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

------------------------------------------------------------------------------

function: h264bsdInterpolateMidHalf

Функциональное описание:
function для выполнения горизонтальной и вертикальной интерполяции положения пикселя 'j' для блока. Перелив производится только в случае необходимости.
Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateMidHalf(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:1197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1197) · [h264bsd_reconstruct.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L170)


<a id="method-capi_cfa505135aa089d3"></a>
## `h264bsdInterpolateMidHorQuarter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `mb` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |
| `horOffset` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateMidHorQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horOffset )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateMidHorQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; horOffset := input_horOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17d2cec8eb918880"></a>
## `h264bsdInterpolateMidVerQuarter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `mb` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |
| `verOffset` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateMidVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 verOffset )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateMidVerQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; verOffset := input_verOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L180)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b712f13b26b16e2b"></a>
## `h264bsdInterpolateVerHalf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `mb` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateVerHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

------------------------------------------------------------------------------

function: h264bsdInterpolateVerHalf

Функциональное описание:
function для выполнения вертикальной интерполяции положения пикселя 'h' для блока. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateVerHalf(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:478](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L478) · [h264bsd_reconstruct.h:117](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L117)


<a id="method-capi_ef7fc9fd00a72f6b"></a>
## `h264bsdInterpolateVerQuarter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ref` | `u8 *` | Параметр исходного C-объявления. |
| `mb` | `u8 *` | Параметр исходного C-объявления. |
| `x0` | `i32` | Параметр исходного C-объявления. |
| `y0` | `i32` | Параметр исходного C-объявления. |
| `width` | `u32` | Параметр исходного C-объявления. |
| `height` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |
| `verOffset` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdInterpolateVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 verOffset )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdInterpolateVerQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; verOffset := input_verOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_446275260a8f3a01"></a>
## `h264bsdIntra16x16Prediction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |
| `residual` | `i32 [ ] [ 16 ]` | Параметр исходного C-объявления. |
| `above` | `u8 *` | Параметр исходного C-объявления. |
| `left` | `u8 *` | Параметр исходного C-объявления. |
| `constrainedIntraPred` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdIntra16x16Prediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 constrainedIntraPred )
```

------------------------------------------------------------------------------

function: Intra16x16Prediction

Функциональное описание:
Выполните режим внутреннего прогнозирования 16x16 для пикселей яркости и добавьте остаток в прогноз. Полученные пиксели яркости сохраняются в array макроблоков 'data'.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdIntra16x16Prediction(pMb := input_pMb; data := input_data; residual := input_residual; above := input_above; left := input_left; constrainedIntraPred := input_constrainedIntraPred)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_intra_prediction.c:616](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L616) · [h264bsd_intra_prediction.h:58](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L58)


<a id="method-capi_3ba0fd1fdcdb8fbf"></a>
## `h264bsdIntra4x4Prediction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |
| `mbLayer` | `macroblockLayer_t *` | Параметр исходного C-объявления. |
| `above` | `u8 *` | Параметр исходного C-объявления. |
| `left` | `u8 *` | Параметр исходного C-объявления. |
| `constrainedIntraPred` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdIntra4x4Prediction ( mbStorage_t * pMb , u8 * data , macroblockLayer_t * mbLayer , u8 * above , u8 * left , u32 constrainedIntraPred )
```

------------------------------------------------------------------------------

function: Intra4x4Prediction

Функциональное описание:
Выполните внутреннее предсказание 4x4 для пикселей яркости и добавьте остаток в предсказание. Полученные пиксели яркости сохраняются в array макроблоков 'data'. Режим внутреннего прогнозирования 4x4 для каждого блока хранится в structure 'pMb'.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdIntra4x4Prediction(pMb := input_pMb; data := input_data; mbLayer := input_mbLayer; above := input_above; left := input_left; constrainedIntraPred := input_constrainedIntraPred)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_intra_prediction.c:689](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L689) · [h264bsd_intra_prediction.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L55)


<a id="method-capi_4b894d0350c67b9c"></a>
## `h264bsdIntraChromaPrediction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |
| `residual` | `i32 [ ] [ 16 ]` | Параметр исходного C-объявления. |
| `above` | `u8 *` | Параметр исходного C-объявления. |
| `left` | `u8 *` | Параметр исходного C-объявления. |
| `predMode` | `u32` | Параметр исходного C-объявления. |
| `constrainedIntraPred` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdIntraChromaPrediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 predMode , u32 constrainedIntraPred )
```

------------------------------------------------------------------------------

function: IntraChromaPrediction

Функциональное описание:
Выполните внутреннее предсказание для пикселей цветности и добавьте остаток в предсказание. Полученные пиксели цветности сохраняются в 'data'.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdIntraChromaPrediction(pMb := input_pMb; data := input_data; residual := input_residual; above := input_above; left := input_left; predMode := input_predMode; constrainedIntraPred := input_constrainedIntraPred)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_intra_prediction.c:835](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L835) · [h264bsd_intra_prediction.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L61)


<a id="method-capi_d905bc8433842a0e"></a>
## `h264bsdIntraPrediction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `mbLayer` | `macroblockLayer_t *` | Параметр исходного C-объявления. |
| `image` | `image_t *` | Параметр исходного C-объявления. |
| `mbNum` | `u32` | Параметр исходного C-объявления. |
| `constrainedIntraPred` | `u32` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |

```c
u32 h264bsdIntraPrediction ( mbStorage_t * pMb , macroblockLayer_t * mbLayer , image_t * image , u32 mbNum , u32 constrainedIntraPred , u8 * data )
```

------------------------------------------------------------------------------

function: h264bsdIntraPrediction

Функциональное описание:
Обрабатывает один внутренний макроблок. Выполняет внутреннее прогнозирование, используя указанный режим прогнозирования. Записывает итоговый макроблок (прогноз + остаток) в выходное изображение (изображение)

Входы:
pMb pointer на информацию, специфичную для макроблока mbLayer pointer на текущие данные макроблока из изображения stream, pointer на выходное изображение mbNum текущий номер макроблока constrainedIntraPred flag, указывающий, используются ли соседние промежуточные макроблоки во внутреннем pointer данных прогнозирования, где будет храниться выходной макроблок

Выходы:
structure pMb обновляется с использованием текущего изображения макроблока. Текущий макроблок записывается в данные изображения. Здесь хранится текущий макроблок.

**Результат:** HANTRO_OK успех HANTRO_NOK ошибка во внутреннем прогнозировании

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdIntraPrediction(pMb := input_pMb; mbLayer := input_mbLayer; image := input_image; mbNum := input_mbNum; constrainedIntraPred := input_constrainedIntraPred; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_intra_prediction.c:450](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L450) · [h264bsd_intra_prediction.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L52)


<a id="method-capi_9d64f73680fc2cfa"></a>
## `h264bsdIsByteAligned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `strmData_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdIsByteAligned ( strmData_t * )
```

------------------------------------------------------------------------------

function: h264bsdIsByteAligned

Функциональное описание:
Проверьте, выровнена ли текущая позиция stream по byte.

Входы:
pStrmData pointer на structure данных stream

Выходы:
нет

**Результат:** stream TRUE выровнен по byte. stream FALSE не выровнен по byte.

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdIsByteAligned(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_stream.c:211](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L211) · [h264bsd_stream.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L65)


<a id="method-capi_244dbf9ddb9f073f"></a>
## `h264bsdIsEndOfPicture`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdIsEndOfPicture ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdIsEndOfPicture

Функциональное описание:
Определите, находится ли декодер в конце изображения. Эта информация необходима для определения того, когда следует выполнять процессы деблокирующей фильтрации и маркировки опорного изображения.

Если декодер обрабатывает первичные фрагменты, return value определяется путем проверки значения numDecodedMbs в storage. С другой стороны, если декодер обрабатывает избыточные фрагменты, numDecodedMbs может не содержать достоверной информацииa, и каждый макроблок необходимо проверять отдельно.

Входы:
pStorage pointer на structure хранения

Выходы:
нет

**Результат:** HANTRO_TRUE конец изображения HANTRO_FALSE нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdIsEndOfPicture(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:501](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L501) · [h264bsd_storage.h:161](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L161)


<a id="method-capi_4ca6aeee957e07bd"></a>
## `h264bsdIsNeighbourAvailable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMb` | `mbStorage_t *` | Параметр исходного C-объявления. |
| `pNeighbour` | `mbStorage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdIsNeighbourAvailable ( mbStorage_t * pMb , mbStorage_t * pNeighbour )
```

------------------------------------------------------------------------------

function: h264bsdIsNeighbourAvailable

Функциональное описание:
Проверьте, доступен ли соседний макроблок. Соседний макроблок считается доступным, если он находится внутри изображения и принадлежит тому же слайсу, что и текущий макроблок.

Входы:
pMb pointer на текущий макроблок pNeighbour pointer на соседний макроблок

Выходы:
нет

**Результат:** Сосед TRUE доступен Сосед FALSE недоступен

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdIsNeighbourAvailable(pMb := input_pMb; pNeighbour := input_pNeighbour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_neighbour.c:348](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L348) · [h264bsd_neighbour.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L71)


<a id="method-capi_4f267c23a1fa8cd7"></a>
## `h264bsdIsStartOfPicture`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdIsStartOfPicture ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdIsStartOfPicture

Функциональное описание:
Определите, находится ли декодер в начале изображения. Эта информация необходима для принятия решения о том, следует ли вызывать function h264bsdActivateParamSets и h264bsdCheckGapsInFrameNum. function считает, что новое изображение начинается, если заголовки слайсов не были успешно декодированы для текущей единицы доступа.

Входы:
pStorage pointer на structure хранения

Выходы:
нет

**Результат:** HANTRO_TRUE новое изображение запускается HANTRO_FALSE не запускается

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdIsStartOfPicture(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:463](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L463) · [h264bsd_storage.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L160)


<a id="method-capi_d0a5348bd356ca82"></a>
## `h264bsdMarkDecRefPic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |
| `mark` | `decRefPicMarking_t *` | Параметр исходного C-объявления. |
| `image` | `image_t *` | Параметр исходного C-объявления. |
| `frameNum` | `u32` | Параметр исходного C-объявления. |
| `picOrderCnt` | `i32` | Параметр исходного C-объявления. |
| `isIdr` | `u32` | Параметр исходного C-объявления. |
| `picId` | `u32` | Параметр исходного C-объявления. |
| `numErrMbs` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdMarkDecRefPic ( dpbStorage_t * dpb , decRefPicMarking_t * mark , image_t * image , u32 frameNum , i32 picOrderCnt , u32 isIdr , u32 picId , u32 numErrMbs )
```

------------------------------------------------------------------------------

function: h264bsdMarkDecRefPic

Функциональное описание:
function для выполнения процесса маркировки эталонного изображения. Эту function следует вызывать как для эталонных, так и для неэталонных изображений.  Нестандартные изображения должны иметь pointer отметки, установленный на NULL.

Входы:
dpb pointer на structure данных DPB mark pointer на опорное изображение команды маркировки pointer изображения на текущее изображение, которое должно быть помещено в buffer frameNum номер frame текущего изображения picOrderCnt счетчик порядка изображений для текущего изображения isIdr flag, указывающий, является ли текущее изображение изображением IDR currentPicId идентификатор текущего изображения из приложения, сохраненный вместе с изображением numErrMbs количество скрытых макроблоков в текущем изображении, сохраненное вместе с изображением

Выходы:
dpb 'buffer' изменен, возможные выходные frame помещены в 'outBuf'.

**Результат:** HANTRO_OK успех HANTRO_NOK неудача

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdMarkDecRefPic(dpb := input_dpb; mark := input_mark; image := input_image; frameNum := input_frameNum; picOrderCnt := input_picOrderCnt; isIdr := input_isIdr; picId := input_picId; numErrMbs := input_numErrMbs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:596](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L596) · [h264bsd_dpb.h:130](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L130)


<a id="method-capi_4def623b1bb73491"></a>
## `h264bsdMarkSliceCorrupted`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `firstMbInSlice` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdMarkSliceCorrupted ( storage_t * pStorage , u32 firstMbInSlice )
```

------------------------------------------------------------------------------

5.3 Имя function: h264bsdMarkSliceCorrupted

Функциональное описание:
Пометить макроблоки среза как поврежденные. Если в storage слайсов установлен lastMbAddr -> picWidhtInMbs (или хотя бы 10), макроблоки обратно из lastMbAddr помечаются как поврежденные. Однако, если lastMbAddr не установлен -> помечаются все макроблоки среза.

Входы:
pStorage pointer на structure хранения firstMbInSlice адрес первого макроблока в слайсе, он идентифицирует слайс, который должен быть помечен как поврежденный

Выходы:
pStorage        mbStorage  для поврежденных макроблоков обновлено

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdMarkSliceCorrupted(pStorage := input_pStorage; firstMbInSlice := input_firstMbInSlice)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_slice_data.c:275](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L275) · [h264bsd_slice_data.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L57)


<a id="method-capi_18db15f107ca08ac"></a>
## `h264bsdMatrixCoefficients`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdMatrixCoefficients ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdMatrixCoefficients

Функциональное описание:
Получите значение matrix_coefficients, полученное в данных VUI.

Входы:
pStorage pointer на structure хранения

Выходы:
значение matrix_coefficients, если получено 2, в противном случае (это значение по умолчанию)

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdMatrixCoefficients(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:912](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L912) · [h264bsd_decoder.h:77](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L77)


<a id="method-capi_a460881b55ccd7a0"></a>
## `h264bsdMbPartPredMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbType` | `mbType_e` | Параметр исходного C-объявления. |

```c
mbPartPredMode_e h264bsdMbPartPredMode ( mbType_e mbType )
```

------------------------------------------------------------------------------

function: h264bsdMbPartPredMode

Функциональное описание:
Возвращает режим прогнозирования type макроблока.

------------------------------------------------------------------------------

**Native result:** `mbPartPredMode_e`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdMbPartPredMode(mbType := input_mbType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_macroblock_layer.c:245](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L245) · [h264bsd_macroblock_layer.h:206](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L206)


<a id="method-capi_2e010c3bc7e85ca7"></a>
## `h264bsdMoreRbspData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `strmData` | `strmData_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdMoreRbspData ( strmData_t * strmData )
```

------------------------------------------------------------------------------

5.3 function: h264bsdMoreRbspData

Функциональное описание:
Проверьте, есть ли еще данные в текущем RBSP. Стандарт определяет эту function так, чтобы было больше данных, если
-осталось более 8 bit или
-последние bit не являются завершающими bit RBSP

Входы:
pStrmData pointer на structure данных stream

Выходы:
нет

**Результат:** HANTRO_TRUE данных больше HANTRO_FALSE данных больше нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdMoreRbspData(strmData := input_strmData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_util.c:150](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L150) · [h264bsd_util.h:172](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L172)


<a id="method-capi_7077fa7d821a036d"></a>
## `h264bsdNeighbour4x4BlockA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `blockIndex` | `u32` | Параметр исходного C-объявления. |

```c
const neighbour_t * h264bsdNeighbour4x4BlockA ( u32 blockIndex )
```

------------------------------------------------------------------------------

function: h264bsdNeighbour4x4BlockA

Функциональное описание:
Получите левый сосед блока. function возвращает pointer на таблицу, определенную в начале файла.

Входы:
blockIndex указывает блок, соседи которого нужны.

Выходы:

**Результат:** pointer на соседнюю structure

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockA(blockIndex := input_blockIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_neighbour.c:224](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L224) · [h264bsd_neighbour.h:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L73)


<a id="method-capi_441e5a3b61c0859f"></a>
## `h264bsdNeighbour4x4BlockB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `blockIndex` | `u32` | Параметр исходного C-объявления. |

```c
const neighbour_t * h264bsdNeighbour4x4BlockB ( u32 blockIndex )
```

------------------------------------------------------------------------------

function: h264bsdNeighbour4x4BlockB

Функциональное описание:
Поднимитесь выше соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

Входы:
blockIndex указывает блок, соседи которого нужны.

Выходы:

**Результат:** pointer на соседнюю structure

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockB(blockIndex := input_blockIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_neighbour.c:255](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L255) · [h264bsd_neighbour.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L74)


<a id="method-capi_da7708e07403da08"></a>
## `h264bsdNeighbour4x4BlockC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `blockIndex` | `u32` | Параметр исходного C-объявления. |

```c
const neighbour_t * h264bsdNeighbour4x4BlockC ( u32 blockIndex )
```

------------------------------------------------------------------------------

function: h264bsdNeighbour4x4BlockC

Функциональное описание:
Найдите правого соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

Входы:
blockIndex указывает блок, соседи которого нужны.

Выходы:

**Результат:** pointer на соседнюю structure

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockC(blockIndex := input_blockIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_neighbour.c:286](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L286) · [h264bsd_neighbour.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L75)


<a id="method-capi_7d5e1c50547e4214"></a>
## `h264bsdNeighbour4x4BlockD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `blockIndex` | `u32` | Параметр исходного C-объявления. |

```c
const neighbour_t * h264bsdNeighbour4x4BlockD ( u32 blockIndex )
```

------------------------------------------------------------------------------

function: h264bsdNeighbour4x4BlockD

Функциональное описание:
Получить верхнего левого соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

Входы:
blockIndex указывает блок, соседи которого нужны.

Выходы:

**Результат:** pointer на соседнюю structure

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockD(blockIndex := input_blockIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_neighbour.c:317](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L317) · [h264bsd_neighbour.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L76)


<a id="method-capi_5126d8296006af97"></a>
## `h264bsdNextMbAddress`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSliceGroupMap` | `u32 *` | Параметр исходного C-объявления. |
| `picSizeInMbs` | `u32` | Параметр исходного C-объявления. |
| `currMbAddr` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdNextMbAddress ( u32 * pSliceGroupMap , u32 picSizeInMbs , u32 currMbAddr )
```

------------------------------------------------------------------------------

5.4 function: h264bsdNextMbAddress

Функциональное описание:
Получить адрес следующего макроблока в текущей группе слайсов.

Входы:
pSliceGroupMap Группа слайсов для каждого макроблока picSizeInMbs Размер изображения currMbAddr с чего начать

Выходы:
нет

**Результат:** адрес следующего макроблока 0, если ни один из следующих макроблоков не принадлежит той же группе слайсов, что и currMbAddr

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNextMbAddress(pSliceGroupMap := input_pSliceGroupMap; picSizeInMbs := input_picSizeInMbs; currMbAddr := input_currMbAddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_util.c:197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L197) · [h264bsd_util.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L174)


<a id="method-capi_c063a63c80af8cae"></a>
## `h264bsdNextOutputPicture`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `picId` | `u32 *` | Параметр исходного C-объявления. |
| `isIdrPic` | `u32 *` | Параметр исходного C-объявления. |
| `numErrMbs` | `u32 *` | Параметр исходного C-объявления. |

```c
u8 * h264bsdNextOutputPicture ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

------------------------------------------------------------------------------

function: h264bsdNextOutputPicture

Функциональное описание:
Получить следующее выходное изображение в порядке отображения.

Входы:
pStorage pointer на structure данных storage

Выходы:
picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

**Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNextOutputPicture(pStorage := input_pStorage; picId := input_picId; isIdrPic := input_isIdrPic; numErrMbs := input_numErrMbs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:577](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L577) · [h264bsd_decoder.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L69)


<a id="method-capi_bf0a65bd2bc1c67e"></a>
## `h264bsdNextOutputPictureBGRA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `picId` | `u32 *` | Параметр исходного C-объявления. |
| `isIdrPic` | `u32 *` | Параметр исходного C-объявления. |
| `numErrMbs` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 * h264bsdNextOutputPictureBGRA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

------------------------------------------------------------------------------

function: h264bsdNextOutputPictureRGBA

Функциональное описание:
Получите следующее выходное изображение в порядке отображения, преобразованное в BGRA.
BGRA  — цветовой format, наиболее часто используемый Windows.

Входы:
pStorage pointer на structure данных storage

Выходы:
picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

**Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNextOutputPictureBGRA(pStorage := input_pStorage; picId := input_picId; isIdrPic := input_isIdrPic; numErrMbs := input_numErrMbs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:668](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L668) · [h264bsd_decoder.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L71)


<a id="method-capi_f7978bacba2f298c"></a>
## `h264bsdNextOutputPictureRGBA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `picId` | `u32 *` | Параметр исходного C-объявления. |
| `isIdrPic` | `u32 *` | Параметр исходного C-объявления. |
| `numErrMbs` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 * h264bsdNextOutputPictureRGBA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

------------------------------------------------------------------------------

function: h264bsdNextOutputPictureRGBA

Функциональное описание:
Получите следующее выходное изображение в порядке отображения, преобразованное в RGBA.
RGBA  — цветовой format, наиболее часто используемый OpenGL.

Входы:
pStorage pointer на structure данных storage

Выходы:
picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

**Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNextOutputPictureRGBA(pStorage := input_pStorage; picId := input_picId; isIdrPic := input_isIdrPic; numErrMbs := input_numErrMbs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:626](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L626) · [h264bsd_decoder.h:70](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L70)


<a id="method-capi_15de9c4d105ffd52"></a>
## `h264bsdNextOutputPictureYCbCrA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `picId` | `u32 *` | Параметр исходного C-объявления. |
| `isIdrPic` | `u32 *` | Параметр исходного C-объявления. |
| `numErrMbs` | `u32 *` | Параметр исходного C-объявления. |

```c
u32 * h264bsdNextOutputPictureYCbCrA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

------------------------------------------------------------------------------

function: h264bsdNextOutputPictureYCbCrA

Функциональное описание:
Получите следующее выходное изображение в порядке отображения, преобразованное в YCbCrA.
YCbCrA — это format 4:4:4 , в котором используются пиксели u32, где MSB — альфа.

Входы:
pStorage pointer на structure данных storage

Выходы:
picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

**Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNextOutputPictureYCbCrA(pStorage := input_pStorage; picId := input_picId; isIdrPic := input_isIdrPic; numErrMbs := input_numErrMbs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:710](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L710) · [h264bsd_decoder.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L72)


<a id="method-capi_8c122af9a1d95035"></a>
## `h264bsdNumMbPart`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbType` | `mbType_e` | Параметр исходного C-объявления. |

```c
u32 h264bsdNumMbPart ( mbType_e mbType )
```

------------------------------------------------------------------------------

function: h264bsdNumMbPart

Функциональное описание:
Возвращает количество разделов макроблока в type макроблока.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNumMbPart(mbType := input_mbType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_macroblock_layer.c:273](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L273) · [h264bsd_macroblock_layer.h:195](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L195)


<a id="method-capi_4d9d9dcc53e87aab"></a>
## `h264bsdNumSubMbPart`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `subMbType` | `subMbType_e` | Параметр исходного C-объявления. |

```c
u32 h264bsdNumSubMbPart ( subMbType_e subMbType )
```

------------------------------------------------------------------------------

function: h264bsdNumSubMbPart

Функциональное описание:
Возвращает количество подразделов в type субмакроблока.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdNumSubMbPart(subMbType := input_subMbType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_macroblock_layer.c:309](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L309) · [h264bsd_macroblock_layer.h:196](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L196)


<a id="method-capi_286216f5492e4d39"></a>
## `h264bsdPicHeight`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdPicHeight ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdPicHeight

Функциональное описание:
Получить высоту изображения в макроблоках

Входы:
pStorage pointer на structure данных storage

Выходы:
нет

**Результат:** ширина изображения 0, если наборы parameter еще не активированы

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdPicHeight(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:787](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L787) · [h264bsd_decoder.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L75)


<a id="method-capi_6d5be7998ad2af01"></a>
## `h264bsdPicWidth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdPicWidth ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdPicWidth

Функциональное описание:
Получить ширину изображения в макроблоках

Входы:
pStorage pointer на structure данных storage

Выходы:
нет

**Результат:** ширина изображения 0, если наборы parameter еще не активированы

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdPicWidth(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:752](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L752) · [h264bsd_decoder.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L74)


<a id="method-capi_dc0ed52d2cdfae7c"></a>
## `h264bsdPredModeIntra16x16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbType` | `mbType_e` | Параметр исходного C-объявления. |

```c
u32 h264bsdPredModeIntra16x16 ( mbType_e mbType )
```

------------------------------------------------------------------------------

function: h264bsdPredModeIntra16x16

Функциональное описание:
Возвращает режим прогнозирования для внутреннего макроблока 16x16.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdPredModeIntra16x16(mbType := input_mbType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_macroblock_layer.c:910](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L910) · [h264bsd_macroblock_layer.h:204](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L204)


<a id="method-capi_e25035e4e205a74f"></a>
## `h264bsdPredictSamples`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `u8 *` | Параметр исходного C-объявления. |
| `mv` | `mv_t *` | Параметр исходного C-объявления. |
| `refPic` | `image_t *` | Параметр исходного C-объявления. |
| `xA` | `u32` | Параметр исходного C-объявления. |
| `yA` | `u32` | Параметр исходного C-объявления. |
| `partX` | `u32` | Параметр исходного C-объявления. |
| `partY` | `u32` | Параметр исходного C-объявления. |
| `partWidth` | `u32` | Параметр исходного C-объявления. |
| `partHeight` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdPredictSamples ( u8 * data , mv_t * mv , image_t * refPic , u32 xA , u32 yA , u32 partX , u32 partY , u32 partWidth , u32 partHeight )
```

------------------------------------------------------------------------------

function: h264bsdPredictSamples

Функциональное описание:
Эта function восстанавливает прогноз для раздела макроблока.
Прогноз либо копируется, либо интерполируется с использованием опорного frame и вектора движения. Прогнозируются как яркость, так и цветность. Прогноз сохраняется в заданном array макроблоков (данных).
Входы:
pointer данных на array макроблоков (byte 384) для вывода mv pointer на вектор движения, используемый для прогнозирования refPic pointer на structure опорного изображения xA координата x для текущего макроблока yA координата y для текущего макроблока partX offset x для раздела в макроблоке partY offset по оси Y для раздела в макроблоке partWidth Ширина раздела partHeight Высота раздела
Выходы:
array макроблоков данных (16x16+8x8+8x8), где прогнозируемый раздел сохраняется в правильной позиции

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdPredictSamples(data := input_data; mv := input_mv; refPic := input_refPic; xA := input_xA; yA := input_yA; partX := input_partX; partY := input_partY; partWidth := input_partWidth; partHeight := input_partHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_reconstruct.c:1793](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1793) · [h264bsd_reconstruct.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L52)


<a id="method-capi_7601d609de7ec625"></a>
## `h264bsdProcessBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `i32 *` | Параметр исходного C-объявления. |
| `qp` | `u32` | Параметр исходного C-объявления. |
| `skip` | `u32` | Параметр исходного C-объявления. |
| `coeffMap` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdProcessBlock ( i32 * data , u32 qp , u32 skip , u32 coeffMap )
```

------------------------------------------------------------------------------

function: h264bsdProcessBlock

Функциональное описание:
function выполняет обратное зигзагообразное сканирование, обратное масштабирование и обратное преобразование для остаточного блока яркости или цветности.

Входы:
pointer данных на данные, подлежащие обработке. parameter квантования qp. Пропустить обработку данных[0], установить ненулевое значение, если коэффициент постоянного тока обрабатывается отдельно. coeffMap        16 lsb указывает, какие коэффициенты ненулевые, bit 0 (lsb) для коэффициента 0, bit 1 для коэффициента 1 и т. д.

Выходы:
данные обработанные данные

**Результат:** HANTRO_OK успешно обработанные данные HANTRO_NOK находятся за пределами допустимого диапазона [-512, 511]

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdProcessBlock(data := input_data; qp := input_qp; skip := input_skip; coeffMap := input_coeffMap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_transform.c:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L73) · [h264bsd_transform.h:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L50)


<a id="method-capi_3d41c472e7d9f2f5"></a>
## `h264bsdProcessChromaDc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `i32 *` | Параметр исходного C-объявления. |
| `qp` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdProcessChromaDc ( i32 * data , u32 qp )
```

------------------------------------------------------------------------------

function: h264bsdProcessChromaDc

Функциональное описание:
function выполняет обратное преобразование и обратное масштабирование для блока коэффициентов цветности DC.

Входы:
pointer данных на данные, подлежащие обработке, parameter квантования qp

Выходы:
данные обработанные данные

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdProcessChromaDc(data := input_data; qp := input_qp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_transform.c:340](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L340) · [h264bsd_transform.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L52)


<a id="method-capi_c41a555846e8967f"></a>
## `h264bsdProcessLumaDc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `i32 *` | Параметр исходного C-объявления. |
| `qp` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdProcessLumaDc ( i32 * data , u32 qp )
```

------------------------------------------------------------------------------

function: h264bsdProcessLumaDc

Функциональное описание:
function выполняет обратное зигзагообразное сканирование, обратное преобразование и обратное масштабирование для блока коэффициентов яркости DC.

Входы:
pointer данных на данные, подлежащие обработке, parameter квантования qp

Выходы:
данные обработанные данные

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdProcessLumaDc(data := input_data; qp := input_qp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_transform.c:236](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L236) · [h264bsd_transform.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L51)


<a id="method-capi_615725e872c3fa2a"></a>
## `h264bsdProfile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdProfile ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdProfile

Функциональное описание:
Получить информацию профиля от активного SPS

Входы:
pStorage pointer на structure хранения

Выходы:
profile — текущий profile

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdProfile(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:1070](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1070) · [h264bsd_decoder.h:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L86)


<a id="method-capi_caa7d5da9a81d948"></a>
## `h264bsdRbspTrailingBits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `strmData` | `strmData_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdRbspTrailingBits ( strmData_t * strmData )
```

------------------------------------------------------------------------------

5.2 function: h264bsdRbspTrailingBits

Функциональное описание:
Проверьте конечные bit payload необработанного байтового stream (RBSP), т. е. заполнение.
Остальная часть текущего byte (весь byte, если byte уже выровнен) в buffer stream должна содержать bit '1', за которым следуют ноль или более bit '0'.

Входы:
pStrmData pointer на structure данных stream

Выходы:
нет

**Результат:** HANTRO_OK      RBSP обнаружены конечные bit HANTRO_NOK в противном случае

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdRbspTrailingBits(strmData := input_strmData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_util.c:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L102) · [h264bsd_util.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L170)


<a id="method-capi_72f3c6d65475bb8e"></a>
## `h264bsdReorderRefPicList`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |
| `order` | `refPicListReordering_t *` | Параметр исходного C-объявления. |
| `currFrameNum` | `u32` | Параметр исходного C-объявления. |
| `numRefIdxActive` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdReorderRefPicList ( dpbStorage_t * dpb , refPicListReordering_t * order , u32 currFrameNum , u32 numRefIdxActive )
```

------------------------------------------------------------------------------

function: h264bsdReorderRefPicList

Функциональное описание:
function для выполнения изменения порядка списка опорных изображений на основе команд изменения порядка, полученных в заголовке фрагмента. Подробности процесса см. в стандарте H.264.

Входы:
pointer dpb на structure хранения dpb, pointer порядка на команды изменения порядка currFrameNum номер текущего frame numRefIdxActive количество активных опорных index для текущего изображения

Выходы:
dpb 'list' field structure переупорядочено

**Результат:** HANTRO_OK успех HANTRO_NOK, если в командах изменения порядка указаны несуществующие изображения.

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdReorderRefPicList(dpb := input_dpb; order := input_order; currFrameNum := input_currFrameNum; numRefIdxActive := input_numRefIdxActive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:199](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L199) · [h264bsd_dpb.h:124](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L124)


<a id="method-capi_c1d16e32da79d3d5"></a>
## `h264bsdResetDpb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpb` | `dpbStorage_t *` | Параметр исходного C-объявления. |
| `picSizeInMbs` | `u32` | Параметр исходного C-объявления. |
| `dpbSize` | `u32` | Параметр исходного C-объявления. |
| `numRefFrames` | `u32` | Параметр исходного C-объявления. |
| `maxFrameNum` | `u32` | Параметр исходного C-объявления. |
| `noReordering` | `u32` | Параметр исходного C-объявления. |

```c
u32 h264bsdResetDpb ( dpbStorage_t * dpb , u32 picSizeInMbs , u32 dpbSize , u32 numRefFrames , u32 maxFrameNum , u32 noReordering )
```

------------------------------------------------------------------------------

function: h264bsdResetDpb

Функциональное описание:
function сброса DPB. Эту function следует вызывать, когда слайс IDR (кроме первого) активирует новый набор parameter последовательности.
function вызывает h264bsdFreeDpb для освобождения старой выделенной памяти и h264bsdInitDpb для повторной инициализации DPB. Те же входные, выходные и возвращаемые данные, что и для h264bsdInitDpb.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdResetDpb(dpb := input_dpb; picSizeInMbs := input_picSizeInMbs; dpbSize := input_dpbSize; numRefFrames := input_numRefFrames; maxFrameNum := input_maxFrameNum; noReordering := input_noReordering)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_dpb.c:1048](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1048) · [h264bsd_dpb.h:110](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L110)


<a id="method-capi_6045a21513f85652"></a>
## `h264bsdResetStorage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdResetStorage ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdResetStorage

Функциональное описание:
Сбросить содержимое storage. Это следует вызывать до начала обработки нового изображения.

Входы:
pStorage pointer на structure хранения

Выходы:
нет

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdResetStorage(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:421](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L421) · [h264bsd_storage.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L159)


<a id="method-capi_183b82f896aae20d"></a>
## `h264bsdSampleAspectRatio`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `sarWidth` | `u32 *` | Параметр исходного C-объявления. |
| `sarHeight` | `u32 *` | Параметр исходного C-объявления. |

```c
void h264bsdSampleAspectRatio ( storage_t * pStorage , u32 * sarWidth , u32 * sarHeight )
```

------------------------------------------------------------------------------

function: h264bsdSampleAspectRatio

Функциональное описание:
Получить соотношение сторон, полученное в данных VUI.

Входы:
pStorage pointer на structure хранения

Выходы:
sarWidth образец соотношения сторон, высота sarHeight образец соотношения сторон, ширина

------------------------------------------------------------------------------

**Native result:** `void`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdSampleAspectRatio(pStorage := input_pStorage; sarWidth := input_sarWidth; sarHeight := input_sarHeight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:1003](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1003) · [h264bsd_decoder.h:80](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L80)


<a id="method-capi_01bb584f85f220df"></a>
## `h264bsdSetCurrImageMbPointers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `image_t *` | Параметр исходного C-объявления. |
| `mbNum` | `u32` | Параметр исходного C-объявления. |

```c
void h264bsdSetCurrImageMbPointers ( image_t * image , u32 mbNum )
```

------------------------------------------------------------------------------

5.5 function: h264bsdSetCurrImageMbPointers

Функциональное описание:
Установите pointer яркости и цветности в image_t для текущего MB.

Входы:
изображение Текущее изображение mbNum номер текущего изображения MB

Выходы:
нет

**Результат:** нет
------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdSetCurrImageMbPointers(image := input_image; mbNum := input_mbNum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_util.c:248](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L248) · [h264bsd_util.h:176](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L176)


<a id="method-capi_8e743eec98933d86"></a>
## `h264bsdShowBits32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStrmData` | `strmData_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdShowBits32 ( strmData_t * pStrmData )
```

------------------------------------------------------------------------------

function: h264bsdShowBits32

Функциональное описание:
Считайте bit 32 из buffer stream. buffer оставляется как есть, т.е.
никакие bit не удаляются. Первый bit, считанный из stream, — это MSB return value. Если в buffer недостаточно bit -> bit за концом stream в return value устанавливаются в '0'.

Ввод:
pStrmData pointer на structure данных stream

Выход:
нет

**Результат:** bit, считанные из stream

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdShowBits32(pStrmData := input_pStrmData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_stream.c:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L94) · [h264bsd_stream.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L61)


<a id="method-capi_f9ff8ff378b7025d"></a>
## `h264bsdShutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
void h264bsdShutdown ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdShutdown

Функциональное описание:
Завершите работу instance декодера. function освобождает всю память, выделенную для instance декодера.

Входы:
pStorage pointer на structure данных storage

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdShutdown(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:517](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L517) · [h264bsd_decoder.h:67](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L67)


<a id="method-capi_4c539e78770fd624"></a>
## `h264bsdStorePicParamSet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `pPicParamSet` | `picParamSet_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdStorePicParamSet ( storage_t * pStorage , picParamSet_t * pPicParamSet )
```

------------------------------------------------------------------------------

function: h264bsdStorePicParamSet

Функциональное описание:
Сохраните набор parameter изображения в storage. Если активный PPS перезаписан -> проверьте, изменяется ли активный SPS, и если да, -> установите parameter для принудительной повторной активации наборов parameter.

Входы:
pStorage pointer на structure хранения pPicParamSet pointer на набор parameter для сохранения

Выходы:
нет

**Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdStorePicParamSet(pStorage := input_pStorage; pPicParamSet := input_pPicParamSet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:188](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L188) · [h264bsd_storage.h:163](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L163)


<a id="method-capi_09fdf163378b50fa"></a>
## `h264bsdStoreSeqParamSet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |
| `pSeqParamSet` | `seqParamSet_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdStoreSeqParamSet ( storage_t * pStorage , seqParamSet_t * pSeqParamSet )
```

------------------------------------------------------------------------------

function: h264bsdStoreSeqParamSet

Функциональное описание:
Сохраните набор parameter последовательности в storage. Если активный SPS перезаписан -> проверьте, изменилось ли содержимое, и если да, установите parameter, чтобы принудительно повторно активировать наборы parameter.

Входы:
pStorage pointer на structure хранения pSeqParamSet pointer на набор parameter для сохранения

Выходы:
нет

**Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdStoreSeqParamSet(pStorage := input_pStorage; pSeqParamSet := input_pSeqParamSet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L104) · [h264bsd_storage.h:162](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L162)


<a id="method-capi_e48290d94100ed56"></a>
## `h264bsdSubMbPartMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `subMbType` | `subMbType_e` | Параметр исходного C-объявления. |

```c
subMbPartMode_e h264bsdSubMbPartMode ( subMbType_e subMbType )
```

------------------------------------------------------------------------------

function: h264bsdSubMbPartMode

Функциональное описание:
Возвращает режим подраздела макроблока.

------------------------------------------------------------------------------

**Native result:** `subMbPartMode_e`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdSubMbPartMode(subMbType := input_subMbType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_macroblock_layer.c:1424](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L1424) · [h264bsd_macroblock_layer.h:198](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L198)


<a id="method-capi_88a711d626c8030a"></a>
## `h264bsdValidParamSets`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdValidParamSets ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdValidParamSets

Функциональное описание:
Проверьте, существует ли в storage допустимая комбинация SPS/PPS .
function пробует каждый PPS в buffer и проверяет, существует ли соответствующий SPS, и вызывает CheckPps, чтобы определить, соответствует ли PPS размерам изображения SPS.

Входы:
pStorage pointer на structure хранения

Выходы:
HANTRO_OK есть хотя бы одна допустимая комбинация HANTRO_NOK действительные комбинации не найдены

------------------------------------------------------------------------------

**Native result:** `u32`.

**Форма вызова:**

```lm2
video\h264bsd\h264bsdValidParamSets(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_storage.c:843](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L843) · [h264bsd_storage.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L174)


<a id="method-capi_2dfffe7cd461e528"></a>
## `h264bsdVideoRange`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pStorage` | `storage_t *` | Параметр исходного C-объявления. |

```c
u32 h264bsdVideoRange ( storage_t * pStorage )
```

------------------------------------------------------------------------------

function: h264bsdVideoRange

Функциональное описание:
Получите значение video_full_range_flag, полученное в данных VUI.

Входы:
pStorage pointer на structure хранения

**Результат:** 1   video_full_range_flag получен и значение 1
0   в противном случае

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdVideoRange(pStorage := input_pStorage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_decoder.c:877](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L877) · [h264bsd_decoder.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L76)


<a id="method-capi_d31a2e527fceba26"></a>
## `h264bsdWriteMacroblock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `image_t *` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |

```c
void h264bsdWriteMacroblock ( image_t * image , u8 * data )
```

------------------------------------------------------------------------------

function: h264bsdWriteMacroblock

Функциональное описание:
Запишите в изображение один макроблок. Компоненты яркости и цветности будут записаны одновременно.

Входы:
pointer данных на данные макроблока, которые необходимо записать, значения 256 для яркости, за которыми следуют значения 64 для обоих компонентов цветности

Выходы:
pointer изображения на изображение, куда будет записан макроблок

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdWriteMacroblock(image := input_image; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_image.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L61) · [h264bsd_image.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L61)


<a id="method-capi_15865c2a605ca3ba"></a>
## `h264bsdWriteOutputBlocks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `image` | `image_t *` | Параметр исходного C-объявления. |
| `mbNum` | `u32` | Параметр исходного C-объявления. |
| `data` | `u8 *` | Параметр исходного C-объявления. |
| `residual` | `i32 [ ] [ 16 ]` | Параметр исходного C-объявления. |

```c
void h264bsdWriteOutputBlocks ( image_t * image , u32 mbNum , u8 * data , i32 residual [ ] [ 16 ] )
```

------------------------------------------------------------------------------

function: h264bsdWriteOutputBlocks

Функциональное описание:
Запишите в изображение один макроблок. Прогноз для макроблока и остатка даются отдельно и будут объединены при записи данных в изображение.

Входы:
pointer данных на данные прогнозирования макроблока, значения 256 для яркости, за которыми следуют значения 64 для обоих компонентов цветности. mbNum номер остаточного pointer макроблока на остаточные данные, array 16 16-element для яркости, за которыми следуют array 4 16-element для обоих компонентов цветности.

Выходы:
pointer изображения на изображение, куда будут записаны данные

**Результат:** нет

------------------------------------------------------------------------------

**Форма вызова:**

```lm2
video\h264bsd\h264bsdWriteOutputBlocks(image := input_image; mbNum := input_mbNum; data := input_data; residual := input_residual)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h264bsd_image.c:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L147) · [h264bsd_image.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L64)
