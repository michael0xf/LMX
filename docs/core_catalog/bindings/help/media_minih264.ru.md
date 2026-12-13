# media:minih264 — справка по методам

Закреплённая версия исходников: `207dee34b6996cc51570ca3b92f2f98c76176749`. Лицензия: CC0-1.0.

<a id="example"></a>
## Пример на LMX · `H264E_sizeof`

В параметрах кодировщика H.264 зададим ширину 15 и высоту 16, включим `const_input_flag` и выберем один слой. Подготовим два поля для размеров памяти.

```lm2
OddFrameWidth:
    const: @video\minih264\H264E_create_param_t: options
    @int: stateSize scratchSize
    return: int
    run:
        return: video\minih264\H264E_sizeof(options stateSize scratchSize)
```

Код 5 указывает на нечётную ширину. Размеры ещё не рассчитаны. Повторим запрос с чётной шириной до выделения памяти.

[`H264E_sizeof`](#method-capi_456860c95259f83f)

## Практические примеры

- [Закодировать ключевой кадр H.264](#scenario-more_systems_h264_key_frame)

## Примеры вызовов

[`H264E_encode`](#worked-capi_dc0749b163baf200)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_dc0749b163baf200"></a>
## `H264E_encode`

Кодирование одного видеокадра

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@H264E_persist_t` | Encoder object. |
| `scratch` | `@H264E_scratch_t` | Scratch memory. |
| `run_param` | `const: @H264E_run_param_t` | Runtime parameters. |
| `frame` | `@H264E_io_yuv_t` | Input video frame. |
| `coded_data` | `@@uchar` | [out] Pointer на coded data. |
| `sizeof_coded_data` | `@int` | [out] Размер coded data. |

**Тип результата LMX:** `int`.

```c
int H264E_encode ( H264E_persist_t * enc , H264E_scratch_t * scratch , const H264E_run_param_t * run_param , H264E_io_yuv_t * frame , unsigned char * * coded_data , int * sizeof_coded_data )
```

**Результат:** -ноль в случае успеха
-error code (H264E_STATUS_*), в случае неудачи

**Форма вызова [`H264E_encode`](../video.lm2#L2379):**

```lm2
video\minih264\H264E_encode(input_enc input_scratch input_run_param input_frame input_coded_data input_sizeof_coded_data)
```

<a id="worked-capi_dc0749b163baf200"></a>
**Пример на LMX · `H264E_encode`**

Сверим ответ `H264E_encode` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := video\minih264\H264E_encode(enc scratch run_param frame coded_data sizeof_coded_data)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

output buffer находится в рабочей области RAM.

</details>

**Реализация в заголовке:** [minih264e.h:11464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11464) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362)

Источник: [minih264e.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-282) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362) · [minih264e.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362) · [minih264e.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-296) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362) · [minih264e.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-292) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362) · [minih264e.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-295) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362) · [minih264e.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-294) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362) · [minih264e.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-293) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362) · [minih264e.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-297) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: minih264e.h:291 (minih264: H264E_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362)


<a id="method-capi_2f2d699135e1cf63"></a>
## `H264E_init`

Инициализировать сеанс кодирования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@H264E_persist_t` | Encoder object. |
| `param` | `const: @H264E_create_param_t` | Encoder creation parameters. |

**Тип результата LMX:** `int`.

```c
int H264E_init ( H264E_persist_t * enc , const H264E_create_param_t * param )
```

**Результат:** -ноль в случае успеха
-error code (H264E_STATUS_*), в случае неудачи

**Форма вызова [`H264E_init`](../video.lm2#L2393):**

```lm2
video\minih264\H264E_init(input_enc input_param)
```

**Реализация в заголовке:** [minih264e.h:11182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11182) · [Адаптер LMX: video.lm2:2384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384)

Источник: [minih264e.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-270) · [Адаптер LMX: video.lm2:2384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384) · [minih264e.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-277) · [Адаптер LMX: video.lm2:2384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384) · [minih264e.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-278) · [Адаптер LMX: video.lm2:2384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384) · [minih264e.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-279) · [Адаптер LMX: video.lm2:2384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: minih264e.h:277 (minih264: H264E_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-277) · [Адаптер LMX: video.lm2:2384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384)


<a id="method-capi_27a199f78f570bbc"></a>
## `H264E_set_vbv_state`

Это function "hack" для установки внутреннего состояния управления скоростью. Обратите внимание, что кодер позволяет приложению полностью игнорировать управление скоростью, поэтому эту function следует использовать только ленивым программистам, которые просто хотят изменить размер VBV, не реализуя пользовательское управление скоростью.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@H264E_persist_t` | Encoder object. |
| `vbv_size_bytes` | `int` | Новый размер VBV. |
| `vbv_fullness_bytes` | `int` | Новая заполненность VBV; −1 оставляет её прежней. |

```c
void H264E_set_vbv_state ( H264E_persist_t * enc , int vbv_size_bytes , int vbv_fullness_bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`H264E_set_vbv_state`](../video.lm2#L2357):**

```lm2
video\minih264\H264E_set_vbv_state(input_enc input_vbv_size_bytes input_vbv_fullness_bytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что уровень H.264 определяется размером VBV при инициализации.

</details>

**Реализация в заголовке:** [minih264e.h:11708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11708) · [Адаптер LMX: video.lm2:2347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347)

Источник: [minih264e.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-300) · [Адаптер LMX: video.lm2:2347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347) · [minih264e.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-308) · [Адаптер LMX: video.lm2:2347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347) · [minih264e.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-309) · [Адаптер LMX: video.lm2:2347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347) · [minih264e.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-311) · [Адаптер LMX: video.lm2:2347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347) · [minih264e.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-310) · [Адаптер LMX: video.lm2:2347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: minih264e.h:308 (minih264: H264E_set_vbv_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-308) · [Адаптер LMX: video.lm2:2347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347)


<a id="method-capi_456860c95259f83f"></a>
## `H264E_sizeof`

Возвращает требования к постоянной и рабочей memory для заданных параметров кодирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `param` | `const: @H264E_create_param_t` | Encoder creation parameters. |
| `sizeof_persist` | `@int` | [out] Размер persistent RAM. |
| `sizeof_scratch` | `@int` | [out] Размер scratch RAM. |

**Тип результата LMX:** `int`.

```c
int H264E_sizeof ( const H264E_create_param_t * param , int * sizeof_persist , int * sizeof_scratch )
```

**Результат:** -ноль в случае успеха
-error code (H264E_STATUS_*), в случае неудачи

пример:

int sizeof_persist, sizeof_scratch, error;
H264E_persist_t * enc;
H264E_scratch_t * scratch;

error = H264E_sizeof(param, &sizeof_persist, &sizeof_scratch);
if (!error)
{
enc     = malloc(sizeof_persist);
scratch = malloc(sizeof_scratch);
error = H264E_init(enc, param);
}

**Форма вызова [`H264E_sizeof`](../video.lm2#L2411):**

```lm2
video\minih264\H264E_sizeof(input_param input_sizeof_persist input_sizeof_scratch)
```

**Реализация в заголовке:** [minih264e.h:11678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11678) · [Адаптер LMX: video.lm2:2398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398)

Источник: [minih264e.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-242) · [Адаптер LMX: video.lm2:2398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398) · [minih264e.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-264) · [Адаптер LMX: video.lm2:2398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398) · [minih264e.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-265) · [Адаптер LMX: video.lm2:2398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398) · [minih264e.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-266) · [Адаптер LMX: video.lm2:2398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398) · [minih264e.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-267) · [Адаптер LMX: video.lm2:2398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: minih264e.h:264 (minih264: H264E_sizeof)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-264) · [Адаптер LMX: video.lm2:2398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398)

<a id="scenario-more_systems_h264_key_frame"></a>
**Закодировать ключевой кадр H.264**

Подадим серый кадр YUV420 размером 16 × 16. Яркость занимает полную плоскость, две цветовые плоскости имеют половинный размер по каждой оси.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/media_minih264.lm2"

MoreSystemsH264KeyFrame:
    return: int
    run:
        Minih264Native\CreateOptions: config
        Standard\memset(@config 0 sizeof(config))
        config\width := 16
        config\height := 16
        config\gop := 1
        config\const_input_flag := 1
        config\num_layers := 1
        int:
            persistentSize := 0
            scratchSize := 0
        Standard\assert(video\minih264\H264E_sizeof(@config @persistentSize @scratchSize) = Minih264Native\H264E_STATUS_SUCCESS())
        @video\minih264\H264E_persist_t: encoder := Standard\malloc(persistentSize)
        @video\minih264\H264E_scratch_t: scratch := Standard\malloc(scratchSize)
        @uchar: pixels := Standard\malloc(384)
        Standard\assert(encoder != 0 && scratch != 0 && pixels != 0)
        Standard\memset(pixels 128 384)
        Standard\assert(video\minih264\H264E_init(encoder @config) = Minih264Native\H264E_STATUS_SUCCESS())
        video\minih264\H264E_io_yuv_t: frame
        frame\yuv[0] := pixels
        frame\yuv[1] := @pixels[256]
        frame\yuv[2] := @pixels[320]
        frame\stride[0] := 16
        frame\stride[1] := 8
        frame\stride[2] := 8
        Minih264Native\RunOptions: options
        Standard\memset(@options 0 sizeof(options))
        options\frame_type := Minih264Native\H264E_FRAME_TYPE_KEY()
        options\encode_speed := Minih264Native\H264E_SPEED_FASTEST()
        options\desired_frame_bytes := 1000
        options\qp_min := 10
        options\qp_max := 20
        @uchar: encoded := 0
        int:
            size := 0
            sps := 0
            pps := 0
            idr := 0
        Standard\assert(video\minih264\H264E_encode(encoder scratch @options @frame @encoded @size) = Minih264Native\H264E_STATUS_SUCCESS())
        Standard\assert(encoded != 0 && size > 8)
        int: i := 0
        while: i + 3 < size
            if: encoded[i] = 0 && encoded[i + 1] = 0 && encoded[i + 2] = 1
                int: kind := encoded[i + 3] & 31
                sps := sps | (kind = 7)
                pps := pps | (kind = 8)
                idr := idr | (kind = 5)
            i += 1
        Standard\assert(sps && pps && idr)
        i := 0
        while: i < 384
            Standard\assert(pixels[i] = 128)
            i += 1
        Standard\free(pixels)
        Standard\free(scratch)
        Standard\free(encoder)
        Standard\puts("H.264 key frame: SPS, PPS and IDR present")
        return: 0
```

Кодировщик создаёт параметры последовательности SPS, параметры кадра PPS и ключевой кадр IDR. Исходные пиксели остаются равными 128; выходной буфер принадлежит рабочей памяти кодировщика.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_key_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_key_frame.lm3&lang=ru&ref=main#line-1)
