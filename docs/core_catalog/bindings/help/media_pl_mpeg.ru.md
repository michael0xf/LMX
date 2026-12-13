# media:pl_mpeg — справка по методам

Закреплённая версия исходников: `c871f2be022ece7ef4f64230b4fb8e1fb9eb6023`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `plm_buffer_get_remaining`

Создадим буфер MPEG поверх четырёх байтов `00 00 01 B3`. До чтения проверим, достаточно ли данных для четырёхбайтового кода начала последовательности.

```lm2
CanReadStartCode:
    @video\pl_mpeg\plm_buffer_t: buffer
    return: int
    run:
        size_t: remaining := video\pl_mpeg\plm_buffer_get_remaining(buffer)
        return: remaining >= 4
```

Все четыре байта ещё доступны. Проверка длины разрешает чтение, а сами байты определяют значение кода.

[`plm_buffer_get_remaining`](#method-capi_c159a44fbad96ea6)

## Практические примеры

- [Преобразовать плоскости яркости и цвета в RGB](#scenario-more_systems_plmpeg_yuv_rgb)

## Примеры вызовов

[`plm_get_width`](#worked-capi_8f743c3fad5bb492)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_069b75a031c88c74"></a>
## `plm_audio_create_with_buffer`

---------------------------------------------------------------------------- plm_audio public API Декодирование MPEG-1 Audio Layer II ("mp2") данных в необработанные образцы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `destroy_when_done` | `int` | Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер. † |

**Тип результата LMX:** `@plm_audio_t`.

```c
plm_audio_t * plm_audio_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

**Нативный результат:** `plm_audio_t *`.

**Форма вызова [`plm_audio_create_with_buffer`](../video.lm2#L3230):**

```lm2
video\pl_mpeg\plm_audio_create_with_buffer(input_buffer input_destroy_when_done)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создайте аудиодекодер с plm_buffer в качестве источника.

</details>

**Реализация в заголовке:** [pl_mpeg.h:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3893) · [Адаптер LMX: video.lm2:3220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3220)

Источник: [pl_mpeg.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-755) · [Адаптер LMX: video.lm2:3220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3220) · [pl_mpeg.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-762) · [Адаптер LMX: video.lm2:3220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3220)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:762 (pl_mpeg: plm_audio_create_with_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-762) · [Адаптер LMX: video.lm2:3220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3220)


<a id="method-capi_95a5e52f740a3bf3"></a>
## `plm_audio_decode`

Декодируйте и верните один "frame" аудио и увеличьте внутреннее время на (PLM_AUDIO_SAMPLES_PER_FRAME/частота выборки) секунд. Возвращенный samples_t действителен до следующего вызова plm_audio_decode() или до уничтожения аудиодекодера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `@plm_samples_t`.

```c
plm_samples_t * plm_audio_decode ( plm_audio_t * self )
```

**Нативный результат:** `plm_samples_t *`.

**Форма вызова [`plm_audio_decode`](../video.lm2#L3788):**

```lm2
video\pl_mpeg\plm_audio_decode(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3954) · [Адаптер LMX: video.lm2:3780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3780)

Источник: [pl_mpeg.h:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-803) · [Адаптер LMX: video.lm2:3780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3780) · [pl_mpeg.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-808) · [Адаптер LMX: video.lm2:3780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3780)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:808 (pl_mpeg: plm_audio_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-808) · [Адаптер LMX: video.lm2:3780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3780)


<a id="method-capi_053deaeba3faa106"></a>
## `plm_audio_destroy`

Уничтожьте аудиодекодер и освободите все данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

```c
void plm_audio_destroy ( plm_audio_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_audio_destroy`](../video.lm2#L3797):**

```lm2
video\pl_mpeg\plm_audio_destroy(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:3911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3911) · [Адаптер LMX: video.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3792)

Источник: [pl_mpeg.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-765) · [Адаптер LMX: video.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3792) · [pl_mpeg.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-767) · [Адаптер LMX: video.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3792)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:767 (pl_mpeg: plm_audio_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-767) · [Адаптер LMX: video.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3792)


<a id="method-capi_11ef164780a01045"></a>
## `plm_audio_get_samplerate`

Получите частоту дискретизации в выборках в секунду.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_audio_get_samplerate ( plm_audio_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_audio_get_samplerate`](../video.lm2#L3764):**

```lm2
video\pl_mpeg\plm_audio_get_samplerate(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:3927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3927) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)

Источник: [pl_mpeg.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-776) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758) · [pl_mpeg.h:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-778) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:778 (pl_mpeg: plm_audio_get_samplerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-778) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)


<a id="method-capi_cb99f7a37620782f"></a>
## `plm_audio_get_time`

Получите текущее внутреннее время в секундах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `double`.

```c
double plm_audio_get_time ( plm_audio_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_audio_get_time`](../video.lm2#L3754):**

```lm2
video\pl_mpeg\plm_audio_get_time(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:3933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3933) · [Адаптер LMX: video.lm2:3748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3748)

Источник: [pl_mpeg.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-781) · [Адаптер LMX: video.lm2:3748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3748) · [pl_mpeg.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-783) · [Адаптер LMX: video.lm2:3748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3748)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:783 (pl_mpeg: plm_audio_get_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-783) · [Адаптер LMX: video.lm2:3748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3748)


<a id="method-capi_a3e0510b7b0e4cde"></a>
## `plm_audio_has_ended`

Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_audio_has_ended ( plm_audio_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_audio_has_ended`](../video.lm2#L3770):**

```lm2
video\pl_mpeg\plm_audio_has_ended(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:3950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3950) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)

Источник: [pl_mpeg.h:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-798) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758) · [pl_mpeg.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-800) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:800 (pl_mpeg: plm_audio_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-800) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)


<a id="method-capi_a3277ed03bad6044"></a>
## `plm_audio_has_header`

Узнайте, был ли найден заголовок frame, и мы сможем точно сообщить о частоте дискретизации.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_audio_has_header ( plm_audio_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_audio_has_header`](../video.lm2#L3776):**

```lm2
video\pl_mpeg\plm_audio_has_header(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3918) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)

Источник: [pl_mpeg.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-770) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758) · [pl_mpeg.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-773) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:773 (pl_mpeg: plm_audio_has_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-773) · [Адаптер LMX: video.lm2:3758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3758)


<a id="method-capi_10533d82417182c9"></a>
## `plm_audio_rewind`

Перемотка внутреннего buffer. См. plm_buffer_rewind().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

```c
void plm_audio_rewind ( plm_audio_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_audio_rewind`](../video.lm2#L3803):**

```lm2
video\pl_mpeg\plm_audio_rewind(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:3943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3943) · [Адаптер LMX: video.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3792)

Источник: [pl_mpeg.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-793) · [Адаптер LMX: video.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3792) · [pl_mpeg.h:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-795) · [Адаптер LMX: video.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3792)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:795 (pl_mpeg: plm_audio_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-795) · [Адаптер LMX: video.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3792)


<a id="method-capi_0fa71fd8d5709c4d"></a>
## `plm_audio_set_time`

Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |
| `time` | `double` | Новая внутренняя временная отметка декодера в секундах. † |

```c
void plm_audio_set_time ( plm_audio_t * self , double time )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_audio_set_time`](../video.lm2#L3215):**

```lm2
video\pl_mpeg\plm_audio_set_time(input_self input_time)
```

**Реализация в заголовке:** [pl_mpeg.h:3937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3937) · [Адаптер LMX: video.lm2:3207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3207)

Источник: [pl_mpeg.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-786) · [Адаптер LMX: video.lm2:3207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3207) · [pl_mpeg.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-790) · [Адаптер LMX: video.lm2:3207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3207)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:790 (pl_mpeg: plm_audio_set_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-790) · [Адаптер LMX: video.lm2:3207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3207)


<a id="method-capi_a447e25b0efec4e4"></a>
## `plm_buffer_create_for_appending`

Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Декодированные данные *не* будут отброшены. Это можно использовать при загрузке файла по сети без необходимости регулирования загрузки. Это также позволяет осуществлять поиск по уже загруженным данным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `initial_capacity` | `size_t` | Начальная вместимость буфера в байтах до автоматического расширения. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_for_appending ( size_t initial_capacity )
```

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_for_appending`](../video.lm2#L4159):**

```lm2
video\pl_mpeg\plm_buffer_create_for_appending(input_initial_capacity)
```

**Реализация в заголовке:** [pl_mpeg.h:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1506) · [Адаптер LMX: video.lm2:4151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4151)

Источник: [pl_mpeg.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-522) · [Адаптер LMX: video.lm2:4151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4151) · [pl_mpeg.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-527) · [Адаптер LMX: video.lm2:4151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:527 (pl_mpeg: plm_buffer_create_for_appending)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-527) · [Адаптер LMX: video.lm2:4151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4151)


<a id="method-capi_1976bae8d7aa807b"></a>
## `plm_buffer_create_with_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `load_callback` | `plm_buffer_load_callback` | Обработчик, предоставляющий дополнительные закодированные байты по запросу входного буфера. † |
| `seek_callback` | `plm_buffer_seek_callback` | Обработчик перемещения пользовательского источника к заданной позиции в байтах. † |
| `tell_callback` | `plm_buffer_tell_callback` | Обработчик получения текущей позиции пользовательского источника в байтах. † |
| `length` | `size_t` | Полная длина пользовательского входного источника в байтах. † |
| `user` | `@` | Контекст приложения, передаваемый установленному обработчику без изменения. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_callbacks ( plm_buffer_load_callback load_callback , plm_buffer_seek_callback seek_callback , plm_buffer_tell_callback tell_callback , size_t length , void * user )
```

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_callbacks`](../video.lm2#L3175):**

```lm2
video\pl_mpeg\plm_buffer_create_with_callbacks(input_load_callback input_seek_callback input_tell_callback input_length input_user)
```

**Реализация в заголовке:** [pl_mpeg.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1465) · [Адаптер LMX: video.lm2:3159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3159)

Источник: [pl_mpeg.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-499) · [Адаптер LMX: video.lm2:3159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3159)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:499 (pl_mpeg: plm_buffer_create_with_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-499) · [Адаптер LMX: video.lm2:3159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3159)


<a id="method-capi_dd657ffc66c42088"></a>
## `plm_buffer_create_with_capacity`

Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Данные, которые уже были прочитаны, будут удалены.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `capacity` | `size_t` | Начальная вместимость буфера в байтах до автоматического расширения. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_capacity ( size_t capacity )
```

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_capacity`](../video.lm2#L4147):**

```lm2
video\pl_mpeg\plm_buffer_create_with_capacity(input_capacity)
```

**Реализация в заголовке:** [pl_mpeg.h:1495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1495) · [Адаптер LMX: video.lm2:4140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4140)

Источник: [pl_mpeg.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-516) · [Адаптер LMX: video.lm2:4140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4140) · [pl_mpeg.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-519) · [Адаптер LMX: video.lm2:4140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4140)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:519 (pl_mpeg: plm_buffer_create_with_capacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-519) · [Адаптер LMX: video.lm2:4140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4140)


<a id="method-capi_b246fecd1b92d4d0"></a>
## `plm_buffer_create_with_file`

Создайте instance buffer с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fh` | `@FILE` | Файловый поток C, используемый операцией. † |
| `close_when_done` | `int` | Ненулевое значение требует закрыть переданный файловый дескриптор при уничтожении владеющего объекта. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_file ( FILE * fh , int close_when_done )
```

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_file`](../video.lm2#L3189):**

```lm2
video\pl_mpeg\plm_buffer_create_with_file(input_fh input_close_when_done)
```

**Реализация в заголовке:** [pl_mpeg.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1446) · [Адаптер LMX: video.lm2:3180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3180)

Источник: [pl_mpeg.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-486) · [Адаптер LMX: video.lm2:3180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3180) · [pl_mpeg.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-489) · [Адаптер LMX: video.lm2:3180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3180)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:489 (pl_mpeg: plm_buffer_create_with_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-489) · [Адаптер LMX: video.lm2:3180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3180)


<a id="method-capi_ad3db3ce5a92323d"></a>
## `plm_buffer_create_with_filename`

Создайте instance buffer с именем файла. Возвращает NULL, если файл не удалось открыть.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_filename ( const char * filename )
```

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_filename`](../video.lm2#L3144):**

```lm2
video\pl_mpeg\plm_buffer_create_with_filename(input_filename)
```

**Реализация в заголовке:** [pl_mpeg.h:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1438) · [Адаптер LMX: video.lm2:3138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3138)

Источник: [pl_mpeg.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-480) · [Адаптер LMX: video.lm2:3138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3138) · [pl_mpeg.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-483) · [Адаптер LMX: video.lm2:3138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3138)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:483 (pl_mpeg: plm_buffer_create_with_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-483) · [Адаптер LMX: video.lm2:3138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3138)


<a id="method-capi_d6c4353762a6f289"></a>
## `plm_buffer_create_with_memory`

Создайте instance buffer с pointer на memory в качестве источника. Предполагается, что весь файл находится в memory. byte не копируются. Передайте 1 в free_when_done, чтобы позволить plmpeg вызывать free() по pointer при вызове plm_destroy().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bytes` | `@uint8_t` | Память с закодированным MPEG-потоком, сохраняемая без копирования. † |
| `length` | `size_t` | Длина закодированного входного потока в байтах. † |
| `free_when_done` | `int` | Ненулевое значение требует освободить переданную без копирования память при уничтожении владеющего объекта. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_memory ( uint8_t * bytes , size_t length , int free_when_done )
```

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_memory`](../video.lm2#L3599):**

```lm2
video\pl_mpeg\plm_buffer_create_with_memory(input_bytes input_length input_free_when_done)
```

**Реализация в заголовке:** [pl_mpeg.h:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1482) · [Адаптер LMX: video.lm2:3587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3587)

Источник: [pl_mpeg.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-508) · [Адаптер LMX: video.lm2:3587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3587) · [pl_mpeg.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-513) · [Адаптер LMX: video.lm2:3587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3587)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:513 (pl_mpeg: plm_buffer_create_with_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-513) · [Адаптер LMX: video.lm2:3587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3587)


<a id="method-capi_50787de5dbd19a09"></a>
## `plm_buffer_destroy`

Уничтожить instance buffer и освободить все данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

```c
void plm_buffer_destroy ( plm_buffer_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_buffer_destroy`](../video.lm2#L3840):**

```lm2
video\pl_mpeg\plm_buffer_destroy(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1513) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)

Источник: [pl_mpeg.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-530) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835) · [pl_mpeg.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-532) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:532 (pl_mpeg: plm_buffer_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-532) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)


<a id="method-capi_c159a44fbad96ea6"></a>
## `plm_buffer_get_remaining`

Получите количество оставшихся (пока непрочитанных) byte в buffer. Это может быть полезно для ограничения записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

**Тип результата LMX:** `size_t`.

```c
size_t plm_buffer_get_remaining ( plm_buffer_t * self )
```

**Нативный результат:** `size_t`.

**Форма вызова [`plm_buffer_get_remaining`](../video.lm2#L3824):**

```lm2
video\pl_mpeg\plm_buffer_get_remaining(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1531) · [Адаптер LMX: video.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3818)

Источник: [pl_mpeg.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-569) · [Адаптер LMX: video.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3818) · [pl_mpeg.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-572) · [Адаптер LMX: video.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3818)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:572 (pl_mpeg: plm_buffer_get_remaining)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-572) · [Адаптер LMX: video.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3818)


<a id="method-capi_01d9d42dce989a2a"></a>
## `plm_buffer_get_size`

Получите общий размер. Для файлов возвращается размер файла. Для всех остальных type он возвращает количество byte, находящихся в данный момент в buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

**Тип результата LMX:** `size_t`.

```c
size_t plm_buffer_get_size ( plm_buffer_t * self )
```

**Нативный результат:** `size_t`.

**Форма вызова [`plm_buffer_get_size`](../video.lm2#L3831):**

```lm2
video\pl_mpeg\plm_buffer_get_size(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1525) · [Адаптер LMX: video.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3818)

Источник: [pl_mpeg.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-563) · [Адаптер LMX: video.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3818) · [pl_mpeg.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-566) · [Адаптер LMX: video.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3818)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:566 (pl_mpeg: plm_buffer_get_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-566) · [Адаптер LMX: video.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3818)


<a id="method-capi_bdce68cb95f8b864"></a>
## `plm_buffer_has_ended`

Узнайте, находится ли позиция чтения buffer в конце и больше не ожидается данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_buffer_has_ended ( plm_buffer_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_buffer_has_ended`](../video.lm2#L3814):**

```lm2
video\pl_mpeg\plm_buffer_has_ended(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1652) · [Адаптер LMX: video.lm2:3808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3808)

Источник: [pl_mpeg.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-575) · [Адаптер LMX: video.lm2:3808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3808) · [pl_mpeg.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-578) · [Адаптер LMX: video.lm2:3808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3808)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:578 (pl_mpeg: plm_buffer_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-578) · [Адаптер LMX: video.lm2:3808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3808)


<a id="method-capi_7979f7ce9b96548a"></a>
## `plm_buffer_rewind`

Перемотка buffer обратно в начало. При загрузке из file handle также осуществляется переход к началу файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

```c
void plm_buffer_rewind ( plm_buffer_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_buffer_rewind`](../video.lm2#L3847):**

```lm2
video\pl_mpeg\plm_buffer_rewind(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1577) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)

Источник: [pl_mpeg.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-557) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835) · [pl_mpeg.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-560) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:560 (pl_mpeg: plm_buffer_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-560) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)


<a id="method-capi_f09a8dfede7ffa01"></a>
## `plm_buffer_set_load_callback`

Установите callback, который вызывается всякий раз, когда buffer требуется больше данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `fp` | `plm_buffer_load_callback` | Обработчик, вызываемый при необходимости дополнительных закодированных входных байтов. † |
| `user` | `@` | Контекст приложения, передаваемый установленному обработчику без изменения. † |

```c
void plm_buffer_set_load_callback ( plm_buffer_t * self , plm_buffer_load_callback fp , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_buffer_set_load_callback`](../video.lm2#L3286):**

```lm2
video\pl_mpeg\plm_buffer_set_load_callback(input_self input_fp input_user)
```

**Реализация в заголовке:** [pl_mpeg.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1572) · [Адаптер LMX: video.lm2:3277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3277)

Источник: [pl_mpeg.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-552) · [Адаптер LMX: video.lm2:3277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3277) · [pl_mpeg.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-554) · [Адаптер LMX: video.lm2:3277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3277)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:554 (pl_mpeg: plm_buffer_set_load_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-554) · [Адаптер LMX: video.lm2:3277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3277)


<a id="method-capi_2c9400114d09370b"></a>
## `plm_buffer_signal_end`

Отметьте текущую длину в byte как конец этого buffer и сообщите, что в него больше не будет записываться данных. Эту function следует вызывать сразу после последнего plm_buffer_write(). Для buffer _with_capacity это очищается с помощью plm_buffer_rewind().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

```c
void plm_buffer_signal_end ( plm_buffer_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_buffer_signal_end`](../video.lm2#L3855):**

```lm2
video\pl_mpeg\plm_buffer_signal_end(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1568) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)

Источник: [pl_mpeg.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-544) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835) · [pl_mpeg.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-549) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:549 (pl_mpeg: plm_buffer_signal_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-549) · [Адаптер LMX: video.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3835)


<a id="method-capi_a488ad56c0c1531f"></a>
## `plm_buffer_write`

Скопируйте данные в buffer. Если записываемые данные превышают доступное пространство, buffer будет realloc() с большей емкостью. Возвращает количество записанных byte. Длина всегда будет такой же, как переданная, за исключением случаев, когда был создан buffer _with_memory(), для которого _write() запрещен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `bytes` | `@uint8_t` | Закодированные байты потока для копирования во входной буфер. † |
| `length` | `size_t` | Число закодированных байтов для добавления во входной буфер. † |

**Тип результата LMX:** `size_t`.

```c
size_t plm_buffer_write ( plm_buffer_t * self , uint8_t * bytes , size_t length )
```

**Нативный результат:** `size_t`.

**Форма вызова [`plm_buffer_write`](../video.lm2#L3303):**

```lm2
video\pl_mpeg\plm_buffer_write(input_self input_bytes input_length)
```

**Реализация в заголовке:** [pl_mpeg.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1535) · [Адаптер LMX: video.lm2:3291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3291)

Источник: [pl_mpeg.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-535) · [Адаптер LMX: video.lm2:3291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3291) · [pl_mpeg.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-541) · [Адаптер LMX: video.lm2:3291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3291)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:541 (pl_mpeg: plm_buffer_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-541) · [Адаптер LMX: video.lm2:3291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3291)


<a id="method-capi_2c17d8d8fba73a68"></a>
## `plm_create_with_buffer`

Создайте instance plmpeg с plm_buffer в качестве источника. Передайте TRUE в destroy_when_done, чтобы позволить plmpeg вызывать plm_buffer_destroy() в buffer при вызове plm_destroy().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `destroy_when_done` | `int` | Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер. † |

**Тип результата LMX:** `@plm_t`.

```c
plm_t * plm_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

**Нативный результат:** `plm_t *`.

**Форма вызова [`plm_create_with_buffer`](../video.lm2#L3258):**

```lm2
video\pl_mpeg\plm_create_with_buffer(input_buffer input_destroy_when_done)
```

**Реализация в заголовке:** [pl_mpeg.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-907) · [Адаптер LMX: video.lm2:3248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3248)

Источник: [pl_mpeg.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-287) · [Адаптер LMX: video.lm2:3248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3248) · [pl_mpeg.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:3248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3248)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:291 (pl_mpeg: plm_create_with_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:3248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3248)


<a id="method-capi_4040ce82df5de804"></a>
## `plm_create_with_file`

Создайте instance plmpeg с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fh` | `@FILE` | Файловый поток C, используемый операцией. † |
| `close_when_done` | `int` | Ненулевое значение требует закрыть переданный файловый дескриптор при уничтожении владеющего объекта. † |

**Тип результата LMX:** `@plm_t`.

```c
plm_t * plm_create_with_file ( FILE * fh , int close_when_done )
```

**Нативный результат:** `plm_t *`.

**Форма вызова [`plm_create_with_file`](../video.lm2#L3202):**

```lm2
video\pl_mpeg\plm_create_with_file(input_fh input_close_when_done)
```

**Реализация в заголовке:** [pl_mpeg.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-895) · [Адаптер LMX: video.lm2:3193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3193)

Источник: [pl_mpeg.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-271) · [Адаптер LMX: video.lm2:3193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3193) · [pl_mpeg.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-274) · [Адаптер LMX: video.lm2:3193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3193)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:274 (pl_mpeg: plm_create_with_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-274) · [Адаптер LMX: video.lm2:3193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3193)


<a id="method-capi_182ac8f25fea5e32"></a>
## `plm_create_with_filename`

Создайте instance plmpeg с именем файла. Возвращает NULL, если файл не удалось открыть.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@plm_t`.

```c
plm_t * plm_create_with_filename ( const char * filename )
```

**Нативный результат:** `plm_t *`.

**Форма вызова [`plm_create_with_filename`](../video.lm2#L3154):**

```lm2
video\pl_mpeg\plm_create_with_filename(input_filename)
```

**Реализация в заголовке:** [pl_mpeg.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-887) · [Адаптер LMX: video.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3148)

Источник: [pl_mpeg.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-265) · [Адаптер LMX: video.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3148) · [pl_mpeg.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-268) · [Адаптер LMX: video.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3148)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:268 (pl_mpeg: plm_create_with_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-268) · [Адаптер LMX: video.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3148)


<a id="method-capi_f42e08836ef9cf52"></a>
## `plm_create_with_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bytes` | `@uint8_t` | Память с закодированным MPEG-потоком, сохраняемая без копирования. † |
| `length` | `size_t` | Длина закодированного входного потока в байтах. † |
| `free_when_done` | `int` | Ненулевое значение требует освободить переданную без копирования память при уничтожении владеющего объекта. † |

**Тип результата LMX:** `@plm_t`.

```c
plm_t * plm_create_with_memory ( uint8_t * bytes , size_t length , int free_when_done )
```

**Нативный результат:** `plm_t *`.

**Форма вызова [`plm_create_with_memory`](../video.lm2#L3613):**

```lm2
video\pl_mpeg\plm_create_with_memory(input_bytes input_length input_free_when_done)
```

**Реализация в заголовке:** [pl_mpeg.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-902) · [Адаптер LMX: video.lm2:3603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3603)

Источник: [pl_mpeg.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-284) · [Адаптер LMX: video.lm2:3603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3603)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:284 (pl_mpeg: plm_create_with_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-284) · [Адаптер LMX: video.lm2:3603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3603)


<a id="method-capi_aa7d79717a64849e"></a>
## `plm_decode`

Переведите внутренний таймер на несколько секунд и декодируйте видео/аудио до этого времени. Это вызовет video_decode_callback и audio_decode_callback любое количество раз. Пропуск frame не реализован, т.е. будет декодировано все до текущего момента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `seconds` | `double` | Приращение времени воспроизведения в секундах, до которого декодируются звук и видео. † |

```c
void plm_decode ( plm_t * self , double seconds )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_decode`](../video.lm2#L3439):**

```lm2
video\pl_mpeg\plm_decode(input_self input_seconds)
```

**Реализация в заголовке:** [pl_mpeg.h:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1132) · [Адаптер LMX: video.lm2:3430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3430)

Источник: [pl_mpeg.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-417) · [Адаптер LMX: video.lm2:3430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3430) · [pl_mpeg.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-422) · [Адаптер LMX: video.lm2:3430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3430)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:422 (pl_mpeg: plm_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-422) · [Адаптер LMX: video.lm2:3430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3430)


<a id="method-capi_1c6c3518f9407bc7"></a>
## `plm_decode_audio`

Декодируйте и возвращайте один аудиокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только аудио, вам следует отключить видео с помощью plm_set_video_enabled(). Возвращенный plm_samples_t действителен до следующего вызова plm_decode_audio() или до вызова plm_destroy().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `@plm_samples_t`.

```c
plm_samples_t * plm_decode_audio ( plm_t * self )
```

**Нативный результат:** `plm_samples_t *`.

**Форма вызова [`plm_decode_audio`](../video.lm2#L4045):**

```lm2
video\pl_mpeg\plm_decode_audio(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1210) · [Адаптер LMX: video.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4037)

Источник: [pl_mpeg.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-434) · [Адаптер LMX: video.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4037) · [pl_mpeg.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-440) · [Адаптер LMX: video.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4037)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:440 (pl_mpeg: plm_decode_audio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-440) · [Адаптер LMX: video.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4037)


<a id="method-capi_f4c6954f369e424b"></a>
## `plm_decode_video`

Декодируйте и возвращайте один видеокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только видео, вам следует отключить звук с помощью plm_set_audio_enabled(). Возвращенный plm_frame_t действителен до следующего вызова plm_decode_video() или до вызова plm_destroy().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `@plm_frame_t`.

```c
plm_frame_t * plm_decode_video ( plm_t * self )
```

**Нативный результат:** `plm_frame_t *`.

**Форма вызова [`plm_decode_video`](../video.lm2#L4033):**

```lm2
video\pl_mpeg\plm_decode_video(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1191) · [Адаптер LMX: video.lm2:4025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4025)

Источник: [pl_mpeg.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-425) · [Адаптер LMX: video.lm2:4025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4025) · [pl_mpeg.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-431) · [Адаптер LMX: video.lm2:4025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4025)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:431 (pl_mpeg: plm_decode_video)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-431) · [Адаптер LMX: video.lm2:4025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4025)


<a id="method-capi_f5a8a67966f42592"></a>
## `plm_demux_create`

Создайте демультиплексор с plm_buffer в качестве источника. При этом также будет предпринята попытка прочитать заголовки пакета и системы из buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `destroy_when_done` | `int` | Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер. † |

**Тип результата LMX:** `@plm_demux_t`.

```c
plm_demux_t * plm_demux_create ( plm_buffer_t * buffer , int destroy_when_done )
```

**Нативный результат:** `plm_demux_t *`.

**Форма вызова [`plm_demux_create`](../video.lm2#L3244):**

```lm2
video\pl_mpeg\plm_demux_create(input_buffer input_destroy_when_done)
```

**Реализация в заголовке:** [pl_mpeg.h:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1817) · [Адаптер LMX: video.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3234)

Источник: [pl_mpeg.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-597) · [Адаптер LMX: video.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3234) · [pl_mpeg.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-600) · [Адаптер LMX: video.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3234)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:600 (pl_mpeg: plm_demux_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-600) · [Адаптер LMX: video.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3234)


<a id="method-capi_220995e7c0276685"></a>
## `plm_demux_decode`

Декодируйте и верните следующий packet. Возвращенный packet_t действителен до следующего вызова plm_demux_decode() или до уничтожения демультиплексора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `@plm_packet_t`.

```c
plm_packet_t * plm_demux_decode ( plm_demux_t * self )
```

**Нативный результат:** `plm_packet_t *`.

**Форма вызова [`plm_demux_decode`](../video.lm2#L3903):**

```lm2
video\pl_mpeg\plm_demux_decode(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2175) · [Адаптер LMX: video.lm2:3895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3895)

Источник: [pl_mpeg.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-664) · [Адаптер LMX: video.lm2:3895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3895) · [pl_mpeg.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-667) · [Адаптер LMX: video.lm2:3895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3895)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:667 (pl_mpeg: plm_demux_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-667) · [Адаптер LMX: video.lm2:3895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3895)


<a id="method-capi_d008ad1c504102dc"></a>
## `plm_demux_destroy`

Уничтожьте демультиплексор и освободите все данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

```c
void plm_demux_destroy ( plm_demux_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_demux_destroy`](../video.lm2#L3913):**

```lm2
video\pl_mpeg\plm_demux_destroy(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1832) · [Адаптер LMX: video.lm2:3907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3907)

Источник: [pl_mpeg.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-603) · [Адаптер LMX: video.lm2:3907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3907) · [pl_mpeg.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-605) · [Адаптер LMX: video.lm2:3907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3907)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:605 (pl_mpeg: plm_demux_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-605) · [Адаптер LMX: video.lm2:3907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3907)


<a id="method-capi_31e779aa19ca91b9"></a>
## `plm_demux_get_duration`

Получите продолжительность для указанного type packet, то есть интервал между первым PTS и последним PTS в источнике данных. Это имеет смысл только в том случае, если базовым источником данных является файл или фиксированная memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |
| `type` | `int` | Идентификатор потока MPEG-пакетов, выбирающий требуемый аудиопоток либо видеопоток. † |

**Тип результата LMX:** `double`.

```c
double plm_demux_get_duration ( plm_demux_t * self , int type )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_demux_get_duration`](../video.lm2#L3340):**

```lm2
video\pl_mpeg\plm_demux_get_duration(input_self input_type)
```

**Реализация в заголовке:** [pl_mpeg.h:1987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1987) · [Адаптер LMX: video.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3330)

Источник: [pl_mpeg.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-657) · [Адаптер LMX: video.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3330) · [pl_mpeg.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-661) · [Адаптер LMX: video.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3330)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:661 (pl_mpeg: plm_demux_get_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-661) · [Адаптер LMX: video.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3330)


<a id="method-capi_7c60ca4ad735e4e9"></a>
## `plm_demux_get_num_audio_streams`

Возвращает количество audio stream, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_get_num_audio_streams ( plm_demux_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_get_num_audio_streams`](../video.lm2#L3868):**

```lm2
video\pl_mpeg\plm_demux_get_num_audio_streams(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1938) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)

Источник: [pl_mpeg.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-626) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860) · [pl_mpeg.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-629) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:629 (pl_mpeg: plm_demux_get_num_audio_streams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-629) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)


<a id="method-capi_1a5a933363b88348"></a>
## `plm_demux_get_num_video_streams`

Возвращает количество видеопотоков, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_get_num_video_streams ( plm_demux_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_get_num_video_streams`](../video.lm2#L3876):**

```lm2
video\pl_mpeg\plm_demux_get_num_video_streams(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1932) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)

Источник: [pl_mpeg.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-620) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860) · [pl_mpeg.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-623) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:623 (pl_mpeg: plm_demux_get_num_video_streams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-623) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)


<a id="method-capi_0daf4d70df4f7909"></a>
## `plm_demux_get_start_time`

Получите PTS первого packet этого type. Возвращает PLM_PACKET_INVALID_TS, если packet этого type не найден.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |
| `type` | `int` | Идентификатор потока MPEG-пакетов, выбирающий требуемый аудиопоток либо видеопоток. † |

**Тип результата LMX:** `double`.

```c
double plm_demux_get_start_time ( plm_demux_t * self , int type )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_demux_get_start_time`](../video.lm2#L3349):**

```lm2
video\pl_mpeg\plm_demux_get_start_time(input_self input_type)
```

**Реализация в заголовке:** [pl_mpeg.h:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1962) · [Адаптер LMX: video.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3330)

Источник: [pl_mpeg.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-651) · [Адаптер LMX: video.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3330) · [pl_mpeg.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-654) · [Адаптер LMX: video.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3330)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:654 (pl_mpeg: plm_demux_get_start_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-654) · [Адаптер LMX: video.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3330)


<a id="method-capi_9c16ce7d8175f533"></a>
## `plm_demux_has_ended`

Узнайте, закончился ли файл. Это будет очищено при поиске или перемотке назад.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_has_ended ( plm_demux_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_has_ended`](../video.lm2#L3883):**

```lm2
video\pl_mpeg\plm_demux_has_ended(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1951) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)

Источник: [pl_mpeg.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-637) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860) · [pl_mpeg.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-639) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:639 (pl_mpeg: plm_demux_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-639) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)


<a id="method-capi_0532dca61ee4c304"></a>
## `plm_demux_has_headers`

Возвращает TRUE/FALSE , были ли найдены заголовки пакета и системы. Будет предпринята попытка прочитать заголовки, если их еще нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_has_headers ( plm_demux_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_has_headers`](../video.lm2#L3891):**

```lm2
video\pl_mpeg\plm_demux_has_headers(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1839) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)

Источник: [pl_mpeg.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-608) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860) · [pl_mpeg.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-611) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:611 (pl_mpeg: plm_demux_has_headers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-611) · [Адаптер LMX: video.lm2:3860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3860)


<a id="method-capi_967b052762243906"></a>
## `plm_demux_probe`

Проверьте файл на предмет фактического количества видео/audio stream. Подробности смотрите в plm_probe().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |
| `probesize` | `size_t` | Максимальное число закодированных байтов для просмотра при обнаружении аудио- и видеопотоков. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_probe ( plm_demux_t * self , size_t probesize )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_probe`](../video.lm2#L3363):**

```lm2
video\pl_mpeg\plm_demux_probe(input_self input_probesize)
```

**Реализация в заголовке:** [pl_mpeg.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1899) · [Адаптер LMX: video.lm2:3354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3354)

Источник: [pl_mpeg.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-614) · [Адаптер LMX: video.lm2:3354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3354) · [pl_mpeg.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-617) · [Адаптер LMX: video.lm2:3354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3354)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:617 (pl_mpeg: plm_demux_probe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-617) · [Адаптер LMX: video.lm2:3354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3354)


<a id="method-capi_0aa69290c982a0b9"></a>
## `plm_demux_rewind`

Перемотка внутреннего buffer. См. plm_buffer_rewind().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

```c
void plm_demux_rewind ( plm_demux_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_demux_rewind`](../video.lm2#L3920):**

```lm2
video\pl_mpeg\plm_demux_rewind(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1944) · [Адаптер LMX: video.lm2:3907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3907)

Источник: [pl_mpeg.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-632) · [Адаптер LMX: video.lm2:3907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3907) · [pl_mpeg.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-634) · [Адаптер LMX: video.lm2:3907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3907)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:634 (pl_mpeg: plm_demux_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-634) · [Адаптер LMX: video.lm2:3907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3907)


<a id="method-capi_90e1f437cf511582"></a>
## `plm_demux_seek`

Найдите packet указанного type с номером PTS незадолго до указанного времени. Если force_intra — это TRUE, будут учитываться только packet, содержащие внутренний frame — это имеет смысл только в том случае, если type PLM_DEMUX_PACKET_VIDEO_1. Обратите внимание, что указанное время считается основанным на 0, независимо от первого PTS в источнике данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |
| `time` | `double` | Требуемое время воспроизведения в секундах относительно начала потока. † |
| `type` | `int` | Идентификатор потока MPEG-пакетов, выбирающий требуемый аудиопоток либо видеопоток. † |
| `force_intra` | `int` | Ненулевое значение ограничивает поиск видеопакетами с независимо декодируемым внутрикадровым изображением. † |

**Тип результата LMX:** `@plm_packet_t`.

```c
plm_packet_t * plm_demux_seek ( plm_demux_t * self , double time , int type , int force_intra )
```

**Нативный результат:** `plm_packet_t *`.

**Форма вызова [`plm_demux_seek`](../video.lm2#L3325):**

```lm2
video\pl_mpeg\plm_demux_seek(input_self input_time input_type input_force_intra)
```

**Реализация в заголовке:** [pl_mpeg.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2032) · [Адаптер LMX: video.lm2:3308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3308)

Источник: [pl_mpeg.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-642) · [Адаптер LMX: video.lm2:3308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3308) · [pl_mpeg.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-648) · [Адаптер LMX: video.lm2:3308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3308)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:648 (pl_mpeg: plm_demux_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-648) · [Адаптер LMX: video.lm2:3308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3308)


<a id="method-capi_6922b3d0e9e7665f"></a>
## `plm_destroy`

Уничтожьте instance plmpeg и освободите все данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

```c
void plm_destroy ( plm_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_destroy`](../video.lm2#L4054):**

```lm2
video\pl_mpeg\plm_destroy(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-954) · [Адаптер LMX: video.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4049)

Источник: [pl_mpeg.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-294) · [Адаптер LMX: video.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4049) · [pl_mpeg.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-296) · [Адаптер LMX: video.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4049)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:296 (pl_mpeg: plm_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-296) · [Адаптер LMX: video.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4049)


<a id="method-capi_b1002f651a6d421f"></a>
## `plm_frame_to_abgr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@plm_frame_t` | Декодированный видеокадр с размерами и отдельными плоскостями отсчётов Y, Cr и Cb. † |
| `dest` | `@uint8_t` | Буфер для чередующихся цветовых компонентов в порядке каналов, указанном в имени преобразования. † |
| `stride` | `int` | Расстояние в байтах между началами последовательных строк выходного изображения. † |

```c
void plm_frame_to_abgr ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_frame_to_abgr`](../video.lm2#L3376):**

```lm2
video\pl_mpeg\plm_frame_to_abgr(input_frame input_dest input_stride)
```

**Реализация в заголовке:** [pl_mpeg.h:3646 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3646) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

Источник: [pl_mpeg.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-752) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:752 (pl_mpeg: plm_frame_to_abgr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-752) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)


<a id="method-capi_2855ef61a6a164ea"></a>
## `plm_frame_to_argb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@plm_frame_t` | Декодированный видеокадр с размерами и отдельными плоскостями отсчётов Y, Cr и Cb. † |
| `dest` | `@uint8_t` | Буфер для чередующихся цветовых компонентов в порядке каналов, указанном в имени преобразования. † |
| `stride` | `int` | Расстояние в байтах между началами последовательных строк выходного изображения. † |

```c
void plm_frame_to_argb ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_frame_to_argb`](../video.lm2#L3383):**

```lm2
video\pl_mpeg\plm_frame_to_argb(input_frame input_dest input_stride)
```

**Реализация в заголовке:** [pl_mpeg.h:3645 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3645) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

Источник: [pl_mpeg.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-751) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:751 (pl_mpeg: plm_frame_to_argb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-751) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)


<a id="method-capi_69a55a427504b5d9"></a>
## `plm_frame_to_bgr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@plm_frame_t` | Декодированный видеокадр с размерами и отдельными плоскостями отсчётов Y, Cr и Cb. † |
| `dest` | `@uint8_t` | Буфер для чередующихся цветовых компонентов в порядке каналов, указанном в имени преобразования. † |
| `stride` | `int` | Расстояние в байтах между началами последовательных строк выходного изображения. † |

```c
void plm_frame_to_bgr ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_frame_to_bgr`](../video.lm2#L3390):**

```lm2
video\pl_mpeg\plm_frame_to_bgr(input_frame input_dest input_stride)
```

**Реализация в заголовке:** [pl_mpeg.h:3642 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3642) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

Источник: [pl_mpeg.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-748) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:748 (pl_mpeg: plm_frame_to_bgr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-748) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)


<a id="method-capi_5008a17da6722f8b"></a>
## `plm_frame_to_bgra`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@plm_frame_t` | Декодированный видеокадр с размерами и отдельными плоскостями отсчётов Y, Cr и Cb. † |
| `dest` | `@uint8_t` | Буфер для чередующихся цветовых компонентов в порядке каналов, указанном в имени преобразования. † |
| `stride` | `int` | Расстояние в байтах между началами последовательных строк выходного изображения. † |

```c
void plm_frame_to_bgra ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_frame_to_bgra`](../video.lm2#L3397):**

```lm2
video\pl_mpeg\plm_frame_to_bgra(input_frame input_dest input_stride)
```

**Реализация в заголовке:** [pl_mpeg.h:3644 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3644) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

Источник: [pl_mpeg.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-750) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:750 (pl_mpeg: plm_frame_to_bgra)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-750) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)


<a id="method-capi_28c98a79871b5fe4"></a>
## `plm_frame_to_rgb`

Преобразуйте данные YCrCb frame в чередующиеся данные RGB. stride определяет ширину buffer назначения в byte. Т.е. количество byte от одной строки к другой. stride должен быть не менее (frame->width * bytes_per_pixel). buffer, на который указывает *dest, должен иметь размер не менее (stride * frame->высота). Обратите внимание, что альфа-компонент buffer назначения всегда остается нетронутым.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@plm_frame_t` | Декодированный видеокадр с размерами и отдельными плоскостями отсчётов Y, Cr и Cb. † |
| `dest` | `@uint8_t` | Буфер для чередующихся цветовых компонентов в порядке каналов, указанном в имени преобразования. † |
| `stride` | `int` | Расстояние в байтах между началами последовательных строк выходного изображения. † |

```c
void plm_frame_to_rgb ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_frame_to_rgb`](../video.lm2#L3408):**

```lm2
video\pl_mpeg\plm_frame_to_rgb(input_frame input_dest input_stride)
```

**Реализация в заголовке:** [pl_mpeg.h:3641 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3641) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

Источник: [pl_mpeg.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-740) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368) · [pl_mpeg.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-747) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:747 (pl_mpeg: plm_frame_to_rgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-747) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

<a id="scenario-more_systems_plmpeg_yuv_rgb"></a>
**Преобразовать плоскости яркости и цвета в RGB**

Кадр YCbCr хранит яркость отдельно от цветовых разностей. Создадим четыре серых пикселя: две крайние яркости 16 и 235, цветовые компоненты по 128.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"

MoreSystemsPlmpegYuvRgb:
    return: int
    run:
        []uchar: luma := [16 235 16 235]
        []uchar: cb := [128]
        []uchar: cr := [128]
        [12]uchar: rgb
        video\pl_mpeg\plm_frame_t: frame
        Standard\memset(@frame 0 sizeof(frame))
        frame\width := 2
        frame\height := 2
        frame\y\width := 2
        frame\y\height := 2
        frame\y\data := @luma[0]
        frame\cb\width := 1
        frame\cb\height := 1
        frame\cb\data := @cb[0]
        frame\cr\width := 1
        frame\cr\height := 1
        frame\cr\data := @cr[0]
        video\pl_mpeg\plm_frame_to_rgb(@frame @rgb[0] 6)
        int: i := 0
        while: i < 4
            int: expected := 0
            if: i % 2 != 0
                expected := 254
            int: channel := 0
            while: channel < 3
                Standard\assert(rgb[3 * i + channel] = expected)
                channel += 1
            i += 1
        Standard\puts("YCbCr -> RGB: black 0, white 254")
        return: 0
```

Преобразование даёт чёрные пиксели (0, 0, 0) и белые (254, 254, 254). Значение 254 возникает при целочисленном округлении преобразования.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_1da46370362eaf4c"></a>
## `plm_frame_to_rgba`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@plm_frame_t` | Декодированный видеокадр с размерами и отдельными плоскостями отсчётов Y, Cr и Cb. † |
| `dest` | `@uint8_t` | Буфер для чередующихся цветовых компонентов в порядке каналов, указанном в имени преобразования. † |
| `stride` | `int` | Расстояние в байтах между началами последовательных строк выходного изображения. † |

```c
void plm_frame_to_rgba ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_frame_to_rgba`](../video.lm2#L3415):**

```lm2
video\pl_mpeg\plm_frame_to_rgba(input_frame input_dest input_stride)
```

**Реализация в заголовке:** [pl_mpeg.h:3643 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3643) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

Источник: [pl_mpeg.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-749) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:749 (pl_mpeg: plm_frame_to_rgba)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-749) · [Адаптер LMX: video.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3368)


<a id="method-capi_86e01681d18ff23f"></a>
## `plm_get_audio_enabled`

Получите или установите, включено ли декодирование звука. По умолчанию TRUE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_audio_enabled ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_get_audio_enabled`](../video.lm2#L3966):**

```lm2
video\pl_mpeg\plm_get_audio_enabled(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-966) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-346) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-348) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:348 (pl_mpeg: plm_get_audio_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-348) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_d1cacc8d060b0758"></a>
## `plm_get_audio_lead_time`

Получите или установите время ожидания звука в секундах — время, в течение которого аудиосэмплы декодируются раньше (или позже) времени декодирования видео. Обычно это значение должно быть установлено на продолжительность buffer аудио API, который вы используете для вывода. Например. для SDL2: (SDL_AudioSpec. семплы/частота сэмплирования)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_audio_lead_time ( plm_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_get_audio_lead_time`](../video.lm2#L3933):**

```lm2
video\pl_mpeg\plm_get_audio_lead_time(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1080) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

Источник: [pl_mpeg.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-367) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925) · [pl_mpeg.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-372) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:372 (pl_mpeg: plm_get_audio_lead_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-372) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)


<a id="method-capi_aee552ab05c45083"></a>
## `plm_get_duration`

Получите продолжительность видео основного источника в секундах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_duration ( plm_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_get_duration`](../video.lm2#L3939):**

```lm2
video\pl_mpeg\plm_get_duration(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1092) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

Источник: [pl_mpeg.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-381) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925) · [pl_mpeg.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-383) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:383 (pl_mpeg: plm_get_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-383) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)


<a id="method-capi_e102b3d5fc5245b0"></a>
## `plm_get_framerate`

Получите частоту frame видеопотока в frame в секунду.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_framerate ( plm_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_get_framerate`](../video.lm2#L3945):**

```lm2
video\pl_mpeg\plm_get_framerate(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1058) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

Источник: [pl_mpeg.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-341) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925) · [pl_mpeg.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-343) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:343 (pl_mpeg: plm_get_framerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-343) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)


<a id="method-capi_28bb0608cd62b4c5"></a>
## `plm_get_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_height ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_get_height`](../video.lm2#L3971):**

```lm2
video\pl_mpeg\plm_get_height(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1052) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-337) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:337 (pl_mpeg: plm_get_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-337) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_86da7d4d60042602"></a>
## `plm_get_loop`

Получить или установить цикл. По умолчанию FALSE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_loop ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_get_loop`](../video.lm2#L3977):**

```lm2
video\pl_mpeg\plm_get_loop(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1110) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-391) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-393) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:393 (pl_mpeg: plm_get_loop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-393) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_860b1a429f673c19"></a>
## `plm_get_num_audio_streams`

Получите количество audio stream (0--4)  указано в шапке системы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_num_audio_streams ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_get_num_audio_streams`](../video.lm2#L3983):**

```lm2
video\pl_mpeg\plm_get_num_audio_streams(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1070) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-352) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-354) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:354 (pl_mpeg: plm_get_num_audio_streams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-354) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_ffb63fc99d8ef8fa"></a>
## `plm_get_num_video_streams`

Получите количество видеопотоков (0--1)  указано в шапке системы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_num_video_streams ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_get_num_video_streams`](../video.lm2#L3989):**

```lm2
video\pl_mpeg\plm_get_num_video_streams(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1042) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-329) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-331) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:331 (pl_mpeg: plm_get_num_video_streams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-331) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_90f78347d7f64958"></a>
## `plm_get_pixel_aspect_ratio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_pixel_aspect_ratio ( plm_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_get_pixel_aspect_ratio`](../video.lm2#L3950):**

```lm2
video\pl_mpeg\plm_get_pixel_aspect_ratio(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1064) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

Источник: [pl_mpeg.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-338) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:338 (pl_mpeg: plm_get_pixel_aspect_ratio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-338) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)


<a id="method-capi_785bb36ad875df54"></a>
## `plm_get_samplerate`

Получите частоту дискретизации audio stream в сэмплах в секунду.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_samplerate ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_get_samplerate`](../video.lm2#L3995):**

```lm2
video\pl_mpeg\plm_get_samplerate(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1074) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-362) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-364) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:364 (pl_mpeg: plm_get_samplerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-364) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_872744fe18a24380"></a>
## `plm_get_time`

Получите текущее внутреннее время в секундах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_time ( plm_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_get_time`](../video.lm2#L3956):**

```lm2
video\pl_mpeg\plm_get_time(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1088) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

Источник: [pl_mpeg.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-376) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925) · [pl_mpeg.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-378) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:378 (pl_mpeg: plm_get_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-378) · [Адаптер LMX: video.lm2:3925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3925)


<a id="method-capi_f52200e7db50ceb2"></a>
## `plm_get_video_enabled`

Получите или установите, включено ли декодирование видео. По умолчанию TRUE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_video_enabled ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_get_video_enabled`](../video.lm2#L4001):**

```lm2
video\pl_mpeg\plm_get_video_enabled(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1025) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-323) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-325) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:325 (pl_mpeg: plm_get_video_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-325) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_8f743c3fad5bb492"></a>
## `plm_get_width`

Получите ширину/высоту отображения видеопотока.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_width ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_get_width`](../video.lm2#L4007):**

```lm2
video\pl_mpeg\plm_get_width(input_self)
```

<a id="worked-capi_8f743c3fad5bb492"></a>
**Пример на LMX · `plm_get_width`**

Сравним результат `plm_get_width` с порогом 16, включая саму границу.

```lm2
int: measured := video\pl_mpeg\plm_get_width(self)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [pl_mpeg.h:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1046) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-334) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-336) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:336 (pl_mpeg: plm_get_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-336) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_e77be6bab6615cb1"></a>
## `plm_has_ended`

Узнайте, закончился ли файл. Если цикл включен, он всегда будет возвращать FALSE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_has_ended ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_has_ended`](../video.lm2#L4013):**

```lm2
video\pl_mpeg\plm_has_ended(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1118) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-397) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-400) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:400 (pl_mpeg: plm_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-400) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_c1b3a46a4f36eec3"></a>
## `plm_has_headers`

Узнайте, есть ли у нас заголовки для всех доступных stream, и мы можем сообщить количество видео/audio stream, размеры видео, частоту кадров и частоту дискретизации звука. Это возвращает FALSE, если файл не является файлом MPEG-PS  или — если файл не используется в качестве источника — когда доступно недостаточно данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_has_headers ( plm_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_has_headers`](../video.lm2#L4021):**

```lm2
video\pl_mpeg\plm_has_headers(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-970) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

Источник: [pl_mpeg.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-299) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960) · [pl_mpeg.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-305) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:305 (pl_mpeg: plm_has_headers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-305) · [Адаптер LMX: video.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3960)


<a id="method-capi_7bc68a7c90d49306"></a>
## `plm_probe`

Проверьте данные MPEG-PS , чтобы найти фактическое количество видео- и audio stream в buffer. Для некоторых файлов (например, VideoCD) это может быть более точным, чем просто чтение количества stream из заголовков. Это следует использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `probesize` | `size_t` | Максимальное число закодированных байтов для просмотра при обнаружении аудио- и видеопотоков. † |

**Тип результата LMX:** `int`.

```c
int plm_probe ( plm_t * self , size_t probesize )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_probe`](../video.lm2#L3556):**

```lm2
video\pl_mpeg\plm_probe(input_self input_probesize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Проверьте данные MPEG-PS , чтобы найти фактическое количество видео- и audio stream в buffer. Для некоторых файлов (например, VideoCD) это может быть более точным, чем просто чтение количества stream из заголовков. Это следует использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending.

При использовании с buffer динамической memory декодирование размера зонда будет пропущено! Необходимый размер зонда зависит от файлов, которые вы собираетесь читать. Обычно нескольких сотен KB должно быть достаточно, чтобы найти все stream.

После этого используйте plm_get_num_{audio|video}_streams(), чтобы получить количество stream в файле. Возвращает TRUE, если в пределах размера зонда обнаружены какие-либо stream.

</details>

**Реализация в заголовке:** [pl_mpeg.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-989) · [Адаптер LMX: video.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3545)

Источник: [pl_mpeg.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-308) · [Адаптер LMX: video.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3545) · [pl_mpeg.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-320) · [Адаптер LMX: video.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3545)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:320 (pl_mpeg: plm_probe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-320) · [Адаптер LMX: video.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3545)


<a id="method-capi_f1c5281c45eeb337"></a>
## `plm_rewind`

Перемотать все buffer обратно в начало.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

```c
void plm_rewind ( plm_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_rewind`](../video.lm2#L4060):**

```lm2
video\pl_mpeg\plm_rewind(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1096) · [Адаптер LMX: video.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4049)

Источник: [pl_mpeg.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-386) · [Адаптер LMX: video.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4049) · [pl_mpeg.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-388) · [Адаптер LMX: video.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4049)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:388 (pl_mpeg: plm_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-388) · [Адаптер LMX: video.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4049)


<a id="method-capi_f2ba0036b618aae1"></a>
## `plm_seek`

Ищите указанное время, зажатое между 0 -- длительность. Это можно использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. Если seek_exact равен TRUE, будет выполнен поиск точного времени, в противном случае будет выполнен поиск последнего внутреннего frame непосредственно перед желаемым временем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `time` | `double` | Требуемое время воспроизведения в секундах относительно начала потока. † |
| `seek_exact` | `int` | Ненулевое значение декодирует до точного времени, а ноль выбирает предшествующий внутрикадровый кадр. † |

**Тип результата LMX:** `int`.

```c
int plm_seek ( plm_t * self , double time , int seek_exact )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_seek`](../video.lm2#L3457):**

```lm2
video\pl_mpeg\plm_seek(input_self input_time input_seek_exact)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ищите указанное время, зажатое между 0 -- длительность. Это можно использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. Если seek_exact равен TRUE, будет выполнен поиск точного времени, в противном случае будет выполнен поиск последнего внутреннего frame непосредственно перед желаемым временем.

Точный поиск может быть медленным, поскольку все frame до искомого должны быть декодированы поверх предыдущего внутреннего frame. Если поиск увенчается успехом, эта function вызовет video_decode_callback ровно один раз с целевым frame. Если звук включен, он также будет вызывать audio_decode_callback любое количество раз, пока audio_lead_time не будет удовлетворен.

Возвращает TRUE, если поиск удался, или FALSE, если frame не найден.

</details>

**Реализация в заголовке:** [pl_mpeg.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1330) · [Адаптер LMX: video.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3444)

Источник: [pl_mpeg.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-443) · [Адаптер LMX: video.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3444) · [pl_mpeg.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-456) · [Адаптер LMX: video.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3444)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:456 (pl_mpeg: plm_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-456) · [Адаптер LMX: video.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3444)


<a id="method-capi_14d9f1531c40c96c"></a>
## `plm_seek_frame`

Аналогично plm_seek(), но не вызывает video_decode_callback, audio_decode_callback  и не предпринимает никаких попыток синхронизации звука. Возвращает найденный frame или NULL, если frame не найден.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `time` | `double` | Требуемое время воспроизведения в секундах относительно начала потока. † |
| `seek_exact` | `int` | Ненулевое значение декодирует до точного времени, а ноль выбирает предшествующий внутрикадровый кадр. † |

**Тип результата LMX:** `@plm_frame_t`.

```c
plm_frame_t * plm_seek_frame ( plm_t * self , double time , int seek_exact )
```

**Нативный результат:** `plm_frame_t *`.

**Форма вызова [`plm_seek_frame`](../video.lm2#L3472):**

```lm2
video\pl_mpeg\plm_seek_frame(input_self input_time input_seek_exact)
```

**Реализация в заголовке:** [pl_mpeg.h:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1275) · [Адаптер LMX: video.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3461)

Источник: [pl_mpeg.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-459) · [Адаптер LMX: video.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3461) · [pl_mpeg.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-463) · [Адаптер LMX: video.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3461)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:463 (pl_mpeg: plm_seek_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-463) · [Адаптер LMX: video.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3461)


<a id="method-capi_977bdad319c83b6b"></a>
## `plm_set_audio_decode_callback`

Установите callback для декодированных аудиосэмплов, используемых с plm_decode(). Если callback не установлен, аудиоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `fp` | `plm_audio_decode_callback` | Обработчик получения блоков декодированных PCM-отсчётов по мере воспроизведения. † |
| `user` | `@` | Контекст приложения, передаваемый установленному обработчику без изменения. † |

```c
void plm_set_audio_decode_callback ( plm_t * self , plm_audio_decode_callback fp , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_set_audio_decode_callback`](../video.lm2#L3525):**

```lm2
video\pl_mpeg\plm_set_audio_decode_callback(input_self input_fp input_user)
```

**Реализация в заголовке:** [pl_mpeg.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1127) · [Адаптер LMX: video.lm2:3515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3515)

Источник: [pl_mpeg.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-410) · [Адаптер LMX: video.lm2:3515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3515) · [pl_mpeg.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-414) · [Адаптер LMX: video.lm2:3515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3515)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:414 (pl_mpeg: plm_set_audio_decode_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-414) · [Адаптер LMX: video.lm2:3515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3515)


<a id="method-capi_1c202554890cedfe"></a>
## `plm_set_audio_enabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `enabled` | `int` | Ненулевое значение включает декодирование звука, ноль выключает его. † |

```c
void plm_set_audio_enabled ( plm_t * self , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_set_audio_enabled`](../video.lm2#L3483):**

```lm2
video\pl_mpeg\plm_set_audio_enabled(input_self input_enabled)
```

**Реализация в заголовке:** [pl_mpeg.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1002) · [Адаптер LMX: video.lm2:3477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3477)

Источник: [pl_mpeg.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-349) · [Адаптер LMX: video.lm2:3477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:349 (pl_mpeg: plm_set_audio_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-349) · [Адаптер LMX: video.lm2:3477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3477)


<a id="method-capi_e2adb93da36f5a9c"></a>
## `plm_set_audio_lead_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `lead_time` | `double` | Число секунд, на которое декодирование звука опережает часы воспроизведения. † |

```c
void plm_set_audio_lead_time ( plm_t * self , double lead_time )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_set_audio_lead_time`](../video.lm2#L3426):**

```lm2
video\pl_mpeg\plm_set_audio_lead_time(input_self input_lead_time)
```

**Реализация в заголовке:** [pl_mpeg.h:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1084) · [Адаптер LMX: video.lm2:3420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3420)

Источник: [pl_mpeg.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-373) · [Адаптер LMX: video.lm2:3420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3420)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:373 (pl_mpeg: plm_set_audio_lead_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-373) · [Адаптер LMX: video.lm2:3420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3420)


<a id="method-capi_863a59573d2ce816"></a>
## `plm_set_audio_stream`

Установите желаемый audio stream (0--3). Default 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `stream_index` | `int` | Индекс от 0 до 3, выбирающий декодируемый аудиопоток. † |

```c
void plm_set_audio_stream ( plm_t * self , int stream_index )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_set_audio_stream`](../video.lm2#L3510):**

```lm2
video\pl_mpeg\plm_set_audio_stream(input_self input_stream_index)
```

**Реализация в заголовке:** [pl_mpeg.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1015) · [Адаптер LMX: video.lm2:3503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3503)

Источник: [pl_mpeg.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-357) · [Адаптер LMX: video.lm2:3503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3503) · [pl_mpeg.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-359) · [Адаптер LMX: video.lm2:3503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:359 (pl_mpeg: plm_set_audio_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-359) · [Адаптер LMX: video.lm2:3503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3503)


<a id="method-capi_6244fb58bb4df129"></a>
## `plm_set_loop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `loop` | `int` | Ненулевое значение повторно запускает воспроизведение при достижении конца потока. † |

```c
void plm_set_loop ( plm_t * self , int loop )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_set_loop`](../video.lm2#L3499):**

```lm2
video\pl_mpeg\plm_set_loop(input_self input_loop)
```

**Реализация в заголовке:** [pl_mpeg.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1114) · [Адаптер LMX: video.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3493)

Источник: [pl_mpeg.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-394) · [Адаптер LMX: video.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3493)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:394 (pl_mpeg: plm_set_loop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-394) · [Адаптер LMX: video.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3493)


<a id="method-capi_f3f3fd7d4a3f17e4"></a>
## `plm_set_video_decode_callback`

Установите callback для декодированных видеокадров, используемых с помощью plm_decode(). Если callback не установлен, видеоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `fp` | `plm_video_decode_callback` | Обработчик получения декодированных видеокадров по мере воспроизведения. † |
| `user` | `@` | Контекст приложения, передаваемый установленному обработчику без изменения. † |

```c
void plm_set_video_decode_callback ( plm_t * self , plm_video_decode_callback fp , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_set_video_decode_callback`](../video.lm2#L3540):**

```lm2
video\pl_mpeg\plm_set_video_decode_callback(input_self input_fp input_user)
```

**Реализация в заголовке:** [pl_mpeg.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1122) · [Адаптер LMX: video.lm2:3530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3530)

Источник: [pl_mpeg.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-403) · [Адаптер LMX: video.lm2:3530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3530) · [pl_mpeg.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-407) · [Адаптер LMX: video.lm2:3530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3530)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:407 (pl_mpeg: plm_set_video_decode_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-407) · [Адаптер LMX: video.lm2:3530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3530)


<a id="method-capi_ae210cf1c115cc84"></a>
## `plm_set_video_enabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `enabled` | `int` | Ненулевое значение включает декодирование видео, ноль выключает его. † |

```c
void plm_set_video_enabled ( plm_t * self , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_set_video_enabled`](../video.lm2#L3489):**

```lm2
video\pl_mpeg\plm_set_video_enabled(input_self input_enabled)
```

**Реализация в заголовке:** [pl_mpeg.h:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1029) · [Адаптер LMX: video.lm2:3477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3477)

Источник: [pl_mpeg.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-326) · [Адаптер LMX: video.lm2:3477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:326 (pl_mpeg: plm_set_video_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-326) · [Адаптер LMX: video.lm2:3477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3477)


<a id="method-capi_f49d2556caf8a110"></a>
## `plm_video_create_with_buffer`

---------------------------------------------------------------------------- plm_video public API Декодирование видеоданных MPEG1 ("mpeg1") в необработанные frame YCrCb

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `destroy_when_done` | `int` | Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер. † |

**Тип результата LMX:** `@plm_video_t`.

```c
plm_video_t * plm_video_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

**Нативный результат:** `plm_video_t *`.

**Форма вызова [`plm_video_create_with_buffer`](../video.lm2#L3272):**

```lm2
video\pl_mpeg\plm_video_create_with_buffer(input_buffer input_destroy_when_done)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создайте видеодекодер с plm_buffer в качестве источника.

</details>

**Реализация в заголовке:** [pl_mpeg.h:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2779) · [Адаптер LMX: video.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3262)

Источник: [pl_mpeg.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-671) · [Адаптер LMX: video.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3262) · [pl_mpeg.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-678) · [Адаптер LMX: video.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3262)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:678 (pl_mpeg: plm_video_create_with_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-678) · [Адаптер LMX: video.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3262)


<a id="method-capi_290974573333634c"></a>
## `plm_video_decode`

Декодируйте и верните один frame видео и увеличьте внутреннее время на 1/частоту frame в секундах. Возвращенный frame_t действителен до следующего вызова plm_video_decode() или до уничтожения видеодекодера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `@plm_frame_t`.

```c
plm_frame_t * plm_video_decode ( plm_video_t * self )
```

**Нативный результат:** `plm_frame_t *`.

**Форма вызова [`plm_video_decode`](../video.lm2#L4120):**

```lm2
video\pl_mpeg\plm_video_decode(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2855) · [Адаптер LMX: video.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4113)

Источник: [pl_mpeg.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-733) · [Адаптер LMX: video.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4113) · [pl_mpeg.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-737) · [Адаптер LMX: video.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4113)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:737 (pl_mpeg: plm_video_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-737) · [Адаптер LMX: video.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4113)


<a id="method-capi_82a6cf1cf026f9fe"></a>
## `plm_video_destroy`

Уничтожьте видеодекодер и освободите все данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

```c
void plm_video_destroy ( plm_video_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_video_destroy`](../video.lm2#L4129):**

```lm2
video\pl_mpeg\plm_video_destroy(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2794) · [Адаптер LMX: video.lm2:4124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4124)

Источник: [pl_mpeg.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-681) · [Адаптер LMX: video.lm2:4124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4124) · [pl_mpeg.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-683) · [Адаптер LMX: video.lm2:4124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4124)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:683 (pl_mpeg: plm_video_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-683) · [Адаптер LMX: video.lm2:4124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4124)


<a id="method-capi_750e93cb9e6d0a73"></a>
## `plm_video_get_framerate`

Получите частоту frame в frame в секунду.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `double`.

```c
double plm_video_get_framerate ( plm_video_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_video_get_framerate`](../video.lm2#L4071):**

```lm2
video\pl_mpeg\plm_video_get_framerate(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2806) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)

Источник: [pl_mpeg.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-692) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065) · [pl_mpeg.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-694) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:694 (pl_mpeg: plm_video_get_framerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-694) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)


<a id="method-capi_5b181c63126b1116"></a>
## `plm_video_get_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_video_get_height ( plm_video_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_video_get_height`](../video.lm2#L4091):**

```lm2
video\pl_mpeg\plm_video_get_height(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2824) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)

Источник: [pl_mpeg.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-701) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:701 (pl_mpeg: plm_video_get_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-701) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)


<a id="method-capi_11c894d27c3636c3"></a>
## `plm_video_get_pixel_aspect_ratio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `double`.

```c
double plm_video_get_pixel_aspect_ratio ( plm_video_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_video_get_pixel_aspect_ratio`](../video.lm2#L4076):**

```lm2
video\pl_mpeg\plm_video_get_pixel_aspect_ratio(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2812) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)

Источник: [pl_mpeg.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-695) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:695 (pl_mpeg: plm_video_get_pixel_aspect_ratio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-695) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)


<a id="method-capi_c368a65c09b02a93"></a>
## `plm_video_get_time`

Получите текущее внутреннее время в секундах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `double`.

```c
double plm_video_get_time ( plm_video_t * self )
```

**Нативный результат:** `double`.

**Форма вызова [`plm_video_get_time`](../video.lm2#L4082):**

```lm2
video\pl_mpeg\plm_video_get_time(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2834) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)

Источник: [pl_mpeg.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-711) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065) · [pl_mpeg.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-713) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:713 (pl_mpeg: plm_video_get_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-713) · [Адаптер LMX: video.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4065)


<a id="method-capi_5e7281fc5dd157e1"></a>
## `plm_video_get_width`

Получите ширину/высоту дисплея.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_video_get_width ( plm_video_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_video_get_width`](../video.lm2#L4097):**

```lm2
video\pl_mpeg\plm_video_get_width(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2818) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)

Источник: [pl_mpeg.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-698) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086) · [pl_mpeg.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-700) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:700 (pl_mpeg: plm_video_get_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-700) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)


<a id="method-capi_dd869313f41fc605"></a>
## `plm_video_has_ended`

Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_video_has_ended ( plm_video_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_video_has_ended`](../video.lm2#L4103):**

```lm2
video\pl_mpeg\plm_video_has_ended(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2851) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)

Источник: [pl_mpeg.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-728) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086) · [pl_mpeg.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-730) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:730 (pl_mpeg: plm_video_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-730) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)


<a id="method-capi_2ce0c28e8a03479c"></a>
## `plm_video_has_header`

Узнайте, был ли найден заголовок последовательности, и мы сможем точно сообщить о размерах и частоте кадров.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_video_has_header ( plm_video_t * self )
```

**Нативный результат:** `int`.

**Форма вызова [`plm_video_has_header`](../video.lm2#L4109):**

```lm2
video\pl_mpeg\plm_video_has_header(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2921) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)

Источник: [pl_mpeg.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-686) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086) · [pl_mpeg.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-689) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:689 (pl_mpeg: plm_video_has_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-689) · [Адаптер LMX: video.lm2:4086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4086)


<a id="method-capi_42fd88dd5c232240"></a>
## `plm_video_rewind`

Перемотка внутреннего buffer. См. plm_buffer_rewind().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

```c
void plm_video_rewind ( plm_video_t * self )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_video_rewind`](../video.lm2#L4135):**

```lm2
video\pl_mpeg\plm_video_rewind(input_self)
```

**Реализация в заголовке:** [pl_mpeg.h:2843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2843) · [Адаптер LMX: video.lm2:4124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4124)

Источник: [pl_mpeg.h:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-723) · [Адаптер LMX: video.lm2:4124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4124) · [pl_mpeg.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-725) · [Адаптер LMX: video.lm2:4124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4124)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:725 (pl_mpeg: plm_video_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-725) · [Адаптер LMX: video.lm2:4124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4124)


<a id="method-capi_ef8a04937f5a9069"></a>
## `plm_video_set_no_delay`

Установите режим "no delay". Если этот параметр включен, декодер предполагает, что видео *не* содержит B-frame. Это полезно для уменьшения задержки при потоковой передаче. По умолчанию — FALSE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |
| `no_delay` | `int` | Ненулевое значение включает декодирование с малой задержкой при предположении, что видео не содержит B-кадров. † |

```c
void plm_video_set_no_delay ( plm_video_t * self , int no_delay )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_video_set_no_delay`](../video.lm2#L3582):**

```lm2
video\pl_mpeg\plm_video_set_no_delay(input_self input_no_delay)
```

**Реализация в заголовке:** [pl_mpeg.h:2830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2830) · [Адаптер LMX: video.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3574)

Источник: [pl_mpeg.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-704) · [Адаптер LMX: video.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3574) · [pl_mpeg.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-708) · [Адаптер LMX: video.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3574)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:708 (pl_mpeg: plm_video_set_no_delay)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-708) · [Адаптер LMX: video.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3574)


<a id="method-capi_564dbdba3f98aa0b"></a>
## `plm_video_set_time`

Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |
| `time` | `double` | Новая внутренняя временная отметка декодера в секундах. † |

```c
void plm_video_set_time ( plm_video_t * self , double time )
```

**Нативный результат:** `void`.

**Форма вызова [`plm_video_set_time`](../video.lm2#L3569):**

```lm2
video\pl_mpeg\plm_video_set_time(input_self input_time)
```

**Реализация в заголовке:** [pl_mpeg.h:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2838) · [Адаптер LMX: video.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3561)

Источник: [pl_mpeg.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-716) · [Адаптер LMX: video.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3561) · [pl_mpeg.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-720) · [Адаптер LMX: video.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3561)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:720 (pl_mpeg: plm_video_set_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-720) · [Адаптер LMX: video.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3561)
