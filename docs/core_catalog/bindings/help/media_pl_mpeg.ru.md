# media:pl_mpeg — справка по методам

Закреплённая версия исходников: `c871f2be022ece7ef4f64230b4fb8e1fb9eb6023`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_069b75a031c88c74"></a>
## `plm_audio_create_with_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `destroy_when_done` | `int` | Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер. † |

**Тип результата LMX:** `@plm_audio_t`.

```c
plm_audio_t * plm_audio_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

---------------------------------------------------------------------------- plm_audio public API Декодирование MPEG-1 Audio Layer II ("mp2") данных в необработанные образцы

Создайте аудиодекодер с plm_buffer в качестве источника.

**Нативный результат:** `plm_audio_t *`.

**Форма вызова [`plm_audio_create_with_buffer`](../video.lm2#L3245):**

```lm2
video\pl_mpeg\plm_audio_create_with_buffer(input_buffer input_destroy_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3893)

Источник: [pl_mpeg.h:755](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L755) · [pl_mpeg.h:762](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L762)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L762)


<a id="method-capi_95a5e52f740a3bf3"></a>
## `plm_audio_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `@plm_samples_t`.

```c
plm_samples_t * plm_audio_decode ( plm_audio_t * self )
```

Декодируйте и верните один "frame" аудио и увеличьте внутреннее время на (PLM_AUDIO_SAMPLES_PER_FRAME/частота выборки) секунд. Возвращенный samples_t действителен до следующего вызова plm_audio_decode() или до уничтожения аудиодекодера.

**Нативный результат:** `plm_samples_t *`.

**Форма вызова [`plm_audio_decode`](../video.lm2#L3793):**

```lm2
video\pl_mpeg\plm_audio_decode(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3954)

Источник: [pl_mpeg.h:803](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L803) · [pl_mpeg.h:808](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L808)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L808)


<a id="method-capi_053deaeba3faa106"></a>
## `plm_audio_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

```c
void plm_audio_destroy ( plm_audio_t * self )
```

Уничтожьте аудиодекодер и освободите все данные.

**Нативный результат:** `void`.

**Форма вызова [`plm_audio_destroy`](../video.lm2#L3802):**

```lm2
video\pl_mpeg\plm_audio_destroy(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3911)

Источник: [pl_mpeg.h:765](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L765) · [pl_mpeg.h:767](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L767)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L767)


<a id="method-capi_11ef164780a01045"></a>
## `plm_audio_get_samplerate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_audio_get_samplerate ( plm_audio_t * self )
```

Получите частоту дискретизации в выборках в секунду.

**Нативный результат:** `int`.

**Форма вызова [`plm_audio_get_samplerate`](../video.lm2#L3769):**

```lm2
video\pl_mpeg\plm_audio_get_samplerate(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3927)

Источник: [pl_mpeg.h:776](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L776) · [pl_mpeg.h:778](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_get_samplerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L778)


<a id="method-capi_cb99f7a37620782f"></a>
## `plm_audio_get_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `double`.

```c
double plm_audio_get_time ( plm_audio_t * self )
```

Получите текущее внутреннее время в секундах.

**Нативный результат:** `double`.

**Форма вызова [`plm_audio_get_time`](../video.lm2#L3759):**

```lm2
video\pl_mpeg\plm_audio_get_time(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3933)

Источник: [pl_mpeg.h:781](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L781) · [pl_mpeg.h:783](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L783)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L783)


<a id="method-capi_a3e0510b7b0e4cde"></a>
## `plm_audio_has_ended`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_audio_has_ended ( plm_audio_t * self )
```

Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

**Нативный результат:** `int`.

**Форма вызова [`plm_audio_has_ended`](../video.lm2#L3775):**

```lm2
video\pl_mpeg\plm_audio_has_ended(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3950)

Источник: [pl_mpeg.h:798](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L798) · [pl_mpeg.h:800](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L800)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L800)


<a id="method-capi_a3277ed03bad6044"></a>
## `plm_audio_has_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_audio_has_header ( plm_audio_t * self )
```

Узнайте, был ли найден заголовок frame, и мы сможем точно сообщить о частоте дискретизации.

**Нативный результат:** `int`.

**Форма вызова [`plm_audio_has_header`](../video.lm2#L3781):**

```lm2
video\pl_mpeg\plm_audio_has_header(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3918)

Источник: [pl_mpeg.h:770](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L770) · [pl_mpeg.h:773](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L773)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_has_header](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L773)


<a id="method-capi_10533d82417182c9"></a>
## `plm_audio_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |

```c
void plm_audio_rewind ( plm_audio_t * self )
```

Перемотка внутреннего buffer. См. plm_buffer_rewind().

**Нативный результат:** `void`.

**Форма вызова [`plm_audio_rewind`](../video.lm2#L3808):**

```lm2
video\pl_mpeg\plm_audio_rewind(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3943)

Источник: [pl_mpeg.h:793](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L793) · [pl_mpeg.h:795](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L795)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L795)


<a id="method-capi_0fa71fd8d5709c4d"></a>
## `plm_audio_set_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_audio_t` | Состояние аудиодекодера MPEG. † |
| `time` | `double` | Новая внутренняя временная отметка декодера в секундах. † |

```c
void plm_audio_set_time ( plm_audio_t * self , double time )
```

Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

**Нативный результат:** `void`.

**Форма вызова [`plm_audio_set_time`](../video.lm2#L3231):**

```lm2
video\pl_mpeg\plm_audio_set_time(input_self input_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3937)

Источник: [pl_mpeg.h:786](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L786) · [pl_mpeg.h:790](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L790)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_set_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L790)


<a id="method-capi_a447e25b0efec4e4"></a>
## `plm_buffer_create_for_appending`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `initial_capacity` | `size_t` | Начальная вместимость буфера в байтах до автоматического расширения. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_for_appending ( size_t initial_capacity )
```

Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Декодированные данные *не* будут отброшены. Это можно использовать при загрузке файла по сети без необходимости регулирования загрузки. Это также позволяет осуществлять поиск по уже загруженным данным.

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_for_appending`](../video.lm2#L4157):**

```lm2
video\pl_mpeg\plm_buffer_create_for_appending(input_initial_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1506)

Источник: [pl_mpeg.h:522](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L522) · [pl_mpeg.h:527](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L527)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_for_appending](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L527)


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

**Форма вызова [`plm_buffer_create_with_callbacks`](../video.lm2#L3191):**

```lm2
video\pl_mpeg\plm_buffer_create_with_callbacks(input_load_callback input_seek_callback input_tell_callback input_length input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1465)

Источник: [pl_mpeg.h:499](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L499)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_callbacks](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L499)


<a id="method-capi_dd657ffc66c42088"></a>
## `plm_buffer_create_with_capacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `capacity` | `size_t` | Начальная вместимость буфера в байтах до автоматического расширения. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_capacity ( size_t capacity )
```

Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Данные, которые уже были прочитаны, будут удалены.

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_capacity`](../video.lm2#L4145):**

```lm2
video\pl_mpeg\plm_buffer_create_with_capacity(input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1495)

Источник: [pl_mpeg.h:516](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L516) · [pl_mpeg.h:519](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L519)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_capacity](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L519)


<a id="method-capi_b246fecd1b92d4d0"></a>
## `plm_buffer_create_with_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fh` | `@FILE` | Файловый поток C, используемый операцией. † |
| `close_when_done` | `int` | Ненулевое значение требует закрыть переданный файловый дескриптор при уничтожении владеющего объекта. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_file ( FILE * fh , int close_when_done )
```

Создайте instance buffer с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_file`](../video.lm2#L3205):**

```lm2
video\pl_mpeg\plm_buffer_create_with_file(input_fh input_close_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1446)

Источник: [pl_mpeg.h:486](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L486) · [pl_mpeg.h:489](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L489)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_file](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L489)


<a id="method-capi_ad3db3ce5a92323d"></a>
## `plm_buffer_create_with_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_filename ( const char * filename )
```

Создайте instance buffer с именем файла. Возвращает NULL, если файл не удалось открыть.

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_filename`](../video.lm2#L3163):**

```lm2
video\pl_mpeg\plm_buffer_create_with_filename(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1438)

Источник: [pl_mpeg.h:480](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L480) · [pl_mpeg.h:483](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L483)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_filename](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L483)


<a id="method-capi_d6c4353762a6f289"></a>
## `plm_buffer_create_with_memory`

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

Создайте instance buffer с pointer на memory в качестве источника. Предполагается, что весь файл находится в memory. byte не копируются. Передайте 1 в free_when_done, чтобы позволить plmpeg вызывать free() по pointer при вызове plm_destroy().

**Нативный результат:** `plm_buffer_t *`.

**Форма вызова [`plm_buffer_create_with_memory`](../video.lm2#L3605):**

```lm2
video\pl_mpeg\plm_buffer_create_with_memory(input_bytes input_length input_free_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1482)

Источник: [pl_mpeg.h:508](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L508) · [pl_mpeg.h:513](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L513)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_memory](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L513)


<a id="method-capi_50787de5dbd19a09"></a>
## `plm_buffer_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

```c
void plm_buffer_destroy ( plm_buffer_t * self )
```

Уничтожить instance buffer и освободить все данные

**Нативный результат:** `void`.

**Форма вызова [`plm_buffer_destroy`](../video.lm2#L3845):**

```lm2
video\pl_mpeg\plm_buffer_destroy(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1513)

Источник: [pl_mpeg.h:530](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L530) · [pl_mpeg.h:532](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L532)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L532)


<a id="method-capi_c159a44fbad96ea6"></a>
## `plm_buffer_get_remaining`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

**Тип результата LMX:** `size_t`.

```c
size_t plm_buffer_get_remaining ( plm_buffer_t * self )
```

Получите количество оставшихся (пока непрочитанных) byte в buffer. Это может быть полезно для ограничения записи.

**Нативный результат:** `size_t`.

**Форма вызова [`plm_buffer_get_remaining`](../video.lm2#L3829):**

```lm2
video\pl_mpeg\plm_buffer_get_remaining(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1531)

Источник: [pl_mpeg.h:569](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L569) · [pl_mpeg.h:572](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L572)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_get_remaining](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L572)


<a id="method-capi_01d9d42dce989a2a"></a>
## `plm_buffer_get_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

**Тип результата LMX:** `size_t`.

```c
size_t plm_buffer_get_size ( plm_buffer_t * self )
```

Получите общий размер. Для файлов возвращается размер файла. Для всех остальных type он возвращает количество byte, находящихся в данный момент в buffer.

**Нативный результат:** `size_t`.

**Форма вызова [`plm_buffer_get_size`](../video.lm2#L3836):**

```lm2
video\pl_mpeg\plm_buffer_get_size(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1525)

Источник: [pl_mpeg.h:563](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L563) · [pl_mpeg.h:566](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L566)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_get_size](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L566)


<a id="method-capi_bdce68cb95f8b864"></a>
## `plm_buffer_has_ended`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_buffer_has_ended ( plm_buffer_t * self )
```

Узнайте, находится ли позиция чтения buffer в конце и больше не ожидается данных.

**Нативный результат:** `int`.

**Форма вызова [`plm_buffer_has_ended`](../video.lm2#L3819):**

```lm2
video\pl_mpeg\plm_buffer_has_ended(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1652)

Источник: [pl_mpeg.h:575](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L575) · [pl_mpeg.h:578](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L578)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L578)


<a id="method-capi_7979f7ce9b96548a"></a>
## `plm_buffer_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

```c
void plm_buffer_rewind ( plm_buffer_t * self )
```

Перемотка buffer обратно в начало. При загрузке из file handle также осуществляется переход к началу файла.

**Нативный результат:** `void`.

**Форма вызова [`plm_buffer_rewind`](../video.lm2#L3852):**

```lm2
video\pl_mpeg\plm_buffer_rewind(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1577)

Источник: [pl_mpeg.h:557](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L557) · [pl_mpeg.h:560](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L560)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L560)


<a id="method-capi_f09a8dfede7ffa01"></a>
## `plm_buffer_set_load_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `fp` | `plm_buffer_load_callback` | Обработчик, вызываемый при необходимости дополнительных закодированных входных байтов. † |
| `user` | `@` | Контекст приложения, передаваемый установленному обработчику без изменения. † |

```c
void plm_buffer_set_load_callback ( plm_buffer_t * self , plm_buffer_load_callback fp , void * user )
```

Установите callback, который вызывается всякий раз, когда buffer требуется больше данных.

**Нативный результат:** `void`.

**Форма вызова [`plm_buffer_set_load_callback`](../video.lm2#L3298):**

```lm2
video\pl_mpeg\plm_buffer_set_load_callback(input_self input_fp input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1572)

Источник: [pl_mpeg.h:552](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L552) · [pl_mpeg.h:554](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L554)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_set_load_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L554)


<a id="method-capi_2c9400114d09370b"></a>
## `plm_buffer_signal_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |

```c
void plm_buffer_signal_end ( plm_buffer_t * self )
```

Отметьте текущую длину в byte как конец этого buffer и сообщите, что в него больше не будет записываться данных. Эту function следует вызывать сразу после последнего plm_buffer_write(). Для buffer _with_capacity это очищается с помощью plm_buffer_rewind().

**Нативный результат:** `void`.

**Форма вызова [`plm_buffer_signal_end`](../video.lm2#L3860):**

```lm2
video\pl_mpeg\plm_buffer_signal_end(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1568)

Источник: [pl_mpeg.h:544](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L544) · [pl_mpeg.h:549](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L549)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_signal_end](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L549)


<a id="method-capi_a488ad56c0c1531f"></a>
## `plm_buffer_write`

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

Скопируйте данные в buffer. Если записываемые данные превышают доступное пространство, buffer будет realloc() с большей емкостью. Возвращает количество записанных byte. Длина всегда будет такой же, как переданная, за исключением случаев, когда был создан buffer _with_memory(), для которого _write() запрещен.

**Нативный результат:** `size_t`.

**Форма вызова [`plm_buffer_write`](../video.lm2#L3315):**

```lm2
video\pl_mpeg\plm_buffer_write(input_self input_bytes input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1535)

Источник: [pl_mpeg.h:535](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L535) · [pl_mpeg.h:541](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L541)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_write](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L541)


<a id="method-capi_2c17d8d8fba73a68"></a>
## `plm_create_with_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `destroy_when_done` | `int` | Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер. † |

**Тип результата LMX:** `@plm_t`.

```c
plm_t * plm_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

Создайте instance plmpeg с plm_buffer в качестве источника. Передайте TRUE в destroy_when_done, чтобы позволить plmpeg вызывать plm_buffer_destroy() в buffer при вызове plm_destroy().

**Нативный результат:** `plm_t *`.

**Форма вызова [`plm_create_with_buffer`](../video.lm2#L3271):**

```lm2
video\pl_mpeg\plm_create_with_buffer(input_buffer input_destroy_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-907)

Источник: [pl_mpeg.h:287](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L287) · [pl_mpeg.h:291](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L291)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L291)


<a id="method-capi_4040ce82df5de804"></a>
## `plm_create_with_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fh` | `@FILE` | Файловый поток C, используемый операцией. † |
| `close_when_done` | `int` | Ненулевое значение требует закрыть переданный файловый дескриптор при уничтожении владеющего объекта. † |

**Тип результата LMX:** `@plm_t`.

```c
plm_t * plm_create_with_file ( FILE * fh , int close_when_done )
```

Создайте instance plmpeg с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

**Нативный результат:** `plm_t *`.

**Форма вызова [`plm_create_with_file`](../video.lm2#L3218):**

```lm2
video\pl_mpeg\plm_create_with_file(input_fh input_close_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-895)

Источник: [pl_mpeg.h:271](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L271) · [pl_mpeg.h:274](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L274)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_create_with_file](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L274)


<a id="method-capi_182ac8f25fea5e32"></a>
## `plm_create_with_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@plm_t`.

```c
plm_t * plm_create_with_filename ( const char * filename )
```

Создайте instance plmpeg с именем файла. Возвращает NULL, если файл не удалось открыть.

**Нативный результат:** `plm_t *`.

**Форма вызова [`plm_create_with_filename`](../video.lm2#L3173):**

```lm2
video\pl_mpeg\plm_create_with_filename(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-887)

Источник: [pl_mpeg.h:265](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L265) · [pl_mpeg.h:268](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L268)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_create_with_filename](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L268)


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

**Форма вызова [`plm_create_with_memory`](../video.lm2#L3618):**

```lm2
video\pl_mpeg\plm_create_with_memory(input_bytes input_length input_free_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-902)

Источник: [pl_mpeg.h:284](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L284)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_create_with_memory](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L284)


<a id="method-capi_aa7d79717a64849e"></a>
## `plm_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `seconds` | `double` | Приращение времени воспроизведения в секундах, до которого декодируются звук и видео. † |

```c
void plm_decode ( plm_t * self , double seconds )
```

Переведите внутренний таймер на несколько секунд и декодируйте видео/аудио до этого времени. Это вызовет video_decode_callback и audio_decode_callback любое количество раз. Пропуск frame не реализован, т.е. будет декодировано все до текущего момента.

**Нативный результат:** `void`.

**Форма вызова [`plm_decode`](../video.lm2#L3446):**

```lm2
video\pl_mpeg\plm_decode(input_self input_seconds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1132)

Источник: [pl_mpeg.h:417](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L417) · [pl_mpeg.h:422](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L422)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L422)


<a id="method-capi_1c6c3518f9407bc7"></a>
## `plm_decode_audio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `@plm_samples_t`.

```c
plm_samples_t * plm_decode_audio ( plm_t * self )
```

Декодируйте и возвращайте один аудиокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только аудио, вам следует отключить видео с помощью plm_set_video_enabled(). Возвращенный plm_samples_t действителен до следующего вызова plm_decode_audio() или до вызова plm_destroy().

**Нативный результат:** `plm_samples_t *`.

**Форма вызова [`plm_decode_audio`](../video.lm2#L4043):**

```lm2
video\pl_mpeg\plm_decode_audio(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1210)

Источник: [pl_mpeg.h:434](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L434) · [pl_mpeg.h:440](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L440)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_decode_audio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L440)


<a id="method-capi_f4c6954f369e424b"></a>
## `plm_decode_video`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `@plm_frame_t`.

```c
plm_frame_t * plm_decode_video ( plm_t * self )
```

Декодируйте и возвращайте один видеокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только видео, вам следует отключить звук с помощью plm_set_audio_enabled(). Возвращенный plm_frame_t действителен до следующего вызова plm_decode_video() или до вызова plm_destroy().

**Нативный результат:** `plm_frame_t *`.

**Форма вызова [`plm_decode_video`](../video.lm2#L4031):**

```lm2
video\pl_mpeg\plm_decode_video(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1191)

Источник: [pl_mpeg.h:425](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L425) · [pl_mpeg.h:431](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L431)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_decode_video](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L431)


<a id="method-capi_f5a8a67966f42592"></a>
## `plm_demux_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `destroy_when_done` | `int` | Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер. † |

**Тип результата LMX:** `@plm_demux_t`.

```c
plm_demux_t * plm_demux_create ( plm_buffer_t * buffer , int destroy_when_done )
```

Создайте демультиплексор с plm_buffer в качестве источника. При этом также будет предпринята попытка прочитать заголовки пакета и системы из buffer.

**Нативный результат:** `plm_demux_t *`.

**Форма вызова [`plm_demux_create`](../video.lm2#L3258):**

```lm2
video\pl_mpeg\plm_demux_create(input_buffer input_destroy_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1817)

Источник: [pl_mpeg.h:597](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L597) · [pl_mpeg.h:600](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L600)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_create](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L600)


<a id="method-capi_220995e7c0276685"></a>
## `plm_demux_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `@plm_packet_t`.

```c
plm_packet_t * plm_demux_decode ( plm_demux_t * self )
```

Декодируйте и верните следующий packet. Возвращенный packet_t действителен до следующего вызова plm_demux_decode() или до уничтожения демультиплексора.

**Нативный результат:** `plm_packet_t *`.

**Форма вызова [`plm_demux_decode`](../video.lm2#L3903):**

```lm2
video\pl_mpeg\plm_demux_decode(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2175)

Источник: [pl_mpeg.h:664](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L664) · [pl_mpeg.h:667](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L667)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L667)


<a id="method-capi_d008ad1c504102dc"></a>
## `plm_demux_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

```c
void plm_demux_destroy ( plm_demux_t * self )
```

Уничтожьте демультиплексор и освободите все данные.

**Нативный результат:** `void`.

**Форма вызова [`plm_demux_destroy`](../video.lm2#L3912):**

```lm2
video\pl_mpeg\plm_demux_destroy(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1832)

Источник: [pl_mpeg.h:603](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L603) · [pl_mpeg.h:605](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L605)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L605)


<a id="method-capi_31e779aa19ca91b9"></a>
## `plm_demux_get_duration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |
| `type` | `int` | Идентификатор потока MPEG-пакетов, выбирающий требуемый аудиопоток либо видеопоток. † |

**Тип результата LMX:** `double`.

```c
double plm_demux_get_duration ( plm_demux_t * self , int type )
```

Получите продолжительность для указанного type packet, то есть интервал между первым PTS и последним PTS в источнике данных. Это имеет смысл только в том случае, если базовым источником данных является файл или фиксированная memory.

**Нативный результат:** `double`.

**Форма вызова [`plm_demux_get_duration`](../video.lm2#L3349):**

```lm2
video\pl_mpeg\plm_demux_get_duration(input_self input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1987)

Источник: [pl_mpeg.h:657](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L657) · [pl_mpeg.h:661](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L661)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_get_duration](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L661)


<a id="method-capi_7c60ca4ad735e4e9"></a>
## `plm_demux_get_num_audio_streams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_get_num_audio_streams ( plm_demux_t * self )
```

Возвращает количество audio stream, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_get_num_audio_streams`](../video.lm2#L3872):**

```lm2
video\pl_mpeg\plm_demux_get_num_audio_streams(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1938)

Источник: [pl_mpeg.h:626](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L626) · [pl_mpeg.h:629](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L629)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_get_num_audio_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L629)


<a id="method-capi_1a5a933363b88348"></a>
## `plm_demux_get_num_video_streams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_get_num_video_streams ( plm_demux_t * self )
```

Возвращает количество видеопотоков, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_get_num_video_streams`](../video.lm2#L3879):**

```lm2
video\pl_mpeg\plm_demux_get_num_video_streams(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1932)

Источник: [pl_mpeg.h:620](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L620) · [pl_mpeg.h:623](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L623)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_get_num_video_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L623)


<a id="method-capi_0daf4d70df4f7909"></a>
## `plm_demux_get_start_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |
| `type` | `int` | Идентификатор потока MPEG-пакетов, выбирающий требуемый аудиопоток либо видеопоток. † |

**Тип результата LMX:** `double`.

```c
double plm_demux_get_start_time ( plm_demux_t * self , int type )
```

Получите PTS первого packet этого type. Возвращает PLM_PACKET_INVALID_TS, если packet этого type не найден.

**Нативный результат:** `double`.

**Форма вызова [`plm_demux_get_start_time`](../video.lm2#L3357):**

```lm2
video\pl_mpeg\plm_demux_get_start_time(input_self input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1962)

Источник: [pl_mpeg.h:651](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L651) · [pl_mpeg.h:654](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L654)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_get_start_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L654)


<a id="method-capi_9c16ce7d8175f533"></a>
## `plm_demux_has_ended`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_has_ended ( plm_demux_t * self )
```

Узнайте, закончился ли файл. Это будет очищено при поиске или перемотке назад.

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_has_ended`](../video.lm2#L3885):**

```lm2
video\pl_mpeg\plm_demux_has_ended(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1951)

Источник: [pl_mpeg.h:637](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L637) · [pl_mpeg.h:639](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L639)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L639)


<a id="method-capi_0532dca61ee4c304"></a>
## `plm_demux_has_headers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_has_headers ( plm_demux_t * self )
```

Возвращает TRUE/FALSE , были ли найдены заголовки пакета и системы. Будет предпринята попытка прочитать заголовки, если их еще нет.

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_has_headers`](../video.lm2#L3892):**

```lm2
video\pl_mpeg\plm_demux_has_headers(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1839)

Источник: [pl_mpeg.h:608](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L608) · [pl_mpeg.h:611](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L611)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_has_headers](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L611)


<a id="method-capi_967b052762243906"></a>
## `plm_demux_probe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |
| `probesize` | `size_t` | Максимальное число закодированных байтов для просмотра при обнаружении аудио- и видеопотоков. † |

**Тип результата LMX:** `int`.

```c
int plm_demux_probe ( plm_demux_t * self , size_t probesize )
```

Проверьте файл на предмет фактического количества видео/audio stream. Подробности смотрите в plm_probe().

**Нативный результат:** `int`.

**Форма вызова [`plm_demux_probe`](../video.lm2#L3370):**

```lm2
video\pl_mpeg\plm_demux_probe(input_self input_probesize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1899)

Источник: [pl_mpeg.h:614](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L614) · [pl_mpeg.h:617](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L617)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_probe](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L617)


<a id="method-capi_0aa69290c982a0b9"></a>
## `plm_demux_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_demux_t` | Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета. † |

```c
void plm_demux_rewind ( plm_demux_t * self )
```

Перемотка внутреннего buffer. См. plm_buffer_rewind().

**Нативный результат:** `void`.

**Форма вызова [`plm_demux_rewind`](../video.lm2#L3918):**

```lm2
video\pl_mpeg\plm_demux_rewind(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1944)

Источник: [pl_mpeg.h:632](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L632) · [pl_mpeg.h:634](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L634)


<a id="method-capi_90e1f437cf511582"></a>
## `plm_demux_seek`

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

Найдите packet указанного type с номером PTS незадолго до указанного времени. Если force_intra — это TRUE, будут учитываться только packet, содержащие внутренний frame — это имеет смысл только в том случае, если type PLM_DEMUX_PACKET_VIDEO_1. Обратите внимание, что указанное время считается основанным на 0, независимо от первого PTS в источнике данных.

**Нативный результат:** `plm_packet_t *`.

**Форма вызова [`plm_demux_seek`](../video.lm2#L3335):**

```lm2
video\pl_mpeg\plm_demux_seek(input_self input_time input_type input_force_intra)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2032)

Источник: [pl_mpeg.h:642](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L642) · [pl_mpeg.h:648](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L648)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_seek](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L648)


<a id="method-capi_6922b3d0e9e7665f"></a>
## `plm_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

```c
void plm_destroy ( plm_t * self )
```

Уничтожьте instance plmpeg и освободите все данные.

**Нативный результат:** `void`.

**Форма вызова [`plm_destroy`](../video.lm2#L4052):**

```lm2
video\pl_mpeg\plm_destroy(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-954)

Источник: [pl_mpeg.h:294](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L294) · [pl_mpeg.h:296](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L296)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L296)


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

**Форма вызова [`plm_frame_to_abgr`](../video.lm2#L3383):**

```lm2
video\pl_mpeg\plm_frame_to_abgr(input_frame input_dest input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3646 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3646) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

Источник: [pl_mpeg.h:752](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L752)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_abgr](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L752)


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

**Форма вызова [`plm_frame_to_argb`](../video.lm2#L3390):**

```lm2
video\pl_mpeg\plm_frame_to_argb(input_frame input_dest input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3645 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3645) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

Источник: [pl_mpeg.h:751](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L751)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_argb](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L751)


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

**Форма вызова [`plm_frame_to_bgr`](../video.lm2#L3397):**

```lm2
video\pl_mpeg\plm_frame_to_bgr(input_frame input_dest input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3642 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3642) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

Источник: [pl_mpeg.h:748](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L748)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_bgr](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L748)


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

**Форма вызова [`plm_frame_to_bgra`](../video.lm2#L3404):**

```lm2
video\pl_mpeg\plm_frame_to_bgra(input_frame input_dest input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3644 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3644) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

Источник: [pl_mpeg.h:750](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L750)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_bgra](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L750)


<a id="method-capi_28c98a79871b5fe4"></a>
## `plm_frame_to_rgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@plm_frame_t` | Декодированный видеокадр с размерами и отдельными плоскостями отсчётов Y, Cr и Cb. † |
| `dest` | `@uint8_t` | Буфер для чередующихся цветовых компонентов в порядке каналов, указанном в имени преобразования. † |
| `stride` | `int` | Расстояние в байтах между началами последовательных строк выходного изображения. † |

```c
void plm_frame_to_rgb ( plm_frame_t * frame , uint8_t * dest , int stride )
```

Преобразуйте данные YCrCb frame в чередующиеся данные RGB. stride определяет ширину buffer назначения в byte. Т.е. количество byte от одной строки к другой. stride должен быть не менее (frame->width * bytes_per_pixel). buffer, на который указывает *dest, должен иметь размер не менее (stride * frame->высота). Обратите внимание, что альфа-компонент buffer назначения всегда остается нетронутым.

**Нативный результат:** `void`.

**Форма вызова [`plm_frame_to_rgb`](../video.lm2#L3415):**

```lm2
video\pl_mpeg\plm_frame_to_rgb(input_frame input_dest input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3641 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3641) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

Источник: [pl_mpeg.h:740](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L740) · [pl_mpeg.h:747](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L747)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_rgb](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L747)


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

**Форма вызова [`plm_frame_to_rgba`](../video.lm2#L3422):**

```lm2
video\pl_mpeg\plm_frame_to_rgba(input_frame input_dest input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:3643 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3643) · [тело макроса: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

Источник: [pl_mpeg.h:749](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L749)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_rgba](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L749)


<a id="method-capi_86e01681d18ff23f"></a>
## `plm_get_audio_enabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_audio_enabled ( plm_t * self )
```

Получите или установите, включено ли декодирование звука. По умолчанию TRUE.

**Нативный результат:** `int`.

**Форма вызова [`plm_get_audio_enabled`](../video.lm2#L3964):**

```lm2
video\pl_mpeg\plm_get_audio_enabled(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-966)

Источник: [pl_mpeg.h:346](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L346) · [pl_mpeg.h:348](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L348)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_audio_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L348)


<a id="method-capi_d1cacc8d060b0758"></a>
## `plm_get_audio_lead_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_audio_lead_time ( plm_t * self )
```

Получите или установите время ожидания звука в секундах — время, в течение которого аудиосэмплы декодируются раньше (или позже) времени декодирования видео. Обычно это значение должно быть установлено на продолжительность buffer аудио API, который вы используете для вывода. Например. для SDL2: (SDL_AudioSpec. семплы/частота сэмплирования)

**Нативный результат:** `double`.

**Форма вызова [`plm_get_audio_lead_time`](../video.lm2#L3931):**

```lm2
video\pl_mpeg\plm_get_audio_lead_time(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1080)

Источник: [pl_mpeg.h:367](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L367) · [pl_mpeg.h:372](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L372)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_audio_lead_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L372)


<a id="method-capi_aee552ab05c45083"></a>
## `plm_get_duration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_duration ( plm_t * self )
```

Получите продолжительность видео основного источника в секундах.

**Нативный результат:** `double`.

**Форма вызова [`plm_get_duration`](../video.lm2#L3937):**

```lm2
video\pl_mpeg\plm_get_duration(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1092)

Источник: [pl_mpeg.h:381](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L381) · [pl_mpeg.h:383](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L383)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_duration](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L383)


<a id="method-capi_e102b3d5fc5245b0"></a>
## `plm_get_framerate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_framerate ( plm_t * self )
```

Получите частоту frame видеопотока в frame в секунду.

**Нативный результат:** `double`.

**Форма вызова [`plm_get_framerate`](../video.lm2#L3943):**

```lm2
video\pl_mpeg\plm_get_framerate(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1058)

Источник: [pl_mpeg.h:341](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L341) · [pl_mpeg.h:343](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L343)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_framerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L343)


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

**Форма вызова [`plm_get_height`](../video.lm2#L3969):**

```lm2
video\pl_mpeg\plm_get_height(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1052)

Источник: [pl_mpeg.h:337](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L337)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_height](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L337)


<a id="method-capi_86da7d4d60042602"></a>
## `plm_get_loop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_loop ( plm_t * self )
```

Получить или установить цикл. По умолчанию FALSE.

**Нативный результат:** `int`.

**Форма вызова [`plm_get_loop`](../video.lm2#L3975):**

```lm2
video\pl_mpeg\plm_get_loop(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1110)

Источник: [pl_mpeg.h:391](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L391) · [pl_mpeg.h:393](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L393)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_loop](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L393)


<a id="method-capi_860b1a429f673c19"></a>
## `plm_get_num_audio_streams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_num_audio_streams ( plm_t * self )
```

Получите количество audio stream (0--4)  указано в шапке системы.

**Нативный результат:** `int`.

**Форма вызова [`plm_get_num_audio_streams`](../video.lm2#L3981):**

```lm2
video\pl_mpeg\plm_get_num_audio_streams(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1070)

Источник: [pl_mpeg.h:352](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L352) · [pl_mpeg.h:354](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L354)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_num_audio_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L354)


<a id="method-capi_ffb63fc99d8ef8fa"></a>
## `plm_get_num_video_streams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_num_video_streams ( plm_t * self )
```

Получите количество видеопотоков (0--1)  указано в шапке системы.

**Нативный результат:** `int`.

**Форма вызова [`plm_get_num_video_streams`](../video.lm2#L3987):**

```lm2
video\pl_mpeg\plm_get_num_video_streams(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1042)

Источник: [pl_mpeg.h:329](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L329) · [pl_mpeg.h:331](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L331)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_num_video_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L331)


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

**Форма вызова [`plm_get_pixel_aspect_ratio`](../video.lm2#L3948):**

```lm2
video\pl_mpeg\plm_get_pixel_aspect_ratio(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1064)

Источник: [pl_mpeg.h:338](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L338)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_pixel_aspect_ratio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L338)


<a id="method-capi_785bb36ad875df54"></a>
## `plm_get_samplerate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_samplerate ( plm_t * self )
```

Получите частоту дискретизации audio stream в сэмплах в секунду.

**Нативный результат:** `int`.

**Форма вызова [`plm_get_samplerate`](../video.lm2#L3993):**

```lm2
video\pl_mpeg\plm_get_samplerate(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1074)

Источник: [pl_mpeg.h:362](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L362) · [pl_mpeg.h:364](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L364)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_samplerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L364)


<a id="method-capi_872744fe18a24380"></a>
## `plm_get_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `double`.

```c
double plm_get_time ( plm_t * self )
```

Получите текущее внутреннее время в секундах.

**Нативный результат:** `double`.

**Форма вызова [`plm_get_time`](../video.lm2#L3954):**

```lm2
video\pl_mpeg\plm_get_time(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1088)

Источник: [pl_mpeg.h:376](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L376) · [pl_mpeg.h:378](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L378)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L378)


<a id="method-capi_f52200e7db50ceb2"></a>
## `plm_get_video_enabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_video_enabled ( plm_t * self )
```

Получите или установите, включено ли декодирование видео. По умолчанию TRUE.

**Нативный результат:** `int`.

**Форма вызова [`plm_get_video_enabled`](../video.lm2#L3999):**

```lm2
video\pl_mpeg\plm_get_video_enabled(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1025)

Источник: [pl_mpeg.h:323](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L323) · [pl_mpeg.h:325](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L325)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_video_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L325)


<a id="method-capi_8f743c3fad5bb492"></a>
## `plm_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_get_width ( plm_t * self )
```

Получите ширину/высоту отображения видеопотока.

**Нативный результат:** `int`.

**Форма вызова [`plm_get_width`](../video.lm2#L4005):**

```lm2
video\pl_mpeg\plm_get_width(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1046)

Источник: [pl_mpeg.h:334](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L334) · [pl_mpeg.h:336](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L336)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_width](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L336)


<a id="method-capi_e77be6bab6615cb1"></a>
## `plm_has_ended`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_has_ended ( plm_t * self )
```

Узнайте, закончился ли файл. Если цикл включен, он всегда будет возвращать FALSE.

**Нативный результат:** `int`.

**Форма вызова [`plm_has_ended`](../video.lm2#L4011):**

```lm2
video\pl_mpeg\plm_has_ended(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1118)

Источник: [pl_mpeg.h:397](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L397) · [pl_mpeg.h:400](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L400)


<a id="method-capi_c1b3a46a4f36eec3"></a>
## `plm_has_headers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

**Тип результата LMX:** `int`.

```c
int plm_has_headers ( plm_t * self )
```

Узнайте, есть ли у нас заголовки для всех доступных stream, и мы можем сообщить количество видео/audio stream, размеры видео, частоту кадров и частоту дискретизации звука. Это возвращает FALSE, если файл не является файлом MPEG-PS  или — если файл не используется в качестве источника — когда доступно недостаточно данных.

**Нативный результат:** `int`.

**Форма вызова [`plm_has_headers`](../video.lm2#L4019):**

```lm2
video\pl_mpeg\plm_has_headers(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-970)

Источник: [pl_mpeg.h:299](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L299) · [pl_mpeg.h:305](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L305)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_has_headers](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L305)


<a id="method-capi_7bc68a7c90d49306"></a>
## `plm_probe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `probesize` | `size_t` | Максимальное число закодированных байтов для просмотра при обнаружении аудио- и видеопотоков. † |

**Тип результата LMX:** `int`.

```c
int plm_probe ( plm_t * self , size_t probesize )
```

Проверьте данные MPEG-PS , чтобы найти фактическое количество видео- и audio stream в buffer. Для некоторых файлов (например, VideoCD) это может быть более точным, чем просто чтение количества stream из заголовков. Это следует использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. При использовании с buffer динамической memory декодирование размера зонда будет пропущено! Необходимый размер зонда зависит от файлов, которые вы собираетесь читать. Обычно нескольких сотен KB должно быть достаточно, чтобы найти все stream. После этого используйте plm_get_num_{audio|video}_streams(), чтобы получить количество stream в файле. Возвращает TRUE, если в пределах размера зонда обнаружены какие-либо stream.

**Нативный результат:** `int`.

**Форма вызова [`plm_probe`](../video.lm2#L3563):**

```lm2
video\pl_mpeg\plm_probe(input_self input_probesize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-989)

Источник: [pl_mpeg.h:308](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L308) · [pl_mpeg.h:320](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L320)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_probe](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L320)


<a id="method-capi_f1c5281c45eeb337"></a>
## `plm_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |

```c
void plm_rewind ( plm_t * self )
```

Перемотать все buffer обратно в начало.

**Нативный результат:** `void`.

**Форма вызова [`plm_rewind`](../video.lm2#L4058):**

```lm2
video\pl_mpeg\plm_rewind(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1096)

Источник: [pl_mpeg.h:386](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L386) · [pl_mpeg.h:388](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L388)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L388)


<a id="method-capi_f2ba0036b618aae1"></a>
## `plm_seek`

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

Ищите указанное время, зажатое между 0 -- длительность. Это можно использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. Если seek_exact равен TRUE, будет выполнен поиск точного времени, в противном случае будет выполнен поиск последнего внутреннего frame непосредственно перед желаемым временем. Точный поиск может быть медленным, поскольку все frame до искомого должны быть декодированы поверх предыдущего внутреннего frame. Если поиск увенчается успехом, эта function вызовет video_decode_callback ровно один раз с целевым frame. Если звук включен, он также будет вызывать audio_decode_callback любое количество раз, пока audio_lead_time не будет удовлетворен. Возвращает TRUE, если поиск удался, или FALSE, если frame не найден.

**Нативный результат:** `int`.

**Форма вызова [`plm_seek`](../video.lm2#L3464):**

```lm2
video\pl_mpeg\plm_seek(input_self input_time input_seek_exact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1330)

Источник: [pl_mpeg.h:443](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L443) · [pl_mpeg.h:456](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L456)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_seek](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L456)


<a id="method-capi_14d9f1531c40c96c"></a>
## `plm_seek_frame`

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

Аналогично plm_seek(), но не вызывает video_decode_callback, audio_decode_callback  и не предпринимает никаких попыток синхронизации звука. Возвращает найденный frame или NULL, если frame не найден.

**Нативный результат:** `plm_frame_t *`.

**Форма вызова [`plm_seek_frame`](../video.lm2#L3479):**

```lm2
video\pl_mpeg\plm_seek_frame(input_self input_time input_seek_exact)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1275)

Источник: [pl_mpeg.h:459](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L459) · [pl_mpeg.h:463](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L463)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_seek_frame](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L463)


<a id="method-capi_977bdad319c83b6b"></a>
## `plm_set_audio_decode_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `fp` | `plm_audio_decode_callback` | Обработчик получения блоков декодированных PCM-отсчётов по мере воспроизведения. † |
| `user` | `@` | Контекст приложения, передаваемый установленному обработчику без изменения. † |

```c
void plm_set_audio_decode_callback ( plm_t * self , plm_audio_decode_callback fp , void * user )
```

Установите callback для декодированных аудиосэмплов, используемых с plm_decode(). Если callback не установлен, аудиоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

**Нативный результат:** `void`.

**Форма вызова [`plm_set_audio_decode_callback`](../video.lm2#L3532):**

```lm2
video\pl_mpeg\plm_set_audio_decode_callback(input_self input_fp input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1127)

Источник: [pl_mpeg.h:410](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L410) · [pl_mpeg.h:414](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L414)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_audio_decode_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L414)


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

**Форма вызова [`plm_set_audio_enabled`](../video.lm2#L3490):**

```lm2
video\pl_mpeg\plm_set_audio_enabled(input_self input_enabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1002)

Источник: [pl_mpeg.h:349](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L349)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_audio_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L349)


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

**Форма вызова [`plm_set_audio_lead_time`](../video.lm2#L3433):**

```lm2
video\pl_mpeg\plm_set_audio_lead_time(input_self input_lead_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1084)

Источник: [pl_mpeg.h:373](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L373)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_audio_lead_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L373)


<a id="method-capi_863a59573d2ce816"></a>
## `plm_set_audio_stream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `stream_index` | `int` | Индекс от 0 до 3, выбирающий декодируемый аудиопоток. † |

```c
void plm_set_audio_stream ( plm_t * self , int stream_index )
```

Установите желаемый audio stream (0--3). Default 0.

**Нативный результат:** `void`.

**Форма вызова [`plm_set_audio_stream`](../video.lm2#L3517):**

```lm2
video\pl_mpeg\plm_set_audio_stream(input_self input_stream_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1015)

Источник: [pl_mpeg.h:357](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L357) · [pl_mpeg.h:359](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L359)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_audio_stream](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L359)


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

**Форма вызова [`plm_set_loop`](../video.lm2#L3506):**

```lm2
video\pl_mpeg\plm_set_loop(input_self input_loop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1114)

Источник: [pl_mpeg.h:394](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L394)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_loop](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L394)


<a id="method-capi_f3f3fd7d4a3f17e4"></a>
## `plm_set_video_decode_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_t` | Декодер программного потока MPEG, объединяющий декодирование видео и аудио. † |
| `fp` | `plm_video_decode_callback` | Обработчик получения декодированных видеокадров по мере воспроизведения. † |
| `user` | `@` | Контекст приложения, передаваемый установленному обработчику без изменения. † |

```c
void plm_set_video_decode_callback ( plm_t * self , plm_video_decode_callback fp , void * user )
```

Установите callback для декодированных видеокадров, используемых с помощью plm_decode(). Если callback не установлен, видеоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

**Нативный результат:** `void`.

**Форма вызова [`plm_set_video_decode_callback`](../video.lm2#L3547):**

```lm2
video\pl_mpeg\plm_set_video_decode_callback(input_self input_fp input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1122)

Источник: [pl_mpeg.h:403](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L403) · [pl_mpeg.h:407](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L407)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_video_decode_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L407)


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

**Форма вызова [`plm_set_video_enabled`](../video.lm2#L3496):**

```lm2
video\pl_mpeg\plm_set_video_enabled(input_self input_enabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1029)

Источник: [pl_mpeg.h:326](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L326)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_video_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L326)


<a id="method-capi_f49d2556caf8a110"></a>
## `plm_video_create_with_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Буфер входных байтов декодера или демультиплексора MPEG. † |
| `destroy_when_done` | `int` | Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер. † |

**Тип результата LMX:** `@plm_video_t`.

```c
plm_video_t * plm_video_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

---------------------------------------------------------------------------- plm_video public API Декодирование видеоданных MPEG1 ("mpeg1") в необработанные frame YCrCb

Создайте видеодекодер с plm_buffer в качестве источника.

**Нативный результат:** `plm_video_t *`.

**Форма вызова [`plm_video_create_with_buffer`](../video.lm2#L3284):**

```lm2
video\pl_mpeg\plm_video_create_with_buffer(input_buffer input_destroy_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2779)

Источник: [pl_mpeg.h:671](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L671) · [pl_mpeg.h:678](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L678)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L678)


<a id="method-capi_290974573333634c"></a>
## `plm_video_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `@plm_frame_t`.

```c
plm_frame_t * plm_video_decode ( plm_video_t * self )
```

Декодируйте и верните один frame видео и увеличьте внутреннее время на 1/частоту frame в секундах. Возвращенный frame_t действителен до следующего вызова plm_video_decode() или до уничтожения видеодекодера.

**Нативный результат:** `plm_frame_t *`.

**Форма вызова [`plm_video_decode`](../video.lm2#L4118):**

```lm2
video\pl_mpeg\plm_video_decode(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2855)

Источник: [pl_mpeg.h:733](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L733) · [pl_mpeg.h:737](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L737)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L737)


<a id="method-capi_82a6cf1cf026f9fe"></a>
## `plm_video_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

```c
void plm_video_destroy ( plm_video_t * self )
```

Уничтожьте видеодекодер и освободите все данные.

**Нативный результат:** `void`.

**Форма вызова [`plm_video_destroy`](../video.lm2#L4127):**

```lm2
video\pl_mpeg\plm_video_destroy(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2794)

Источник: [pl_mpeg.h:681](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L681) · [pl_mpeg.h:683](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L683)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L683)


<a id="method-capi_750e93cb9e6d0a73"></a>
## `plm_video_get_framerate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `double`.

```c
double plm_video_get_framerate ( plm_video_t * self )
```

Получите частоту frame в frame в секунду.

**Нативный результат:** `double`.

**Форма вызова [`plm_video_get_framerate`](../video.lm2#L4069):**

```lm2
video\pl_mpeg\plm_video_get_framerate(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2806)

Источник: [pl_mpeg.h:692](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L692) · [pl_mpeg.h:694](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L694)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_framerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L694)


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

**Форма вызова [`plm_video_get_height`](../video.lm2#L4089):**

```lm2
video\pl_mpeg\plm_video_get_height(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2824)

Источник: [pl_mpeg.h:701](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L701)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_height](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L701)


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

**Форма вызова [`plm_video_get_pixel_aspect_ratio`](../video.lm2#L4074):**

```lm2
video\pl_mpeg\plm_video_get_pixel_aspect_ratio(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2812)

Источник: [pl_mpeg.h:695](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L695)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_pixel_aspect_ratio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L695)


<a id="method-capi_c368a65c09b02a93"></a>
## `plm_video_get_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `double`.

```c
double plm_video_get_time ( plm_video_t * self )
```

Получите текущее внутреннее время в секундах.

**Нативный результат:** `double`.

**Форма вызова [`plm_video_get_time`](../video.lm2#L4080):**

```lm2
video\pl_mpeg\plm_video_get_time(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2834)

Источник: [pl_mpeg.h:711](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L711) · [pl_mpeg.h:713](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L713)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L713)


<a id="method-capi_5e7281fc5dd157e1"></a>
## `plm_video_get_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_video_get_width ( plm_video_t * self )
```

Получите ширину/высоту дисплея.

**Нативный результат:** `int`.

**Форма вызова [`plm_video_get_width`](../video.lm2#L4095):**

```lm2
video\pl_mpeg\plm_video_get_width(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2818)

Источник: [pl_mpeg.h:698](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L698) · [pl_mpeg.h:700](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L700)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_width](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L700)


<a id="method-capi_dd869313f41fc605"></a>
## `plm_video_has_ended`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_video_has_ended ( plm_video_t * self )
```

Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

**Нативный результат:** `int`.

**Форма вызова [`plm_video_has_ended`](../video.lm2#L4101):**

```lm2
video\pl_mpeg\plm_video_has_ended(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2851)

Источник: [pl_mpeg.h:728](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L728) · [pl_mpeg.h:730](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L730)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L730)


<a id="method-capi_2ce0c28e8a03479c"></a>
## `plm_video_has_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

**Тип результата LMX:** `int`.

```c
int plm_video_has_header ( plm_video_t * self )
```

Узнайте, был ли найден заголовок последовательности, и мы сможем точно сообщить о размерах и частоте кадров.

**Нативный результат:** `int`.

**Форма вызова [`plm_video_has_header`](../video.lm2#L4107):**

```lm2
video\pl_mpeg\plm_video_has_header(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2921)

Источник: [pl_mpeg.h:686](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L686) · [pl_mpeg.h:689](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L689)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_has_header](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L689)


<a id="method-capi_42fd88dd5c232240"></a>
## `plm_video_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |

```c
void plm_video_rewind ( plm_video_t * self )
```

Перемотка внутреннего buffer. См. plm_buffer_rewind().

**Нативный результат:** `void`.

**Форма вызова [`plm_video_rewind`](../video.lm2#L4133):**

```lm2
video\pl_mpeg\plm_video_rewind(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2843)

Источник: [pl_mpeg.h:723](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L723) · [pl_mpeg.h:725](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L725)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L725)


<a id="method-capi_ef8a04937f5a9069"></a>
## `plm_video_set_no_delay`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |
| `no_delay` | `int` | Ненулевое значение включает декодирование с малой задержкой при предположении, что видео не содержит B-кадров. † |

```c
void plm_video_set_no_delay ( plm_video_t * self , int no_delay )
```

Установите режим "no delay". Если этот параметр включен, декодер предполагает, что видео *не* содержит B-frame. Это полезно для уменьшения задержки при потоковой передаче. По умолчанию — FALSE.

**Нативный результат:** `void`.

**Форма вызова [`plm_video_set_no_delay`](../video.lm2#L3589):**

```lm2
video\pl_mpeg\plm_video_set_no_delay(input_self input_no_delay)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2830)

Источник: [pl_mpeg.h:704](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L704) · [pl_mpeg.h:708](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_set_no_delay](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L708)


<a id="method-capi_564dbdba3f98aa0b"></a>
## `plm_video_set_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@plm_video_t` | Состояние видеодекодера MPEG. † |
| `time` | `double` | Новая внутренняя временная отметка декодера в секундах. † |

```c
void plm_video_set_time ( plm_video_t * self , double time )
```

Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

**Нативный результат:** `void`.

**Форма вызова [`plm_video_set_time`](../video.lm2#L3576):**

```lm2
video\pl_mpeg\plm_video_set_time(input_self input_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pl_mpeg.h:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2838)

Источник: [pl_mpeg.h:716](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L716) · [pl_mpeg.h:720](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L720)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_set_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L720)
