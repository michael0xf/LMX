# media:minih264 — справка по методам

Закреплённая версия исходников: `207dee34b6996cc51570ca3b92f2f98c76176749`. Лицензия: CC0-1.0.

<a id="example"></a>
## Пример на LMX · `H264E_sizeof`

В параметрах кодировщика H.264 зададим ширину 15 и высоту 16, включим `const_input_flag` и выберем один слой. Подготовим два поля для размеров памяти.

```lm2
OddFrameWidth:
    @video\minih264\const_H264E_create_param_t: options
    @int: stateSize
    @int: scratchSize
    return: int
    run:
        return: video\minih264\H264E_sizeof(options stateSize scratchSize)
```

Код 5 указывает на нечётную ширину. Размеры ещё не рассчитаны. Повторим запрос с чётной шириной до выделения памяти.

[`H264E_sizeof`](#method-capi_456860c95259f83f)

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
| `run_param` | `@const_H264E_run_param_t` | Runtime parameters. |
| `frame` | `@H264E_io_yuv_t` | Input video frame. |
| `coded_data` | `@@uchar` | [out] Pointer на coded data. |
| `sizeof_coded_data` | `@int` | [out] Размер coded data. |

**Тип результата LMX:** `int`.

```c
int H264E_encode ( H264E_persist_t * enc , H264E_scratch_t * scratch , const H264E_run_param_t * run_param , H264E_io_yuv_t * frame , unsigned char * * coded_data , int * sizeof_coded_data )
```

**Результат:** -ноль в случае успеха
-error code (H264E_STATUS_*), в случае неудачи

**Форма вызова [`H264E_encode`](../video.lm2#L2427):**

```lm2
video\minih264\H264E_encode(input_enc input_scratch input_run_param input_frame input_coded_data input_sizeof_coded_data)
```

<a id="worked-capi_dc0749b163baf200"></a>
**Пример на LMX · `H264E_encode`**

Сверим ответ `H264E_encode` с контрольным значением `expected` того же типа.

```lm2
int: observed video\minih264\H264E_encode(enc scratch run_param frame coded_data sizeof_coded_data)
int: matches observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

output buffer находится в рабочей области RAM.

</details>

**Реализация в заголовке:** [minih264e.h:11464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11464)

Источник: [minih264e.h:282](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L282) · [minih264e.h:291](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291) · [minih264e.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L296) · [minih264e.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L292) · [minih264e.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L295) · [minih264e.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L294) · [minih264e.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L293) · [minih264e.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L297)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: minih264: H264E_encode](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)


<a id="method-capi_2f2d699135e1cf63"></a>
## `H264E_init`

Инициализировать сеанс кодирования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@H264E_persist_t` | Encoder object. |
| `param` | `@const_H264E_create_param_t` | Encoder creation parameters. |

**Тип результата LMX:** `int`.

```c
int H264E_init ( H264E_persist_t * enc , const H264E_create_param_t * param )
```

**Результат:** -ноль в случае успеха
-error code (H264E_STATUS_*), в случае неудачи

**Форма вызова [`H264E_init`](../video.lm2#L2441):**

```lm2
video\minih264\H264E_init(input_enc input_param)
```

**Реализация в заголовке:** [minih264e.h:11182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11182)

Источник: [minih264e.h:270](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L270) · [minih264e.h:277](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277) · [minih264e.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L278) · [minih264e.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L279)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: minih264: H264E_init](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)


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

**Форма вызова [`H264E_set_vbv_state`](../video.lm2#L2405):**

```lm2
video\minih264\H264E_set_vbv_state(input_enc input_vbv_size_bytes input_vbv_fullness_bytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что уровень H.264 определяется размером VBV при инициализации.

</details>

**Реализация в заголовке:** [minih264e.h:11708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11708)

Источник: [minih264e.h:300](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L300) · [minih264e.h:308](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308) · [minih264e.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L309) · [minih264e.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L311) · [minih264e.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L310)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: minih264: H264E_set_vbv_state](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)


<a id="method-capi_456860c95259f83f"></a>
## `H264E_sizeof`

Возвращает требования к постоянной и рабочей memory для заданных параметров кодирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `param` | `@const_H264E_create_param_t` | Encoder creation parameters. |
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

**Форма вызова [`H264E_sizeof`](../video.lm2#L2460):**

```lm2
video\minih264\H264E_sizeof(input_param input_sizeof_persist input_sizeof_scratch)
```

**Реализация в заголовке:** [minih264e.h:11678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11678)

Источник: [minih264e.h:242](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L242) · [minih264e.h:264](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264) · [minih264e.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L265) · [minih264e.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L266) · [minih264e.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L267)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: minih264: H264E_sizeof](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)
