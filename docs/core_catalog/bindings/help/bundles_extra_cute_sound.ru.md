# bundles_extra:cute_sound — справка по методам

Закреплённая версия исходников: `3.00`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

<a id="example"></a>
## Пример на LMX · `cs_get_channel_count`

Перед обработкой записи узнаем число звуковых каналов в загруженном источнике.

```lm2
MonoSource:
    const: recording :@audio.cute_sound\cs_audio_source_t
    return: int
    run:
        channels :int audio.cute_sound\cs_get_channel_count(recording)
        return: channels = 1
```

Монофоническая запись даёт один канал. Метод поможет выбрать обработку для одного канала.

[`cs_get_channel_count`](#method-capi_148441c4effa8003)

## Практические примеры

- [Загрузить WAV-источник без звукового устройства](#scenario-more_systems_cute_sound_wav)

## Примеры вызовов

[`cs_free_audio_source`](#worked-capi_03bdf989d069450c) · [`cs_init`](#worked-capi_4f9d26ab9acf7975) · [`cs_load_ogg`](#worked-capi_4ad2585d388c7fbc) · [`cs_set_global_pan`](#worked-capi_b76b4c8473298edc)

[`cs_sound_get_pan`](#worked-capi_2f4fc24a5d806b69) · [`cs_sound_get_pitch`](#worked-capi_36985fb4bc066506)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_1202d70e8bc15d9d"></a>
## `cs_error_as_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `cs_error_t` | Код ошибки аудиобиблиотеки, для которого запрашивается поясняющий текст. † |

**Тип результата LMX:** `const: @char`.

```c
const char * cs_error_as_string ( cs_error_t error )
```

**Нативный результат:** `const char *`.

**Форма вызова [`cs_error_as_string`](../audio.lm2#L902):**

```lm2
audio.cute_sound\cs_error_as_string(input_error)
```

**Реализация в заголовке:** [cute_sound.h:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-833) · [LMX adapter: audio.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-897)

Источник: [cute_sound.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-196) · [LMX adapter: audio.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-897)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_free_audio_source`](../audio.lm2#L1326):**

```lm2
audio.cute_sound\cs_free_audio_source(input_audio)
```

<a id="worked-capi_03bdf989d069450c"></a>
**Пример на LMX · `cs_free_audio_source`**

При закрытии сцены освободим звуковой ресурс один раз, даже если код завершения выполняется повторно.

```lm2
if: ownsSource
    audio.cute_sound\cs_free_audio_source(soundSource)
    ownsSource := 0
```

После первого вызова сцена больше не владеет источником. Если звук ещё воспроизводится, библиотека откладывает освобождение памяти.

**Реализация в заголовке:** [cute_sound.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1712) · [LMX adapter: audio.lm2:1322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1322)

Источник: [cute_sound.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-241) · [LMX adapter: audio.lm2:1322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1322)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_148441c4effa8003"></a>
## `cs_get_channel_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `const: @cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |

**Тип результата LMX:** `int`.

```c
int cs_get_channel_count ( const cs_audio_source_t * audio )
```

**Нативный результат:** `int`.

**Форма вызова [`cs_get_channel_count`](../audio.lm2#L1305):**

```lm2
audio.cute_sound\cs_get_channel_count(input_audio)
```

**Реализация в заголовке:** [cute_sound.h:1748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1748) · [LMX adapter: audio.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1299)

Источник: [cute_sound.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-272) · [LMX adapter: audio.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1299)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_a8e5ffa270ef66d6"></a>
## `cs_get_context_ptr`

Иногда полезно для махинаций с динамическими библиотеками.

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@`.

```c
void * cs_get_context_ptr ( )
```

**Нативный результат:** `void *`.

**Форма вызова `cs_get_context_ptr`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1506) · [Описание LMX: bundles_extra_cute_sound.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-72)

Источник: [cute_sound.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-215) · [Описание LMX: bundles_extra_cute_sound.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-72) · [cute_sound.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-218) · [Описание LMX: bundles_extra_cute_sound.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-72)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Реализация в заголовке:** [cute_sound.h:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2418) · [Описание LMX: bundles_extra_cute_sound.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-73)

Источник: [cute_sound.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-344) · [Описание LMX: bundles_extra_cute_sound.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-73)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Реализация в заголовке:** [cute_sound.h:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2428) · [Описание LMX: bundles_extra_cute_sound.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-74)

Источник: [cute_sound.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-347) · [Описание LMX: bundles_extra_cute_sound.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-74)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_ea9c8edf52ca843e"></a>
## `cs_get_sample_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `const: @cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |

**Тип результата LMX:** `int`.

```c
int cs_get_sample_count ( const cs_audio_source_t * audio )
```

**Нативный результат:** `int`.

**Форма вызова [`cs_get_sample_count`](../audio.lm2#L1311):**

```lm2
audio.cute_sound\cs_get_sample_count(input_audio)
```

**Реализация в заголовке:** [cute_sound.h:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1743) · [LMX adapter: audio.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1299)

Источник: [cute_sound.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-271) · [LMX adapter: audio.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1299)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_702e3d9a649549bb"></a>
## `cs_get_sample_rate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `audio` | `const: @cs_audio_source_t` | Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации. † |

**Тип результата LMX:** `int`.

```c
int cs_get_sample_rate ( const cs_audio_source_t * audio )
```

**Нативный результат:** `int`.

**Форма вызова [`cs_get_sample_rate`](../audio.lm2#L1317):**

```lm2
audio.cute_sound\cs_get_sample_rate(input_audio)
```

**Реализация в заголовке:** [cute_sound.h:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1738) · [LMX adapter: audio.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1299)

Источник: [cute_sound.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-270) · [LMX adapter: audio.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1299)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_4f9d26ab9acf7975"></a>
## `cs_init`

play_frequency_in_Hz зависит от ваших аудиофайлов, 44100 является типичным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `play_frequency_in_Hz` | `uint` | Частота дискретизации выходного воспроизведения в герцах. † |
| `user_allocator_context` | `@` | Пользовательский контекст, передаваемый выделителю памяти для звука. † |

**Тип результата LMX:** `cs_error_t`.

```c
cs_error_t cs_init ( unsigned play_frequency_in_Hz , void * user_allocator_context )
```

**Нативный результат:** `cs_error_t`.

**Форма вызова [`cs_init`](../audio.lm2#L1252):**

```lm2
audio.cute_sound\cs_init(input_play_frequency_in_Hz input_user_allocator_context)
```

<a id="worked-capi_4f9d26ab9acf7975"></a>
**Пример на LMX · `cs_init`**

Соберём входные данные для `cs_init` в одном описании метода.

```lm2
ReadCsInit:
    play_frequency_in_Hz :uint
    user_allocator_context :@
    return: audio.cute_sound\cs_error_t
    run:
        return: audio.cute_sound\cs_init(play_frequency_in_Hz user_allocator_context)
```

При вызове `run` получим значение типа `cs_error_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [cute_sound.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-996) · [LMX adapter: audio.lm2:1244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1244)

Источник: [cute_sound.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-201) · [LMX adapter: audio.lm2:1244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1244) · [cute_sound.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-204) · [LMX adapter: audio.lm2:1244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1244)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_4ad2585d388c7fbc"></a>
## `cs_load_ogg`

Если stb_vorbis был включен *до* cute_sound, создайте несколько function для работы с файлами OGG.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_ogg ( const char * path , cs_error_t * err )
```

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_load_ogg`](../audio.lm2#L1041):**

```lm2
audio.cute_sound\cs_load_ogg(input_path input_err)
```

<a id="worked-capi_4ad2585d388c7fbc"></a>
**Пример на LMX · `cs_load_ogg`**

Сохраним адрес, возвращённый `cs_load_ogg`, и проверим его перед обращением к данным.

```lm2
address :@audio.cute_sound\cs_audio_source_t audio.cute_sound\cs_load_ogg(path err)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [cute_sound.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1872) · [LMX adapter: audio.lm2:1033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033)

Источник: [cute_sound.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-243) · [LMX adapter: audio.lm2:1033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033) · [cute_sound.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-247) · [LMX adapter: audio.lm2:1033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_9b6f2eef056c4204"></a>
## `cs_load_ogg_rw`

Предоставляет возможность использовать cs_load_ogg с object SDL_RWops.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@SDL_RWops` | Объект входного потока SDL для чтения закодированного звукового файла. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_ogg_rw ( SDL_RWops * rw , cs_error_t * err )
```

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_load_ogg_rw`](../audio.lm2#L1192):**

```lm2
audio.cute_sound\cs_load_ogg_rw(input_rw input_err)
```

**Реализация в заголовке:** [cute_sound.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1884) · [LMX adapter: audio.lm2:1184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1184)

Источник: [cute_sound.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-260) · [LMX adapter: audio.lm2:1184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1184) · [cute_sound.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-261) · [LMX adapter: audio.lm2:1184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1184)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_0e9a258fd43788d6"></a>
## `cs_load_wav`

Загрузите файл WAV с диска или memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_wav ( const char * path , cs_error_t * err )
```

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_load_wav`](../audio.lm2#L1048):**

```lm2
audio.cute_sound\cs_load_wav(input_path input_err)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Поддерживаемые format WAV:
- PCM 8-bit без знака
- PCM 16-bit подписан
- PCM 24-bit подписан
- PCM 32-bit подписан
- IEEE float 32-bit
- IEEE float 64-bit

Поддерживаются только конфигурации моно- и стереоканалов.

</details>

**Реализация в заголовке:** [cute_sound.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1573) · [LMX adapter: audio.lm2:1033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033)

Источник: [cute_sound.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-226) · [LMX adapter: audio.lm2:1033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033) · [cute_sound.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-239) · [LMX adapter: audio.lm2:1033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_1bd191ee30ad090b"></a>
## `cs_load_wav_rw`

Предоставляет возможность использовать cs_load_wav с object SDL_RWops.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@SDL_RWops` | Объект входного потока SDL для чтения закодированного звукового файла. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_wav_rw ( SDL_RWops * context , cs_error_t * err )
```

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_load_wav_rw`](../audio.lm2#L1180):**

```lm2
audio.cute_sound\cs_load_wav_rw(input_context input_err)
```

**Реализация в заголовке:** [cute_sound.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1783) · [LMX adapter: audio.lm2:1172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1172)

Источник: [cute_sound.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-255) · [LMX adapter: audio.lm2:1172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1172) · [cute_sound.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-256) · [LMX adapter: audio.lm2:1172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1172)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_music_crossfade`](../audio.lm2#L1217):**

```lm2
audio.cute_sound\cs_music_crossfade(input_audio input_cross_fade_time)
```

**Реализация в заголовке:** [cute_sound.h:2170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2170) · [LMX adapter: audio.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1210)

Источник: [cute_sound.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-285) · [LMX adapter: audio.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1210)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Реализация в заголовке:** [cute_sound.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2241) · [Описание LMX: bundles_extra_cute_sound.lmx:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-131)

Источник: [cute_sound.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-286) · [Описание LMX: bundles_extra_cute_sound.lmx:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-131)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_7dc688770ee49b7b"></a>
## `cs_music_pause`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void cs_music_pause ( )
```

**Нативный результат:** `void`.

**Форма вызова `cs_music_pause`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2075) · [Описание LMX: bundles_extra_cute_sound.lmx:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-132)

Источник: [cute_sound.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-279) · [Описание LMX: bundles_extra_cute_sound.lmx:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-132)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_music_play`](../audio.lm2#L1227):**

```lm2
audio.cute_sound\cs_music_play(input_audio input_fade_in_time)
```

**Реализация в заголовке:** [cute_sound.h:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1965) · [LMX adapter: audio.lm2:1221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1221)

Источник: [cute_sound.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-277) · [LMX adapter: audio.lm2:1221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1221)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_3ea1f11521777fe6"></a>
## `cs_music_resume`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void cs_music_resume ( )
```

**Нативный результат:** `void`.

**Форма вызова `cs_music_resume`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2085) · [Описание LMX: bundles_extra_cute_sound.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-134)

Источник: [cute_sound.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-280) · [Описание LMX: bundles_extra_cute_sound.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-134)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_music_set_loop`](../audio.lm2#L1269):**

```lm2
audio.cute_sound\cs_music_set_loop(input_true_to_loop)
```

**Реализация в заголовке:** [cute_sound.h:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2068) · [LMX adapter: audio.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1265)

Источник: [cute_sound.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-283) · [LMX adapter: audio.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1265)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_music_set_pitch`](../audio.lm2#L1010):**

```lm2
audio.cute_sound\cs_music_set_pitch(input_pitch)
```

**Реализация в заголовке:** [cute_sound.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2061) · [LMX adapter: audio.lm2:1006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1006)

Источник: [cute_sound.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-282) · [LMX adapter: audio.lm2:1006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1006)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_music_set_time`](../audio.lm2#L976):**

```lm2
audio.cute_sound\cs_music_set_time(input_time_in_seconds)
```

**Реализация в заголовке:** [cute_sound.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2247) · [LMX adapter: audio.lm2:971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-971)

Источник: [cute_sound.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-287) · [LMX adapter: audio.lm2:971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-971)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_music_set_volume`](../audio.lm2#L1018):**

```lm2
audio.cute_sound\cs_music_set_volume(input_volume_0_to_1)
```

**Реализация в заголовке:** [cute_sound.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2053) · [LMX adapter: audio.lm2:1014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1014)

Источник: [cute_sound.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-281) · [LMX adapter: audio.lm2:1014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1014)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_music_stop`](../audio.lm2#L994):**

```lm2
audio.cute_sound\cs_music_stop(input_fade_out_time)
```

**Реализация в заголовке:** [cute_sound.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1985) · [LMX adapter: audio.lm2:990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-990)

Источник: [cute_sound.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-278) · [LMX adapter: audio.lm2:990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-990)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_music_switch_to`](../audio.lm2#L1239):**

```lm2
audio.cute_sound\cs_music_switch_to(input_audio input_fade_out_time input_fade_in_time)
```

**Реализация в заголовке:** [cute_sound.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2093) · [LMX adapter: audio.lm2:1232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1232)

Источник: [cute_sound.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-284) · [LMX adapter: audio.lm2:1232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1232)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_a66f3012e1470771"></a>
## `cs_on_music_finished_callback`

Настройте callback, когда текущая песня завершает воспроизведение. Это будет вызвано из thread микшера, а это значит, что вам придется иметь дело с многопоточным callback, если вы создали отдельный thread микширования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `on_finish` | `cs_on_music_finished_callback_on_finish_callback` | Обработчик, вызываемый микшером после завершения текущей музыки. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику завершения звука. † |

```c
void cs_on_music_finished_callback ( void ( * on_finish ) ( void * ) , void * udata )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_on_music_finished_callback`](../audio.lm2#L1083):**

```lm2
audio.cute_sound\cs_on_music_finished_callback(input_on_finish input_udata)
```

**Реализация в заголовке:** [cute_sound.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2289) · [LMX adapter: audio.lm2:1075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1075)

Источник: [cute_sound.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-316) · [LMX adapter: audio.lm2:1075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1075) · [cute_sound.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-321) · [LMX adapter: audio.lm2:1075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1075)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_4a6010a2557833bc"></a>
## `cs_on_sound_finished_callback`

Настройте callback по окончании воспроизведения звука. Это будет вызвано из thread микшера, а это значит, что вам придется иметь дело с многопоточным callback, если вы создали отдельный thread микширования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `on_finish` | `cs_on_sound_finished_callback_on_finish_callback` | Обработчик, вызываемый микшером с идентификатором завершившегося звука. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику завершения звука. † |

```c
void cs_on_sound_finished_callback ( void ( * on_finish ) ( cs_playing_sound_t , void * ) , void * udata )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_on_sound_finished_callback`](../audio.lm2#L1097):**

```lm2
audio.cute_sound\cs_on_sound_finished_callback(input_on_finish input_udata)
```

**Реализация в заголовке:** [cute_sound.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2283) · [LMX adapter: audio.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1088)

Источник: [cute_sound.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-309) · [LMX adapter: audio.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1088) · [cute_sound.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-314) · [LMX adapter: audio.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1088)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_play_sound`](../audio.lm2#L1205):**

```lm2
audio.cute_sound\cs_play_sound(input_audio input_params)
```

**Реализация в заголовке:** [cute_sound.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2276) · [LMX adapter: audio.lm2:1197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1197)

Источник: [cute_sound.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-307) · [LMX adapter: audio.lm2:1197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1197)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_8168050afbc0dc42"></a>
## `cs_read_mem_ogg`

Если stb_vorbis был включен *до* cute_sound, создайте несколько function для работы с файлами OGG.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const: @` | Память с закодированным звуковым файлом Ogg либо WAV. † |
| `size` | `size_t` | Длина буфера закодированного звука в байтах. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_read_mem_ogg ( const void * memory , size_t size , cs_error_t * err )
```

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_read_mem_ogg`](../audio.lm2#L1063):**

```lm2
audio.cute_sound\cs_read_mem_ogg(input_memory input_size input_err)
```

**Реализация в заголовке:** [cute_sound.h:1799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1799) · [LMX adapter: audio.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053)

Источник: [cute_sound.h:1795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1795) · [LMX adapter: audio.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053) · [cute_sound.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-248) · [LMX adapter: audio.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_f27bdb9f5215efae"></a>
## `cs_read_mem_wav`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const: @` | Память с закодированным звуковым файлом Ogg либо WAV. † |
| `size` | `size_t` | Длина буфера закодированного звука в байтах. † |
| `err` | `@cs_error_t` | Принимает код ошибки, объясняющий неудачу загрузки звука. † |

**Тип результата LMX:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_read_mem_wav ( const void * memory , size_t size , cs_error_t * err )
```

**Нативный результат:** `cs_audio_source_t *`.

**Форма вызова [`cs_read_mem_wav`](../audio.lm2#L1070):**

```lm2
audio.cute_sound\cs_read_mem_wav(input_memory input_size input_err)
```

**Реализация в заголовке:** [cute_sound.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1592) · [LMX adapter: audio.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053)

Источник: [cute_sound.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-240) · [LMX adapter: audio.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="scenario-more_systems_cute_sound_wav"></a>
**Загрузить WAV-источник без звукового устройства**

Прочитаем из памяти WAV с четырьмя монофоническими отсчётами. Загрузка источника отдельно от воспроизведения позволяет подготовить звук заранее.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/bundles_extra_cute_sound.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsCuteSoundWav:
    return: int
    run:
        error :audio.cute_sound\cs_error_t
        source :@audio.cute_sound\cs_audio_source_t audio.cute_sound\cs_read_mem_wav(@(more_systems_media.SystemsFixtures\wav[0]) length(more_systems_media.SystemsFixtures\wav) @error)
        standard.assert(source != 0 && error = bundles_extra_cute_sound.CUTE_SOUND_ERROR_NONE())
        standard.assert(audio.cute_sound\cs_get_sample_rate(source) = 8000 && audio.cute_sound\cs_get_channel_count(source) = 1)
        standard.assert(audio.cute_sound\cs_get_sample_count(source) = 4)
        audio.cute_sound\cs_free_audio_source(source)
        standard.assert(audio.cute_sound\cs_read_mem_wav(@(more_systems_media.SystemsFixtures\wav[0]) 8 @error) = 0)
        standard.assert(error = bundles_extra_cute_sound.CUTE_SOUND_ERROR_THE_FILE_IS_NOT_A_WAV_FILE())
        standard.puts("cute_sound source: 8000 Hz, mono, 4 samples")
        return: 0
```

Источник сообщает частоту 8000 Гц, один канал и четыре отсчёта. Обрезанный заголовок отвергается; успешный источник освобождается без запуска устройства.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`cs_set_context_ptr`](../audio.lm2#L1286):**

```lm2
audio.cute_sound\cs_set_context_ptr(input_ctx)
```

**Реализация в заголовке:** [cute_sound.h:1511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1511) · [LMX adapter: audio.lm2:1282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1282)

Источник: [cute_sound.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-219) · [LMX adapter: audio.lm2:1282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1282)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_set_global_context`](../audio.lm2#L1278):**

```lm2
audio.cute_sound\cs_set_global_context(input_context)
```

**Реализация в заголовке:** [cute_sound.h:2423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2423) · [LMX adapter: audio.lm2:1274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1274)

Источник: [cute_sound.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-345) · [LMX adapter: audio.lm2:1274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1274)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_set_global_pan`](../audio.lm2#L1002):**

```lm2
audio.cute_sound\cs_set_global_pan(input_pan_0_to_1)
```

<a id="worked-capi_b76b4c8473298edc"></a>
**Пример на LMX · `cs_set_global_pan`**

Поместим звук в центр стереополя.

```lm2
float:
    left := 0.0, right := 1.0
audio.cute_sound\cs_set_global_pan((left + right) / 2.0)
```

Положение 0,5 находится посередине между левым и правым краем.

**Реализация в заголовке:** [cute_sound.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1160) · [LMX adapter: audio.lm2:998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-998)

Источник: [cute_sound.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-212) · [LMX adapter: audio.lm2:998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-998)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_set_global_pause`](../audio.lm2#L1261):**

```lm2
audio.cute_sound\cs_set_global_pause(input_true_for_paused)
```

**Реализация в заголовке:** [cute_sound.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1167) · [LMX adapter: audio.lm2:1257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1257)

Источник: [cute_sound.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-213) · [LMX adapter: audio.lm2:1257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1257)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_set_global_user_allocator_context`](../audio.lm2#L1294):**

```lm2
audio.cute_sound\cs_set_global_user_allocator_context(input_user_allocator_context)
```

**Реализация в заголовке:** [cute_sound.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:1290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1290)

Источник: [cute_sound.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-348) · [LMX adapter: audio.lm2:1290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1290)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_set_global_volume`](../audio.lm2#L1023):**

```lm2
audio.cute_sound\cs_set_global_volume(input_volume_0_to_1)
```

**Реализация в заголовке:** [cute_sound.h:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1154) · [LMX adapter: audio.lm2:1014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1014)

Источник: [cute_sound.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-211) · [LMX adapter: audio.lm2:1014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1014)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_set_playing_sounds_volume`](../audio.lm2#L1028):**

```lm2
audio.cute_sound\cs_set_playing_sounds_volume(input_volume_0_to_1)
```

**Реализация в заголовке:** [cute_sound.h:2400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2400) · [LMX adapter: audio.lm2:1014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1014)

Источник: [cute_sound.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-338) · [LMX adapter: audio.lm2:1014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1014)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_fb6989d73ee1817e"></a>
## `cs_shutdown`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void cs_shutdown ( )
```

**Нативный результат:** `void`.

**Форма вызова `cs_shutdown`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1033) · [Описание LMX: bundles_extra_cute_sound.lmx:168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-168)

Источник: [cute_sound.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-205) · [Описание LMX: bundles_extra_cute_sound.lmx:168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-168)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_get_is_looped`](../audio.lm2#L945):**

```lm2
audio.cute_sound\cs_sound_get_is_looped(input_sound)
```

**Реализация в заголовке:** [cute_sound.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2309) · [LMX adapter: audio.lm2:939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-939)

Источник: [cute_sound.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-325) · [LMX adapter: audio.lm2:939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-939)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_get_is_paused`](../audio.lm2#L951):**

```lm2
audio.cute_sound\cs_sound_get_is_paused(input_sound)
```

**Реализация в заголовке:** [cute_sound.h:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2302) · [LMX adapter: audio.lm2:939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-939)

Источник: [cute_sound.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-324) · [LMX adapter: audio.lm2:939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-939)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_get_pan`](../audio.lm2#L923):**

```lm2
audio.cute_sound\cs_sound_get_pan(input_sound)
```

<a id="worked-capi_2f4fc24a5d806b69"></a>
**Пример на LMX · `cs_sound_get_pan`**

Измерим отклонение результата `cs_sound_get_pan` от опорного значения `reference`.

```lm2
float:
    observed := audio.cute_sound\cs_sound_get_pan(sound)
    difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация в заголовке:** [cute_sound.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2330) · [LMX adapter: audio.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-917)

Источник: [cute_sound.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-328) · [LMX adapter: audio.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-917)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_get_pitch`](../audio.lm2#L929):**

```lm2
audio.cute_sound\cs_sound_get_pitch(input_sound)
```

<a id="worked-capi_36985fb4bc066506"></a>
**Пример на LMX · `cs_sound_get_pitch`**

Измерим отклонение результата `cs_sound_get_pitch` от опорного значения `reference`.

```lm2
float:
    observed := audio.cute_sound\cs_sound_get_pitch(sound)
    difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация в заголовке:** [cute_sound.h:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2323) · [LMX adapter: audio.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-917)

Источник: [cute_sound.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-327) · [LMX adapter: audio.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-917)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_get_time`](../audio.lm2#L913):**

```lm2
audio.cute_sound\cs_sound_get_time(input_sound)
```

**Реализация в заголовке:** [cute_sound.h:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2337) · [LMX adapter: audio.lm2:907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-907)

Источник: [cute_sound.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-329) · [LMX adapter: audio.lm2:907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-907)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_get_volume`](../audio.lm2#L935):**

```lm2
audio.cute_sound\cs_sound_get_volume(input_sound)
```

**Реализация в заголовке:** [cute_sound.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2316) · [LMX adapter: audio.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-917)

Источник: [cute_sound.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-326) · [LMX adapter: audio.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-917)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_is_active`](../audio.lm2#L957):**

```lm2
audio.cute_sound\cs_sound_is_active(input_sound)
```

**Реализация в заголовке:** [cute_sound.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2295) · [LMX adapter: audio.lm2:939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-939)

Источник: [cute_sound.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-323) · [LMX adapter: audio.lm2:939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-939)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Реализация в заголовке:** [cute_sound.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2259) · [Описание LMX: bundles_extra_cute_sound.lmx:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-176)

Источник: [cute_sound.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-305) · [Описание LMX: bundles_extra_cute_sound.lmx:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-176)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_set_is_looped`](../audio.lm2#L1156):**

```lm2
audio.cute_sound\cs_sound_set_is_looped(input_sound input_true_for_looped)
```

**Реализация в заголовке:** [cute_sound.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2351) · [LMX adapter: audio.lm2:1149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1149)

Источник: [cute_sound.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-331) · [LMX adapter: audio.lm2:1149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1149)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_set_is_paused`](../audio.lm2#L1167):**

```lm2
audio.cute_sound\cs_sound_set_is_paused(input_sound input_true_for_paused)
```

**Реализация в заголовке:** [cute_sound.h:2344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2344) · [LMX adapter: audio.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1160)

Источник: [cute_sound.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-330) · [LMX adapter: audio.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1160)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_set_pan`](../audio.lm2#L1122):**

```lm2
audio.cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
```

**Реализация в заголовке:** [cute_sound.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2373) · [LMX adapter: audio.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1115)

Источник: [cute_sound.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-333) · [LMX adapter: audio.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1115)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_set_pitch`](../audio.lm2#L1133):**

```lm2
audio.cute_sound\cs_sound_set_pitch(input_sound input_pitch)
```

**Реализация в заголовке:** [cute_sound.h:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2366) · [LMX adapter: audio.lm2:1126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1126)

Источник: [cute_sound.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-334) · [LMX adapter: audio.lm2:1126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1126)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_set_time`](../audio.lm2#L1110):**

```lm2
audio.cute_sound\cs_sound_set_time(input_sound input_time_in_seconds)
```

**Реализация в заголовке:** [cute_sound.h:2383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2383) · [LMX adapter: audio.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1102)

Источник: [cute_sound.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-335) · [LMX adapter: audio.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1102)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_set_volume`](../audio.lm2#L1144):**

```lm2
audio.cute_sound\cs_sound_set_volume(input_sound input_volume_0_to_1)
```

**Реализация в заголовке:** [cute_sound.h:2358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2358) · [LMX adapter: audio.lm2:1137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1137)

Источник: [cute_sound.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-332) · [LMX adapter: audio.lm2:1137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1137)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`cs_sound_stop`](../audio.lm2#L966):**

```lm2
audio.cute_sound\cs_sound_stop(input_sound)
```

**Реализация в заголовке:** [cute_sound.h:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2393) · [LMX adapter: audio.lm2:961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-961)

Источник: [cute_sound.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-336) · [LMX adapter: audio.lm2:961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-961)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_5a40d38de1f7933b"></a>
## `cs_stop_all_playing_sounds`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void cs_stop_all_playing_sounds ( )
```

**Нативный результат:** `void`.

**Форма вызова `cs_stop_all_playing_sounds`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sound.h:2406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2406) · [Описание LMX: bundles_extra_cute_sound.lmx:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-184)

Источник: [cute_sound.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-339) · [Описание LMX: bundles_extra_cute_sound.lmx:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-184)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


<a id="method-capi_55d0ac352aafe132"></a>
## `cs_update`

Вызовите эту function один раз за игровой такт.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dt` | `float` | Время в секундах после предыдущего обновления для продвижения затуханий и переходов музыки. † |

```c
void cs_update ( float dt )
```

**Нативный результат:** `void`.

**Форма вызова [`cs_update`](../audio.lm2#L986):**

```lm2
audio.cute_sound\cs_update(input_dt)
```

**Реализация в заголовке:** [cute_sound.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1070) · [LMX adapter: audio.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-981)

Источник: [cute_sound.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-207) · [LMX adapter: audio.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-981) · [cute_sound.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-210) · [LMX adapter: audio.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-981)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)
