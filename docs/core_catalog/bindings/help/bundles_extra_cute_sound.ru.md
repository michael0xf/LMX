# bundles_extra:cute_sound — справка по методам

Закреплённая версия исходников: `3.00`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_1202d70e8bc15d9d"></a>
## `cs_error_as_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `cs_error_t` | Код ошибки аудиобиблиотеки, для которого запрашивается поясняющий текст. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * cs_error_as_string ( cs_error_t error )
```

**Нативный результат:** `const char *`.

**Форма вызова [`cs_error_as_string`](../audio.lm2#L953):**

```lm2
audio\cute_sound\cs_error_as_string(input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-833)

Источник: [cute_sound.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L196)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_03bdf989d069450c"></a>
## `cs_free_audio_source`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |

```c
void cs_free_audio_source ( cs_audio_source_t * audio )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_free_audio_source`](../audio.lm2#L1398):**

```lm2
audio\cute_sound\cs_free_audio_source(input_audio)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1712)

Источник: [cute_sound.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L241)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_148441c4effa8003"></a>
## `cs_get_channel_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `@const_cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |

**Тип результата LMX:** `int`.

```c
int cs_get_channel_count ( const cs_audio_source_t * audio )
```

**Нативный результат:** `int`.

**Форма вызова [`cs_get_channel_count`](../audio.lm2#L1379):**

```lm2
audio\cute_sound\cs_get_channel_count(input_audio)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1748)

Источник: [cute_sound.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L272)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a8e5ffa270ef66d6"></a>
## `cs_get_context_ptr`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@`.

```c
void * cs_get_context_ptr ( )
```

Иногда полезно для махинаций с динамическими библиотеками.

**Нативный результат:** `void *`.

**Форма вызова `cs_get_context_ptr`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1506)

Источник: [cute_sound.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L215) · [cute_sound.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L218)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_47bce27fc57079dd"></a>
## `cs_get_global_context`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@`.

```c
void * cs_get_global_context ( )
```

**Нативный результат:** `void *`.

**Форма вызова `cs_get_global_context`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2418)

Источник: [cute_sound.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L344)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b2c2a06f20113d85"></a>
## `cs_get_global_user_allocator_context`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@`.

```c
void * cs_get_global_user_allocator_context ( )
```

**Нативный результат:** `void *`.

**Форма вызова `cs_get_global_user_allocator_context`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2428)

Источник: [cute_sound.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L347)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ea9c8edf52ca843e"></a>
## `cs_get_sample_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `@const_cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |

**Тип результата LMX:** `int`.

```c
int cs_get_sample_count ( const cs_audio_source_t * audio )
```

**Нативный результат:** `int`.

**Форма вызова [`cs_get_sample_count`](../audio.lm2#L1384):**

```lm2
audio\cute_sound\cs_get_sample_count(input_audio)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1743)

Источник: [cute_sound.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L271)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_702e3d9a649549bb"></a>
## `cs_get_sample_rate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `@const_cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |

**Тип результата LMX:** `int`.

```c
int cs_get_sample_rate ( const cs_audio_source_t * audio )
```

**Нативный результат:** `int`.

**Форма вызова [`cs_get_sample_rate`](../audio.lm2#L1389):**

```lm2
audio\cute_sound\cs_get_sample_rate(input_audio)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1738)

Источник: [cute_sound.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L270)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4f9d26ab9acf7975"></a>
## `cs_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `play_frequency_in_Hz` | `uint` | Частота дискретизации выходного воспроизведения в герцах. † |
| `user_allocator_context` | `@` | Пользовательский контекст, передаваемый выделителю памяти для звука. † |

**Тип результата LMX:** `cs_error_t`.

```c
cs_error_t cs_init ( unsigned play_frequency_in_Hz , void * user_allocator_context )
```

play_frequency_in_Hz зависит от ваших аудиофайлов, 44100 является типичным.

**Нативный результат:** `cs_error_t`.

**Форма вызова [`cs_init`](../audio.lm2#L1327):**

```lm2
audio\cute_sound\cs_init(input_play_frequency_in_Hz input_user_allocator_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-996)

Источник: [cute_sound.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L201) · [cute_sound.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L204)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4ad2585d388c7fbc"></a>
## `cs_load_ogg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_ogg ( const char * path , cs_error_t * err )
```

Если stb_vorbis был включен *до* cute_sound, создайте несколько function для работы с файлами OGG.

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_load_ogg`](../audio.lm2#L1124):**

```lm2
audio\cute_sound\cs_load_ogg(input_path input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1872)

Источник: [cute_sound.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L243) · [cute_sound.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L247)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b6f2eef056c4204"></a>
## `cs_load_ogg_rw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@SDL_RWops` | Объект входного потока SDL для чтения закодированного звукового файла. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_ogg_rw ( SDL_RWops * rw , cs_error_t * err )
```

Предоставляет возможность использовать cs_load_ogg с object SDL_RWops.

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_load_ogg_rw`](../audio.lm2#L1268):**

```lm2
audio\cute_sound\cs_load_ogg_rw(input_rw input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1884)

Источник: [cute_sound.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L260) · [cute_sound.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L261)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0e9a258fd43788d6"></a>
## `cs_load_wav`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_wav ( const char * path , cs_error_t * err )
```

Загрузите файл WAV с диска или memory.

Поддерживаемые format WAV:
- PCM 8-bit без знака
- PCM 16-bit подписан
- PCM 24-bit подписан
- PCM 32-bit подписан
- IEEE float 32-bit
- IEEE float 64-bit

Поддерживаются только конфигурации моно- и стереоканалов.

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_load_wav`](../audio.lm2#L1131):**

```lm2
audio\cute_sound\cs_load_wav(input_path input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1573)

Источник: [cute_sound.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L226) · [cute_sound.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L239)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1bd191ee30ad090b"></a>
## `cs_load_wav_rw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@SDL_RWops` | Объект входного потока SDL для чтения закодированного звукового файла. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_wav_rw ( SDL_RWops * context , cs_error_t * err )
```

Предоставляет возможность использовать cs_load_wav с object SDL_RWops.

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_load_wav_rw`](../audio.lm2#L1256):**

```lm2
audio\cute_sound\cs_load_wav_rw(input_context input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1783)

Источник: [cute_sound.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L255) · [cute_sound.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L256)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3d2529c4d22f8de7"></a>
## `cs_music_crossfade`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |
| `cross_fade_time` | `float` | Продолжительность в секундах одновременного затухания прежней и нарастания новой музыки. † |

```c
void cs_music_crossfade ( cs_audio_source_t * audio , float cross_fade_time )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_music_crossfade`](../audio.lm2#L1291):**

```lm2
audio\cute_sound\cs_music_crossfade(input_audio input_cross_fade_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2170)

Источник: [cute_sound.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L285)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e48951ff974beadc"></a>
## `cs_music_get_time`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `double`.

```c
double cs_music_get_time ( )
```

**Нативный результат:** `double`.

**Форма вызова `cs_music_get_time`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2241)

Источник: [cute_sound.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L286)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7dc688770ee49b7b"></a>
## `cs_music_pause`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void cs_music_pause ( )
```

**Нативный результат:** `void`.

**Форма вызова `cs_music_pause`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2075)

Источник: [cute_sound.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1cadecee0587ccb2"></a>
## `cs_music_play`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |
| `fade_in_time` | `float` | Продолжительность нарастания от тишины до громкости музыки в секундах. † |

```c
void cs_music_play ( cs_audio_source_t * audio , float fade_in_time )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_music_play`](../audio.lm2#L1301):**

```lm2
audio\cute_sound\cs_music_play(input_audio input_fade_in_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1965)

Источник: [cute_sound.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L277)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3ea1f11521777fe6"></a>
## `cs_music_resume`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void cs_music_resume ( )
```

**Нативный результат:** `void`.

**Форма вызова `cs_music_resume`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2085)

Источник: [cute_sound.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L280)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_89962fa106e38188"></a>
## `cs_music_set_loop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `true_to_loop` | `native_bool` | Истина повторяет звук после окончания, ложь воспроизводит его один раз. † |

```c
void cs_music_set_loop ( bool true_to_loop )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_music_set_loop`](../audio.lm2#L1344):**

```lm2
audio\cute_sound\cs_music_set_loop(input_true_to_loop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2068)

Источник: [cute_sound.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L283)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a56a5c3298250b45"></a>
## `cs_music_set_pitch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pitch` | `float` | Множитель скорости воспроизведения, управляющий высотой тона: 1 сохраняет исходную скорость. † |

```c
void cs_music_set_pitch ( float pitch )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_music_set_pitch`](../audio.lm2#L1093):**

```lm2
audio\cute_sound\cs_music_set_pitch(input_pitch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2061)

Источник: [cute_sound.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L282)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_eedff240b515718a"></a>
## `cs_music_set_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `time_in_seconds` | `double` | Позиция воспроизведения в секундах от начала звука. † |

**Тип результата LMX:** `cs_error_t`.

```c
cs_error_t cs_music_set_time ( double time_in_seconds )
```

**Нативный результат:** `cs_error_t`.

**Форма вызова [`cs_music_set_time`](../audio.lm2#L1059):**

```lm2
audio\cute_sound\cs_music_set_time(input_time_in_seconds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2247)

Источник: [cute_sound.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L287)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_503d3bc3f195349f"></a>
## `cs_music_set_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `volume_0_to_1` | `float` | Линейный уровень громкости от 0 для тишины до 1 для полной громкости. † |

```c
void cs_music_set_volume ( float volume_0_to_1 )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_music_set_volume`](../audio.lm2#L1101):**

```lm2
audio\cute_sound\cs_music_set_volume(input_volume_0_to_1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2053)

Источник: [cute_sound.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L281)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7c97e9ac89f1961f"></a>
## `cs_music_stop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fade_out_time` | `float` | Продолжительность затухания текущей громкости музыки до тишины в секундах. † |

```c
void cs_music_stop ( float fade_out_time )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_music_stop`](../audio.lm2#L1077):**

```lm2
audio\cute_sound\cs_music_stop(input_fade_out_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1985)

Источник: [cute_sound.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L278)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_33b3852c63e40e93"></a>
## `cs_music_switch_to`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |
| `fade_out_time` | `float` | Продолжительность затухания текущей громкости музыки до тишины в секундах. † |
| `fade_in_time` | `float` | Продолжительность нарастания от тишины до громкости музыки в секундах. † |

```c
void cs_music_switch_to ( cs_audio_source_t * audio , float fade_out_time , float fade_in_time )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_music_switch_to`](../audio.lm2#L1314):**

```lm2
audio\cute_sound\cs_music_switch_to(input_audio input_fade_out_time input_fade_in_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2093)

Источник: [cute_sound.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L284)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a66f3012e1470771"></a>
## `cs_on_music_finished_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `on_finish` | `cs_on_music_finished_callback_on_finish_callback` | Обработчик, вызываемый микшером после завершения текущей музыки. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику завершения звука. † |

```c
void cs_on_music_finished_callback ( void ( * on_finish ) ( void * ) , void * udata )
```

Настройте callback, когда текущая песня завершает воспроизведение. Это будет вызвано из thread микшера, а это значит, что вам придется иметь дело с многопоточным callback, если вы создали отдельный thread микширования.

**Нативный результат:** `void`.

**Форма вызова [`cs_on_music_finished_callback`](../audio.lm2#L1166):**

```lm2
audio\cute_sound\cs_on_music_finished_callback(input_on_finish input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2289)

Источник: [cute_sound.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L316) · [cute_sound.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L321)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4a6010a2557833bc"></a>
## `cs_on_sound_finished_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `on_finish` | `cs_on_sound_finished_callback_on_finish_callback` | Обработчик, вызываемый микшером с идентификатором завершившегося звука. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику завершения звука. † |

```c
void cs_on_sound_finished_callback ( void ( * on_finish ) ( cs_playing_sound_t , void * ) , void * udata )
```

Настройте callback по окончании воспроизведения звука. Это будет вызвано из thread микшера, а это значит, что вам придется иметь дело с многопоточным callback, если вы создали отдельный thread микширования.

**Нативный результат:** `void`.

**Форма вызова [`cs_on_sound_finished_callback`](../audio.lm2#L1179):**

```lm2
audio\cute_sound\cs_on_sound_finished_callback(input_on_finish input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2283)

Источник: [cute_sound.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L309) · [cute_sound.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L314)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_08bac8d509749d6c"></a>
## `cs_play_sound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |
| `params` | `cs_sound_params_t` | Начальные настройки звука: флаги паузы и повтора, громкость, панорама, высота тона и время начала в секундах. † |

**Тип результата LMX:** `cs_playing_sound_t`.

```c
cs_playing_sound_t cs_play_sound ( cs_audio_source_t * audio , cs_sound_params_t params )
```

**Нативный результат:** `cs_playing_sound_t`.

**Форма вызова [`cs_play_sound`](../audio.lm2#L1280):**

```lm2
audio\cute_sound\cs_play_sound(input_audio input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2276)

Источник: [cute_sound.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L307)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8168050afbc0dc42"></a>
## `cs_read_mem_ogg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const_void_ptr` | Память с закодированным звуковым файлом Ogg либо WAV. † |
| `size` | `size_t` | Длина буфера закодированного звука в байтах. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_read_mem_ogg ( const void * memory , size_t size , cs_error_t * err )
```

Если stb_vorbis был включен *до* cute_sound, создайте несколько function для работы с файлами OGG.

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_read_mem_ogg`](../audio.lm2#L1146):**

```lm2
audio\cute_sound\cs_read_mem_ogg(input_memory input_size input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1799)

Источник: [cute_sound.h:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L1795) · [cute_sound.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L248)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f27bdb9f5215efae"></a>
## `cs_read_mem_wav`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const_void_ptr` | Память с закодированным звуковым файлом Ogg либо WAV. † |
| `size` | `size_t` | Длина буфера закодированного звука в байтах. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_read_mem_wav ( const void * memory , size_t size , cs_error_t * err )
```

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_read_mem_wav`](../audio.lm2#L1153):**

```lm2
audio\cute_sound\cs_read_mem_wav(input_memory input_size input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1592)

Источник: [cute_sound.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L240)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a6eb0537847c77f5"></a>
## `cs_set_context_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@` | Контекст аудиобиблиотеки, содержащий действующий микшер и состояние воспроизведения. † |

```c
void cs_set_context_ptr ( void * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_set_context_ptr`](../audio.lm2#L1361):**

```lm2
audio\cute_sound\cs_set_context_ptr(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1511)

Источник: [cute_sound.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L219)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ffdbbd59267083d8"></a>
## `cs_set_global_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@` | Контекст аудиобиблиотеки, содержащий действующий микшер и состояние воспроизведения. † |

```c
void cs_set_global_context ( void * context )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_set_global_context`](../audio.lm2#L1353):**

```lm2
audio\cute_sound\cs_set_global_context(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2423)

Источник: [cute_sound.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L345)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b76b4c8473298edc"></a>
## `cs_set_global_pan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pan_0_to_1` | `float` | Стереоположение от 0 у левого динамика до 1 у правого, с центром в 0,5. † |

```c
void cs_set_global_pan ( float pan_0_to_1 )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_set_global_pan`](../audio.lm2#L1085):**

```lm2
audio\cute_sound\cs_set_global_pan(input_pan_0_to_1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1160)

Источник: [cute_sound.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L212)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0c9293dc712899c5"></a>
## `cs_set_global_pause`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `true_for_paused` | `native_bool` | Истина приостанавливает воспроизведение, ложь разрешает его продолжение. † |

```c
void cs_set_global_pause ( bool true_for_paused )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_set_global_pause`](../audio.lm2#L1336):**

```lm2
audio\cute_sound\cs_set_global_pause(input_true_for_paused)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1167)

Источник: [cute_sound.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L213)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a412059b43d1819c"></a>
## `cs_set_global_user_allocator_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_allocator_context` | `@` | Пользовательский контекст, передаваемый выделителю памяти для звука. † |

```c
void cs_set_global_user_allocator_context ( void * user_allocator_context )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_set_global_user_allocator_context`](../audio.lm2#L1369):**

```lm2
audio\cute_sound\cs_set_global_user_allocator_context(input_user_allocator_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2433)

Источник: [cute_sound.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L348)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a85adf3c5a826d5f"></a>
## `cs_set_global_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `volume_0_to_1` | `float` | Линейный уровень громкости от 0 для тишины до 1 для полной громкости. † |

```c
void cs_set_global_volume ( float volume_0_to_1 )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_set_global_volume`](../audio.lm2#L1106):**

```lm2
audio\cute_sound\cs_set_global_volume(input_volume_0_to_1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1154)

Источник: [cute_sound.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L211)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_957767f60272f4ab"></a>
## `cs_set_playing_sounds_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `volume_0_to_1` | `float` | Линейный уровень громкости от 0 для тишины до 1 для полной громкости. † |

```c
void cs_set_playing_sounds_volume ( float volume_0_to_1 )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_set_playing_sounds_volume`](../audio.lm2#L1111):**

```lm2
audio\cute_sound\cs_set_playing_sounds_volume(input_volume_0_to_1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2400)

Источник: [cute_sound.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L338)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fb6989d73ee1817e"></a>
## `cs_shutdown`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void cs_shutdown ( )
```

**Нативный результат:** `void`.

**Форма вызова `cs_shutdown`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1033)

Источник: [cute_sound.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_dd47d890ba72d688"></a>
## `cs_sound_get_is_looped`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |

**Тип результата LMX:** `native_bool`.

```c
bool cs_sound_get_is_looped ( cs_playing_sound_t sound )
```

**Нативный результат:** `bool`.

**Форма вызова [`cs_sound_get_is_looped`](../audio.lm2#L1021):**

```lm2
audio\cute_sound\cs_sound_get_is_looped(input_sound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2309)

Источник: [cute_sound.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L325)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7b5137610f41bcf7"></a>
## `cs_sound_get_is_paused`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |

**Тип результата LMX:** `native_bool`.

```c
bool cs_sound_get_is_paused ( cs_playing_sound_t sound )
```

**Нативный результат:** `bool`.

**Форма вызова [`cs_sound_get_is_paused`](../audio.lm2#L1026):**

```lm2
audio\cute_sound\cs_sound_get_is_paused(input_sound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2302)

Источник: [cute_sound.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L324)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2f4fc24a5d806b69"></a>
## `cs_sound_get_pan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |

**Тип результата LMX:** `float`.

```c
float cs_sound_get_pan ( cs_playing_sound_t sound )
```

**Нативный результат:** `float`.

**Форма вызова [`cs_sound_get_pan`](../audio.lm2#L1002):**

```lm2
audio\cute_sound\cs_sound_get_pan(input_sound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2330)

Источник: [cute_sound.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L328)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_36985fb4bc066506"></a>
## `cs_sound_get_pitch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |

**Тип результата LMX:** `float`.

```c
float cs_sound_get_pitch ( cs_playing_sound_t sound )
```

**Нативный результат:** `float`.

**Форма вызова [`cs_sound_get_pitch`](../audio.lm2#L1007):**

```lm2
audio\cute_sound\cs_sound_get_pitch(input_sound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2323)

Источник: [cute_sound.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L327)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6ba9e60f3882ef6f"></a>
## `cs_sound_get_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |

**Тип результата LMX:** `double`.

```c
double cs_sound_get_time ( cs_playing_sound_t sound )
```

**Нативный результат:** `double`.

**Форма вызова [`cs_sound_get_time`](../audio.lm2#L993):**

```lm2
audio\cute_sound\cs_sound_get_time(input_sound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2337)

Источник: [cute_sound.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L329)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_243b8a34509b5493"></a>
## `cs_sound_get_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |

**Тип результата LMX:** `float`.

```c
float cs_sound_get_volume ( cs_playing_sound_t sound )
```

**Нативный результат:** `float`.

**Форма вызова [`cs_sound_get_volume`](../audio.lm2#L1012):**

```lm2
audio\cute_sound\cs_sound_get_volume(input_sound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2316)

Источник: [cute_sound.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L326)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_767e52337702525b"></a>
## `cs_sound_is_active`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |

**Тип результата LMX:** `native_bool`.

```c
bool cs_sound_is_active ( cs_playing_sound_t sound )
```

**Нативный результат:** `bool`.

**Форма вызова [`cs_sound_is_active`](../audio.lm2#L1031):**

```lm2
audio\cute_sound\cs_sound_is_active(input_sound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2295)

Источник: [cute_sound.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L323)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c6f877a128719520"></a>
## `cs_sound_params_default`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cs_sound_params_t`.

```c
cs_sound_params_t cs_sound_params_default ( )
```

**Нативный результат:** `cs_sound_params_t`.

**Форма вызова `cs_sound_params_default`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2259)

Источник: [cute_sound.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_114943e2bcdfc1df"></a>
## `cs_sound_set_is_looped`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |
| `true_for_looped` | `native_bool` | Истина повторяет звук после окончания, ложь воспроизводит его один раз. † |

```c
void cs_sound_set_is_looped ( cs_playing_sound_t sound , bool true_for_looped )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_sound_set_is_looped`](../audio.lm2#L1233):**

```lm2
audio\cute_sound\cs_sound_set_is_looped(input_sound input_true_for_looped)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2351)

Источник: [cute_sound.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L331)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4f684c4067c483db"></a>
## `cs_sound_set_is_paused`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |
| `true_for_paused` | `native_bool` | Истина приостанавливает воспроизведение, ложь разрешает его продолжение. † |

```c
void cs_sound_set_is_paused ( cs_playing_sound_t sound , bool true_for_paused )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_sound_set_is_paused`](../audio.lm2#L1243):**

```lm2
audio\cute_sound\cs_sound_set_is_paused(input_sound input_true_for_paused)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2344)

Источник: [cute_sound.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_af8da3a693df7024"></a>
## `cs_sound_set_pan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |
| `pan_0_to_1` | `float` | Стереоположение от 0 у левого динамика до 1 у правого, с центром в 0,5. † |

```c
void cs_sound_set_pan ( cs_playing_sound_t sound , float pan_0_to_1 )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_sound_set_pan`](../audio.lm2#L1202):**

```lm2
audio\cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2373)

Источник: [cute_sound.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L333)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4fb33356b7fd8cd7"></a>
## `cs_sound_set_pitch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |
| `pitch` | `float` | Множитель скорости воспроизведения, управляющий высотой тона: 1 сохраняет исходную скорость. † |

```c
void cs_sound_set_pitch ( cs_playing_sound_t sound , float pitch )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_sound_set_pitch`](../audio.lm2#L1212):**

```lm2
audio\cute_sound\cs_sound_set_pitch(input_sound input_pitch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2366)

Источник: [cute_sound.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L334)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2fcbd5f51cd3a7be"></a>
## `cs_sound_set_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |
| `time_in_seconds` | `double` | Позиция воспроизведения в секундах от начала звука. † |

**Тип результата LMX:** `cs_error_t`.

```c
cs_error_t cs_sound_set_time ( cs_playing_sound_t sound , double time_in_seconds )
```

**Нативный результат:** `cs_error_t`.

**Форма вызова [`cs_sound_set_time`](../audio.lm2#L1191):**

```lm2
audio\cute_sound\cs_sound_set_time(input_sound input_time_in_seconds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2383)

Источник: [cute_sound.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L335)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_073e430a0248fa8b"></a>
## `cs_sound_set_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |
| `volume_0_to_1` | `float` | Линейный уровень громкости от 0 для тишины до 1 для полной громкости. † |

```c
void cs_sound_set_volume ( cs_playing_sound_t sound , float volume_0_to_1 )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_sound_set_volume`](../audio.lm2#L1222):**

```lm2
audio\cute_sound\cs_sound_set_volume(input_sound input_volume_0_to_1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2358)

Источник: [cute_sound.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L332)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_327f4aca1e1e9295"></a>
## `cs_sound_stop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника. † |

```c
void cs_sound_stop ( cs_playing_sound_t sound )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_sound_stop`](../audio.lm2#L1039):**

```lm2
audio\cute_sound\cs_sound_stop(input_sound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2393)

Источник: [cute_sound.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L336)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5a40d38de1f7933b"></a>
## `cs_stop_all_playing_sounds`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void cs_stop_all_playing_sounds ( )
```

**Нативный результат:** `void`.

**Форма вызова `cs_stop_all_playing_sounds`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2406)

Источник: [cute_sound.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L339)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_55d0ac352aafe132"></a>
## `cs_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dt` | `float` | Время в секундах после предыдущего обновления для продвижения затуханий и переходов музыки. † |

```c
void cs_update ( float dt )
```

Вызовите эту function один раз за игровой такт.

**Нативный результат:** `void`.

**Форма вызова [`cs_update`](../audio.lm2#L1069):**

```lm2
audio\cute_sound\cs_update(input_dt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sound.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1070)

Источник: [cute_sound.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L207) · [cute_sound.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)
