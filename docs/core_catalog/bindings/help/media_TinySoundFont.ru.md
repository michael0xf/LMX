# media:TinySoundFont — справка по методам

Закреплённая версия исходников: `header v0.9; pinned commit`. Лицензия: MIT (TinySoundFont); Zlib (TinyMidiLoader, встроен в tml.h).

<a id="example"></a>
## Пример на LMX · `tml_load_memory`

Для проигрывания музыки нужен список событий MIDI. Попробуем прочитать его через TinyMidiLoader из буфера с 14 нулевыми байтами.

```lm2
ReadMidiHeader:
    const: data :@
    return: @audio\TinySoundFont\TMLDEF_tml_message
    run:
        length :int 14
        return: audio\TinySoundFont\tml_load_memory(data length)
```

Без начальной метки `MThd` загрузчик возвращает пустой указатель. Событий для воспроизведения нет.

[`tml_load_memory`](#method-capi_8f224458342e90f4)

## Практические примеры

- [Прочитать длительность ноты из MIDI](#scenario-more_systems_midi_note_duration)

## Примеры вызовов

[`tml_load_filename`](#worked-capi_c493c7a42dd2b68f) · [`tsf_get_presetcount`](#worked-capi_1c8aa7870cef8a56)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_5afbbd2e0744d75a"></a>
## `tml_free`

Освободите всю memory связанного списка сообщений (также можно вызвать free() вручную)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tml_message` | Первое сообщение связного списка загруженных MIDI-событий с их временем и данными каналов. † |

**Тип результата LMX:** `TMLDEF_void`.

```c
TMLDEF void tml_free ( tml_message * f )
```

**Нативный результат:** `TMLDEF void`.

**Форма вызова [`tml_free`](../audio.lm2#L652):**

```lm2
audio\TinySoundFont\tml_free(input_f)
```

**Реализация в заголовке:** [tml.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-522) · [Адаптер LMX: audio.lm2:646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-646)

Источник: [tml.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-140) · [Адаптер LMX: audio.lm2:646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-646) · [tml.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-141) · [Адаптер LMX: audio.lm2:646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-646)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_4ad8a8d6d2152512"></a>
## `tml_get_info`

Получите информацию об этом загруженном файле MIDI, возвращает количество нот. NULL может быть передан для любого pointer выходного значения, если он не нужен. (т. е. 1, если используется канал 15, а не другой)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `first_message` | `@tml_message` | Первое сообщение связного списка загруженных MIDI-событий с их временем и данными каналов. † |
| `used_channels` | `@int` | Будет установлено количество каналов, воспроизводящих ноты. |
| `used_programs` | `@int` | Будет установлено количество используемых различных программ. |
| `total_notes` | `@int` | Будет установлено общее количество примечаний к сообщениям. |
| `time_first_note` | `@uint` | Будет установлено время первой заметки в сообщении. |
| `time_length` | `@uint` | Будет установлено общее время в миллисекундах. |

**Тип результата LMX:** `TMLDEF_int`.

```c
TMLDEF int tml_get_info ( tml_message * first_message , int * used_channels , int * used_programs , int * total_notes , unsigned int * time_first_note , unsigned int * time_length )
```

**Нативный результат:** `TMLDEF int`.

**Форма вызова [`tml_get_info`](../audio.lm2#L199):**

```lm2
audio\TinySoundFont\tml_get_info(input_first_message input_used_channels input_used_programs input_total_notes input_time_first_note input_time_length)
```

**Реализация в заголовке:** [tml.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-491) · [Адаптер LMX: audio.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-184)

Источник: [tml.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-127) · [Адаптер LMX: audio.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-184) · [tml.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-135) · [Адаптер LMX: audio.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-184)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7a84557756d9192b"></a>
## `tml_get_tempo_value`

Считайте значение темпа (микросекунды на четвертную ноту) из сообщения type TML_SET_TEMPO.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `set_tempo_message` | `@tml_message` | MIDI-сообщение изменения темпа, из которого читается число микросекунд на четвертную ноту. † |

**Тип результата LMX:** `TMLDEF_int`.

```c
TMLDEF int tml_get_tempo_value ( tml_message * set_tempo_message )
```

**Нативный результат:** `TMLDEF int`.

**Форма вызова [`tml_get_tempo_value`](../audio.lm2#L663):**

```lm2
audio\TinySoundFont\tml_get_tempo_value(input_set_tempo_message)
```

**Реализация в заголовке:** [tml.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-514) · [Адаптер LMX: audio.lm2:656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-656)

Источник: [tml.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-137) · [Адаптер LMX: audio.lm2:656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-656) · [tml.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-138) · [Адаптер LMX: audio.lm2:656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-656)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ddc63b9a40b06947"></a>
## `tml_load`

Общий method загрузки Midi с использованием приведенной выше structure stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@struct_tml_stream` | Входной MIDI-поток с обработчиком чтения байтов и пользовательским контекстом. † |

**Тип результата LMX:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load ( struct tml_stream * stream )
```

**Нативный результат:** `TMLDEF tml_message *`.

**Форма вызова [`tml_load`](../audio.lm2#L619):**

```lm2
audio\TinySoundFont\tml_load(input_stream)
```

**Реализация в заголовке:** [tml.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-384) · [Адаптер LMX: audio.lm2:613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-613)

Источник: [tml.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-153) · [Адаптер LMX: audio.lm2:613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-613) · [tml.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-154) · [Адаптер LMX: audio.lm2:613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-613)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_c493c7a42dd2b68f"></a>
## `tml_load_filename`

Непосредственно загрузите файл MIDI по пути к файлу .mid.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_filename ( const char * filename )
```

**Нативный результат:** `TMLDEF tml_message *`.

**Форма вызова [`tml_load_filename`](../audio.lm2#L104):**

```lm2
audio\TinySoundFont\tml_load_filename(input_filename)
```

<a id="worked-capi_c493c7a42dd2b68f"></a>
**Пример на LMX · `tml_load_filename`**

Сохраним адрес, возвращённый `tml_load_filename`, и проверим его перед обращением к данным.

```lm2
address :@audio\TinySoundFont\TMLDEF_tml_message audio\TinySoundFont\tml_load_filename(filename)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [tml.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-210) · [Адаптер LMX: audio.lm2:98](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-98)

Источник: [tml.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-120) · [Адаптер LMX: audio.lm2:98](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-98) · [tml.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-121) · [Адаптер LMX: audio.lm2:98](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-98)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_8f224458342e90f4"></a>
## `tml_load_memory`

Загрузите файл MIDI из блока memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Память, содержащая закодированный MIDI-файл. † |
| `size` | `int` | Число доступных байтов во входном файловом буфере. † |

**Тип результата LMX:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_memory ( const void * buffer , int size )
```

**Нативный результат:** `TMLDEF tml_message *`.

**Форма вызова [`tml_load_memory`](../audio.lm2#L127):**

```lm2
audio\TinySoundFont\tml_load_memory(input_buffer input_size)
```

**Реализация в заголовке:** [tml.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-229) · [Адаптер LMX: audio.lm2:119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-119)

Источник: [tml.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-124) · [Адаптер LMX: audio.lm2:119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-119) · [tml.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-125) · [Адаптер LMX: audio.lm2:119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-119)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

<a id="scenario-more_systems_midi_note_duration"></a>
**Прочитать длительность ноты из MIDI**

MIDI хранит события нот, а не звуковую волну. Загрузим одну ноту C4: включение в момент 0 и выключение через 96 делений при 96 делениях на четверть.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/media_TinySoundFont.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsMidiNoteDuration:
    return: int
    run:
        first :@audio\TinySoundFont\tml_message audio\TinySoundFont\tml_load_memory(@(SystemsFixtures\midi[0]) length(SystemsFixtures\midi))
        Standard\assert(first != 0 && first\type = TinySoundFontNative\TML_NOTE_ON() && first\time = 0)
        Standard\assert(first\data\bytes\first\key = 60 && first\data\bytes\second\velocity = 100)
        Standard\assert(first\next != 0 && first\next\type = TinySoundFontNative\TML_NOTE_OFF() && first\next\time = 500)
        Standard\assert(first\next\data\bytes\first\key = 60 && first\next\next = 0)
        int:
            channels := 0
            programs := 0
            notes := 0
        uint:
            start := 99
            duration := 0
        Standard\assert(audio\TinySoundFont\tml_get_info(first @channels @programs @notes @start @duration) = 1)
        Standard\assert(channels = 1 && notes = 1 && start = 0 && duration = 500)
        audio\TinySoundFont\tml_free(first)
        Standard\puts("MIDI: note 60 lasts 500 ms")
        return: 0
```

При стандартном темпе длительность равна 500 мс. Список содержит включение и выключение ноты 60; освобождается весь исходный список.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_89daeabab65789da"></a>
## `tml_load_tsf_stream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@struct_tsf_stream` | Входной поток с пользовательским контекстом и обработчиками чтения байтов и пропуска данных вперёд. † |

**Тип результата LMX:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_tsf_stream ( struct tsf_stream * stream )
```

**Нативный результат:** `TMLDEF tml_message *`.

**Форма вызова [`tml_load_tsf_stream`](../audio.lm2#L630):**

```lm2
audio\TinySoundFont\tml_load_tsf_stream(input_stream)
```

**Реализация в заголовке:** [tml.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-486) · [Адаптер LMX: audio.lm2:624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-624)

Источник: [tml.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-158) · [Адаптер LMX: audio.lm2:624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-624)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_f2e9ece13cafbdf3"></a>
## `tsf_active_voice_count`

Возвращает количество активных голосов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_active_voice_count ( tsf * f )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_active_voice_count`](../audio.lm2#L674):**

```lm2
audio\TinySoundFont\tsf_active_voice_count(input_f)
```

**Реализация в заголовке:** [tsf.h:1702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1702) · [Адаптер LMX: audio.lm2:668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-668)

Источник: [tsf.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-186) · [Адаптер LMX: audio.lm2:668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-668) · [tsf.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-187) · [Адаптер LMX: audio.lm2:668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-668)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_85175a4c92ab2315"></a>
## `tsf_bank_get_presetname`

Возвращает имя пресета по банку и номеру пресета.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `const: @tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `bank` | `int` | Номер инструментального банка SoundFont для выбора пресета. † |
| `preset_number` | `int` | Номер пресета внутри выбранного банка SoundFont. † |

**Тип результата LMX:** `@TSFDEF_const_char`.

```c
TSFDEF const char * tsf_bank_get_presetname ( const tsf * f , int bank , int preset_number )
```

**Нативный результат:** `TSFDEF const char *`.

**Форма вызова [`tsf_bank_get_presetname`](../audio.lm2#L179):**

```lm2
audio\TinySoundFont\tsf_bank_get_presetname(input_f input_bank input_preset_number)
```

**Реализация в заголовке:** [tsf.h:1523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1523) · [Адаптер LMX: audio.lm2:170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-170)

Источник: [tsf.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-113) · [Адаптер LMX: audio.lm2:170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-170) · [tsf.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-114) · [Адаптер LMX: audio.lm2:170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-170)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ffac70403c7a305e"></a>
## `tsf_bank_note_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `bank` | `int` | Номер инструментального банка SoundFont для выбора пресета. † |
| `preset_number` | `int` | Номер пресета внутри выбранного банка SoundFont. † |
| `key` | `int` | Номер MIDI-ноты от 0 до 127; 60 обозначает до первой октавы. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_bank_note_off ( tsf * f , int bank , int preset_number , int key )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_bank_note_off`](../audio.lm2#L500):**

```lm2
audio\TinySoundFont\tsf_bank_note_off(input_f input_bank input_preset_number input_key)
```

**Реализация в заголовке:** [tsf.h:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1687) · [Адаптер LMX: audio.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-491)

Источник: [tsf.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-181) · [Адаптер LMX: audio.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-491)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ca5d802ff3da1cf9"></a>
## `tsf_bank_note_on`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `bank` | `int` | Номер инструментального банка SoundFont для выбора пресета. † |
| `preset_number` | `int` | Номер пресета внутри выбранного банка SoundFont. † |
| `key` | `int` | Номер MIDI-ноты от 0 до 127; 60 обозначает до первой октавы. † |
| `vel` | `float` | Нормированная сила нажатия от 0 до 1; ноль запрашивает выключение ноты. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_bank_note_on ( tsf * f , int bank , int preset_number , int key , float vel )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_bank_note_on`](../audio.lm2#L558):**

```lm2
audio\TinySoundFont\tsf_bank_note_on(input_f input_bank input_preset_number input_key input_vel)
```

**Реализация в заголовке:** [tsf.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1660) · [Адаптер LMX: audio.lm2:547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-547)

Источник: [tsf.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-176) · [Адаптер LMX: audio.lm2:547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-547)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_b8797dd94873af92"></a>
## `tsf_channel_get_pan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_float`.

```c
TSFDEF float tsf_channel_get_pan ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF float`.

**Форма вызова [`tsf_channel_get_pan`](../audio.lm2#L242):**

```lm2
audio\TinySoundFont\tsf_channel_get_pan(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:2050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2050) · [Адаптер LMX: audio.lm2:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

Источник: [tsf.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-241) · [Адаптер LMX: audio.lm2:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_0b936e162d73bae2"></a>
## `tsf_channel_get_pitchrange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_float`.

```c
TSFDEF float tsf_channel_get_pitchrange ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF float`.

**Форма вызова [`tsf_channel_get_pitchrange`](../audio.lm2#L248):**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchrange(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2065) · [Адаптер LMX: audio.lm2:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

Источник: [tsf.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-244) · [Адаптер LMX: audio.lm2:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7177723fd49006ad"></a>
## `tsf_channel_get_pitchwheel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_pitchwheel ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_get_pitchwheel`](../audio.lm2#L271):**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchwheel(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2060) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

Источник: [tsf.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-243) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_c05fcbbcaabccced"></a>
## `tsf_channel_get_preset_bank`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_preset_bank ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_get_preset_bank`](../audio.lm2#L277):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_bank(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2040) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

Источник: [tsf.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-239) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e497da609bd35e47"></a>
## `tsf_channel_get_preset_index`

Получить текущие значения, установленные на каналах

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_preset_index ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_get_preset_index`](../audio.lm2#L284):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_index(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:2035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2035) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

Источник: [tsf.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-237) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264) · [tsf.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-238) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_054e2cf4591ee664"></a>
## `tsf_channel_get_preset_number`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_preset_number ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_get_preset_number`](../audio.lm2#L290):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_number(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2045) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

Источник: [tsf.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-240) · [Адаптер LMX: audio.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_a22cdae3eeaf4418"></a>
## `tsf_channel_get_tuning`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_float`.

```c
TSFDEF float tsf_channel_get_tuning ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF float`.

**Форма вызова [`tsf_channel_get_tuning`](../audio.lm2#L254):**

```lm2
audio\TinySoundFont\tsf_channel_get_tuning(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2070) · [Адаптер LMX: audio.lm2:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

Источник: [tsf.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-245) · [Адаптер LMX: audio.lm2:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_4be8b14810c9ad54"></a>
## `tsf_channel_get_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_float`.

```c
TSFDEF float tsf_channel_get_volume ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF float`.

**Форма вызова [`tsf_channel_get_volume`](../audio.lm2#L260):**

```lm2
audio\TinySoundFont\tsf_channel_get_volume(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2055) · [Адаптер LMX: audio.lm2:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

Источник: [tsf.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-242) · [Адаптер LMX: audio.lm2:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_c6546233be2c9254"></a>
## `tsf_channel_midi_control`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `controller` | `int` | Номер MIDI-контроллера Control Change, выбирающий изменяемый параметр канала. † |
| `control_value` | `int` | Значение MIDI-сообщения Control Change для выбранного контроллера. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_midi_control ( tsf * f , int channel , int controller , int control_value )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_midi_control`](../audio.lm2#L526):**

```lm2
audio\TinySoundFont\tsf_channel_midi_control(input_f input_channel input_controller input_control_value)
```

**Реализация в заголовке:** [tsf.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1985) · [Адаптер LMX: audio.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-517)

Источник: [tsf.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-235) · [Адаптер LMX: audio.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-517)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_194ec59560ebb39f"></a>
## `tsf_channel_note_off`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `key` | `int` | Номер MIDI-ноты от 0 до 127; 60 обозначает до первой октавы. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_channel_note_off ( tsf * f , int channel , int key )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_channel_note_off`](../audio.lm2#L411):**

```lm2
audio\TinySoundFont\tsf_channel_note_off(input_f input_channel input_key)
```

**Реализация в заголовке:** [tsf.h:1943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1943) · [Адаптер LMX: audio.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-403)

Источник: [tsf.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-229) · [Адаптер LMX: audio.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-403)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_3c0f79d2ff75cf11"></a>
## `tsf_channel_note_off_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_channel_note_off_all ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_channel_note_off_all`](../audio.lm2#L301):**

```lm2
audio\TinySoundFont\tsf_channel_note_off_all(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:1968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1968) · [Адаптер LMX: audio.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-294)

Источник: [tsf.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-230) · [Адаптер LMX: audio.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-294)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_b32accd926dcfba4"></a>
## `tsf_channel_note_on`

Запуск или остановка воспроизведения нот на канале (необходимо установить предустановку канала) (tsf_channel_note_on возвращает 0 в случае неудачи выделения нового голоса, в противном случае 1)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | номер канала |
| `key` | `int` | обратите внимание, что значение между 0 и 127 (60  находится в середине C) |
| `vel` | `float` | скорость как float между 0.0 (равна отметке) и 1.0 (полная) |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_note_on ( tsf * f , int channel , int key , float vel )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_note_on`](../audio.lm2#L469):**

```lm2
audio\TinySoundFont\tsf_channel_note_on(input_f input_channel input_key input_vel)
```

**Реализация в заголовке:** [tsf.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1931) · [Адаптер LMX: audio.lm2:457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-457)

Источник: [tsf.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-223) · [Адаптер LMX: audio.lm2:457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-457) · [tsf.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-228) · [Адаптер LMX: audio.lm2:457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-457)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_4e5ebb1de501f411"></a>
## `tsf_channel_set_bank`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `bank` | `int` | Номер инструментального банка SoundFont для выбора пресета. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_bank ( tsf * f , int channel , int bank )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_bank`](../audio.lm2#L387):**

```lm2
audio\TinySoundFont\tsf_channel_set_bank(input_f input_channel input_bank)
```

**Реализация в заголовке:** [tsf.h:1834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1834) · [Адаптер LMX: audio.lm2:379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-379)

Источник: [tsf.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-214) · [Адаптер LMX: audio.lm2:379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-379)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_a524fcfe5fcab86e"></a>
## `tsf_channel_set_bank_preset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `bank` | `int` | Номер инструментального банка SoundFont для выбора пресета. † |
| `preset_number` | `int` | Номер пресета внутри выбранного банка SoundFont. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_bank_preset ( tsf * f , int channel , int bank , int preset_number )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_bank_preset`](../audio.lm2#L513):**

```lm2
audio\TinySoundFont\tsf_channel_set_bank_preset(input_f input_channel input_bank input_preset_number)
```

**Реализация в заголовке:** [tsf.h:1842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1842) · [Адаптер LMX: audio.lm2:504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-504)

Источник: [tsf.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-215) · [Адаптер LMX: audio.lm2:504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-504)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_04728fc46dade23e"></a>
## `tsf_channel_set_pan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `pan` | `float` | Стереопанорама: 0 — слева, 1 — справа, 0,5 — по центру. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_pan ( tsf * f , int channel , float pan )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_pan`](../audio.lm2#L335):**

```lm2
audio\TinySoundFont\tsf_channel_set_pan(input_f input_channel input_pan)
```

**Реализация в заголовке:** [tsf.h:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1854) · [Адаптер LMX: audio.lm2:326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-326)

Источник: [tsf.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-216) · [Адаптер LMX: audio.lm2:326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-326)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_85d6991570e2b95d"></a>
## `tsf_channel_set_pitchrange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `pitch_range` | `float` | Отклонение высоты колёсиком в полутонах в каждую сторону от среднего положения. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_pitchrange ( tsf * f , int channel , float pitch_range )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_pitchrange`](../audio.lm2#L348):**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchrange(input_f input_channel input_pitch_range)
```

**Реализация в заголовке:** [tsf.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1895) · [Адаптер LMX: audio.lm2:339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-339)

Источник: [tsf.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-219) · [Адаптер LMX: audio.lm2:339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-339)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_146b47c5e1f98ed6"></a>
## `tsf_channel_set_pitchwheel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `pitch_wheel` | `int` | Положение колёсика высоты от 0 до 16383; 8192 — центр без изменения высоты. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_pitchwheel ( tsf * f , int channel , int pitch_wheel )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_pitchwheel`](../audio.lm2#L423):**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchwheel(input_f input_channel input_pitch_wheel)
```

**Реализация в заголовке:** [tsf.h:1885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1885) · [Адаптер LMX: audio.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-415)

Источник: [tsf.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-218) · [Адаптер LMX: audio.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-415)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_3516db733864dbaa"></a>
## `tsf_channel_set_presetindex`

function канала более высокого уровня, настройка parameter канала preset_number: номер пресета (альтернативно preset_index) flag_mididrums: 0  для обычных каналов, в противном случае примените MIDI правила канала ударных. Bank: номер банка инструментов (альтернативно preset_index).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | номер канала |
| `preset_index` | `int` | index предустановки >= 0 и < tsf_get_presetcount() |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_presetindex ( tsf * f , int channel , int preset_index )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_presetindex`](../audio.lm2#L439):**

```lm2
audio\TinySoundFont\tsf_channel_set_presetindex(input_f input_channel input_preset_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function канала более высокого уровня, настройка parameter канала preset_number: номер пресета (альтернативно preset_index) flag_mididrums: 0  для обычных каналов, в противном случае примените MIDI правила канала ударных. Bank: номер банка инструментов (альтернативно preset_index).

Pan: значение стереопанорамирования от 0.0 (слева) до 1.0. (справа) (по умолчанию 0.5 в центре) объем: линейный масштабный коэффициент объема (по умолчанию 1.0 полный) pitch_wheel: положение колеса шага от 0 до 16383 (по умолчанию 8192) без изменения высоты тона) pitch_range: диапазон pitch wheel в полутонах (по умолчанию 2.0, всего +/- 2 полутона) tuning: настройка всех звучащих voices в полутонах (по умолчанию 0.0, стандартная настройка (A440)) flag_sustain: 0 завершает notes, удерживаемые sustain, и отключает удержание sustain; иначе включает его (tsf_set_preset_number и set_bank_preset возвращают 0, если preset не существует, иначе 1) (tsf_channel_set_... возвращают 0, если новому channel требовалось allocation и оно не удалось, иначе 1)

</details>

**Реализация в заголовке:** [tsf.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1804) · [Адаптер LMX: audio.lm2:427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-427)

Источник: [tsf.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-198) · [Адаптер LMX: audio.lm2:427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-427) · [tsf.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-212) · [Адаптер LMX: audio.lm2:427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-427)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_d6e4eae2c1006f2f"></a>
## `tsf_channel_set_presetnumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `preset_number` | `int` | Номер пресета внутри выбранного банка SoundFont. † |
| `CPP_DEFAULT0` | `int_flag_mididrums` | Флаг ударного канала: ноль выбирает обычные инструментальные правила, ненулевое значение применяет правила MIDI-пресетов ударных. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_presetnumber ( tsf * f , int channel , int preset_number , int flag_mididrums CPP_DEFAULT0 )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_presetnumber`](../audio.lm2#L542):**

```lm2
audio\TinySoundFont\tsf_channel_set_presetnumber(input_f input_channel input_preset_number input_CPP_DEFAULT0)
```

**Реализация в заголовке:** [tsf.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1812) · [Адаптер LMX: audio.lm2:531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-531)

Источник: [tsf.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-213) · [Адаптер LMX: audio.lm2:531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-531)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_1bde72d49baceb0f"></a>
## `tsf_channel_set_sustain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `flag_sustain` | `int` | Ненулевое значение включает педаль удержания; ноль отпускает удержанные ноты и выключает удержание. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_sustain ( tsf * f , int channel , int flag_sustain )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_sustain`](../audio.lm2#L399):**

```lm2
audio\TinySoundFont\tsf_channel_set_sustain(input_f input_channel input_flag_sustain)
```

**Реализация в заголовке:** [tsf.h:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1915) · [Адаптер LMX: audio.lm2:391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-391)

Источник: [tsf.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-221) · [Адаптер LMX: audio.lm2:391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-391)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_881b6b9fbdd9bf25"></a>
## `tsf_channel_set_tuning`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `tuning` | `float` | Смещение настройки канала в полутонах относительно стандартного строя. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_tuning ( tsf * f , int channel , float tuning )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_tuning`](../audio.lm2#L361):**

```lm2
audio\TinySoundFont\tsf_channel_set_tuning(input_f input_channel input_tuning)
```

**Реализация в заголовке:** [tsf.h:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1905) · [Адаптер LMX: audio.lm2:352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-352)

Источник: [tsf.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-220) · [Адаптер LMX: audio.lm2:352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-352)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e0247e4e8de2c29a"></a>
## `tsf_channel_set_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |
| `volume` | `float` | Линейный множитель громкости канала; 1 соответствует уровню без ослабления. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_volume ( tsf * f , int channel , float volume )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_volume`](../audio.lm2#L374):**

```lm2
audio\TinySoundFont\tsf_channel_set_volume(input_f input_channel input_volume)
```

**Реализация в заголовке:** [tsf.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1871) · [Адаптер LMX: audio.lm2:365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-365)

Источник: [tsf.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-217) · [Адаптер LMX: audio.lm2:365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-365)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_de912829bc4d2845"></a>
## `tsf_channel_sounds_off_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_channel_sounds_off_all ( tsf * f , int channel )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_channel_sounds_off_all`](../audio.lm2#L307):**

```lm2
audio\TinySoundFont\tsf_channel_sounds_off_all(input_f input_channel)
```

**Реализация в заголовке:** [tsf.h:1977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1977) · [Адаптер LMX: audio.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-294)

Источник: [tsf.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-231) · [Адаптер LMX: audio.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-294)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_25392c31f14654c5"></a>
## `tsf_close`

Освободите memory, связанную с этим instance tsf.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_close ( tsf * f )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_close`](../audio.lm2#L684):**

```lm2
audio\TinySoundFont\tsf_close(input_f)
```

**Реализация в заголовке:** [tsf.h:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1478) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

Источник: [tsf.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-98) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678) · [tsf.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-99) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_df9a966c4510b295"></a>
## `tsf_copy`

Скопируйте instance tsf из существующего, также используйте tsf_close, чтобы закрыть его. Все скопированные instance tsf и их исходный instance связаны между собой и используют общий звуковой шрифт. Это позволяет загрузить звуковой шрифт только один раз, но использовать его для нескольких независимых воспроизведений. (Эта function не является thread-safe без блокировки.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_copy ( tsf * f )
```

**Нативный результат:** `TSFDEF tsf *`.

**Форма вызова [`tsf_copy`](../audio.lm2#L708):**

```lm2
audio\TinySoundFont\tsf_copy(input_f)
```

**Реализация в заголовке:** [tsf.h:1458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1458) · [Адаптер LMX: audio.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-700)

Источник: [tsf.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-92) · [Адаптер LMX: audio.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-700) · [tsf.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-96) · [Адаптер LMX: audio.lm2:700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-700)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_1c8aa7870cef8a56"></a>
## `tsf_get_presetcount`

Возвращает количество пресетов в загруженном SoundFont.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `const: @tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_get_presetcount ( const tsf * f )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_get_presetcount`](../audio.lm2#L608):**

```lm2
audio\TinySoundFont\tsf_get_presetcount(input_f)
```

<a id="worked-capi_1c8aa7870cef8a56"></a>
**Пример на LMX · `tsf_get_presetcount`**

Соберём входные данные для `tsf_get_presetcount` в одном описании метода.

```lm2
ReadTsfGetPresetcount:
    const: f :@audio\TinySoundFont\tsf
    return: audio\TinySoundFont\TSFDEF_int
    run:
        return: audio\TinySoundFont\tsf_get_presetcount(f)
```

При вызове `run` получим значение типа `TSFDEF_int`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [tsf.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1513) · [Адаптер LMX: audio.lm2:602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-602)

Источник: [tsf.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-107) · [Адаптер LMX: audio.lm2:602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-602) · [tsf.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-108) · [Адаптер LMX: audio.lm2:602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-602)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_486b056f147d2cf9"></a>
## `tsf_get_presetindex`

Возвращает index пресета из банка и номера пресета или -1, если он не существует в загруженном SoundFont.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `const: @tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `bank` | `int` | Номер инструментального банка SoundFont для выбора пресета. † |
| `preset_number` | `int` | Номер пресета внутри выбранного банка SoundFont. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_get_presetindex ( const tsf * f , int bank , int preset_number )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_get_presetindex`](../audio.lm2#L166):**

```lm2
audio\TinySoundFont\tsf_get_presetindex(input_f input_bank input_preset_number)
```

**Реализация в заголовке:** [tsf.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1503) · [Адаптер LMX: audio.lm2:157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-157)

Источник: [tsf.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-104) · [Адаптер LMX: audio.lm2:157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-157) · [tsf.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-105) · [Адаптер LMX: audio.lm2:157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-157)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_8a4eb5f102dd917f"></a>
## `tsf_get_presetname`

Возвращает имя предустановленного index >= 0 и < tsf_get_presetcount().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `const: @tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `preset_index` | `int` | Индекс пресета в массиве загруженного SoundFont, начиная с нуля. † |

**Тип результата LMX:** `@TSFDEF_const_char`.

```c
TSFDEF const char * tsf_get_presetname ( const tsf * f , int preset_index )
```

**Нативный результат:** `TSFDEF const char *`.

**Форма вызова [`tsf_get_presetname`](../audio.lm2#L152):**

```lm2
audio\TinySoundFont\tsf_get_presetname(input_f input_preset_index)
```

**Реализация в заголовке:** [tsf.h:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1518) · [Адаптер LMX: audio.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-144)

Источник: [tsf.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-110) · [Адаптер LMX: audio.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-144) · [tsf.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-111) · [Адаптер LMX: audio.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-144)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_2d1cec361388f64c"></a>
## `tsf_load`

Общий method загрузки SoundFont с использованием приведенной выше structure stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@struct_tsf_stream` | Входной поток с пользовательским контекстом и обработчиками чтения байтов и пропуска данных вперёд. † |

**Тип результата LMX:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load ( struct tsf_stream * stream )
```

**Нативный результат:** `TSFDEF tsf *`.

**Форма вызова [`tsf_load`](../audio.lm2#L641):**

```lm2
audio\TinySoundFont\tsf_load(input_stream)
```

**Реализация в заголовке:** [tsf.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1361) · [Адаптер LMX: audio.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-634)

Источник: [tsf.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-89) · [Адаптер LMX: audio.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-634) · [tsf.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-90) · [Адаптер LMX: audio.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-634)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_eff01f1da4cf7ae6"></a>
## `tsf_load_filename`

Непосредственно загрузите SoundFont из пути к файлу .sf2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load_filename ( const char * filename )
```

**Нативный результат:** `TSFDEF tsf *`.

**Форма вызова [`tsf_load_filename`](../audio.lm2#L114):**

```lm2
audio\TinySoundFont\tsf_load_filename(input_filename)
```

**Реализация в заголовке:** [tsf.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-351) · [Адаптер LMX: audio.lm2:108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-108)

Источник: [tsf.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-69) · [Адаптер LMX: audio.lm2:108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-108) · [tsf.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-70) · [Адаптер LMX: audio.lm2:108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-108)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_bc1551804c844b00"></a>
## `tsf_load_memory`

Загрузите SoundFont из блока memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Память, содержащая банк SoundFont SF2. † |
| `size` | `int` | Число доступных байтов во входном файловом буфере. † |

**Тип результата LMX:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load_memory ( const void * buffer , int size )
```

**Нативный результат:** `TSFDEF tsf *`.

**Форма вызова [`tsf_load_memory`](../audio.lm2#L139):**

```lm2
audio\TinySoundFont\tsf_load_memory(input_buffer input_size)
```

**Реализация в заголовке:** [tsf.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-375) · [Адаптер LMX: audio.lm2:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-131)

Источник: [tsf.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-73) · [Адаптер LMX: audio.lm2:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-131) · [tsf.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-74) · [Адаптер LMX: audio.lm2:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-131)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e7488aa46dd5910f"></a>
## `tsf_note_off`

Остановить воспроизведение ноты (bank_note_off возвращает 0, если пресет не существует, в противном случае 1)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `preset_index` | `int` | Индекс пресета в массиве загруженного SoundFont, начиная с нуля. † |
| `key` | `int` | Номер MIDI-ноты от 0 до 127; 60 обозначает до первой октавы. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_note_off ( tsf * f , int preset_index , int key )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_note_off`](../audio.lm2#L452):**

```lm2
audio\TinySoundFont\tsf_note_off(input_f input_preset_index input_key)
```

**Реализация в заголовке:** [tsf.h:1667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1667) · [Адаптер LMX: audio.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-443)

Источник: [tsf.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-178) · [Адаптер LMX: audio.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-443) · [tsf.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-180) · [Адаптер LMX: audio.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-443)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7b29f6374cd9f265"></a>
## `tsf_note_off_all`

Остановить воспроизведение всех нот (завершить сустейном и отпустить)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_note_off_all ( tsf * f )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_note_off_all`](../audio.lm2#L690):**

```lm2
audio\TinySoundFont\tsf_note_off_all(input_f)
```

**Реализация в заголовке:** [tsf.h:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1695) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

Источник: [tsf.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-183) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678) · [tsf.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-184) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ed4d04c2447d0540"></a>
## `tsf_note_on`

Начало воспроизведения банка нот: номер банка инструментов (альтернативный номер предустановки preset_index) preset_number:  (альтернатива preset_index) (tsf_note_on  возвращает 0, если не удалось выделить новый голос, в противном случае 1) (tsf_bank_note_on  возвращает 0, если пресет не существует или выделение не удалось, в противном случае 1)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `preset_index` | `int` | index предустановки >= 0 и < tsf_get_presetcount() |
| `key` | `int` | обратите внимание, что значение между 0 и 127 (60  находится в середине C) |
| `vel` | `float` | скорость как float между 0.0 (равна отметке) и 1.0 (полная) |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_note_on ( tsf * f , int preset_index , int key , float vel )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_note_on`](../audio.lm2#L486):**

```lm2
audio\TinySoundFont\tsf_note_on(input_f input_preset_index input_key input_vel)
```

**Реализация в заголовке:** [tsf.h:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1553) · [Адаптер LMX: audio.lm2:473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-473)

Источник: [tsf.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-167) · [Адаптер LMX: audio.lm2:473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-473) · [tsf.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-175) · [Адаптер LMX: audio.lm2:473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-473)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_eb73428d6a125c45"></a>
## `tsf_render_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `buffer` | `@float` | Выходной буфер отсчётов с плавающей точкой, рассчитанный на samples, умноженное на число выходных каналов. † |
| `samples` | `int` | Число синтезируемых позиций отсчётов на канал; для стерео требуется вдвое больше скалярных элементов буфера. † |
| `CPP_DEFAULT0` | `int_flag_mixing` | Флаг смешивания: ноль очищает выходной буфер перед синтезом, ненулевое значение добавляет звук к имеющемуся содержимому. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_render_float ( tsf * f , float * buffer , int samples , int flag_mixing CPP_DEFAULT0 )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_render_float`](../audio.lm2#L577):**

```lm2
audio\TinySoundFont\tsf_render_float(input_f input_buffer input_samples input_CPP_DEFAULT0)
```

**Реализация в заголовке:** [tsf.h:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1738) · [Адаптер LMX: audio.lm2:563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-563)

Источник: [tsf.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-196) · [Адаптер LMX: audio.lm2:563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-563)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_35a64b7fc0b0dff8"></a>
## `tsf_render_short`

Рендеринг выходных выборок в buffer. Вы можете визуализировать либо как signed значения bit 16 (tsf_render_short), либо как значения bit 32 float (tsf_render_float) flag_mixing: , если 0 сначала очищает buffer, в противном случае смешивайте с существующими данными).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `buffer` | `@short` | целевой buffer выборок размера * output_channels * sizeof(type) |
| `samples` | `int` | количество образцов для рендеринга |
| `CPP_DEFAULT0` | `int_flag_mixing` | Флаг смешивания: ноль очищает выходной буфер перед синтезом, ненулевое значение добавляет звук к имеющемуся содержимому. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_render_short ( tsf * f , short * buffer , int samples , int flag_mixing CPP_DEFAULT0 )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_render_short`](../audio.lm2#L597):**

```lm2
audio\TinySoundFont\tsf_render_short(input_f input_buffer input_samples input_CPP_DEFAULT0)
```

**Реализация в заголовке:** [tsf.h:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1710) · [Адаптер LMX: audio.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-582)

Источник: [tsf.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-189) · [Адаптер LMX: audio.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-582) · [tsf.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-195) · [Адаптер LMX: audio.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-582)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_67ce18d22980401c"></a>
## `tsf_reset`

Немедленно остановите воспроизведение всех нот и сбросьте все parameter канала.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_reset ( tsf * f )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_reset`](../audio.lm2#L696):**

```lm2
audio\TinySoundFont\tsf_reset(input_f)
```

**Реализация в заголовке:** [tsf.h:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1494) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

Источник: [tsf.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-101) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678) · [tsf.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-102) · [Адаптер LMX: audio.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_bcd2e06d1ba68838"></a>
## `tsf_set_max_voices`

Установите максимальное количество голосов для одновременного воспроизведения. В зависимости от звукового фонда одна нота может вызвать запуск множества новых голосов, поэтому не делайте это число слишком маленьким, иначе звуки могут не воспроизводиться. (tsf_set_max_voices возвращает 0, если выделение не удалось, в противном случае 1)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `max_voices` | `int` | максимальное число для предварительного выделения и установки ограничения на |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_set_max_voices ( tsf * f , int max_voices )
```

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_set_max_voices`](../audio.lm2#L321):**

```lm2
audio\TinySoundFont\tsf_set_max_voices(input_f input_max_voices)
```

**Реализация в заголовке:** [tsf.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1540) · [Адаптер LMX: audio.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-311)

Источник: [tsf.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-160) · [Адаптер LMX: audio.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-311) · [tsf.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-165) · [Адаптер LMX: audio.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-311)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7119b990a0e5d12c"></a>
## `tsf_set_output`

Безопасность резьбы:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `outputmode` | `enum_TSFOutputMode` | моно или стерео и как упорядочиваются данные стереоканала |
| `samplerate` | `int` | количество выборок в секунду (выходная частота) |
| `CPP_DEFAULT0` | `float_global_gain_db` | Общее выходное усиление в децибелах: положительные значения усиливают звук, отрицательные ослабляют. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_set_output ( tsf * f , enum TSFOutputMode outputmode , int samplerate , float global_gain_db CPP_DEFAULT0 )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_set_output`](../audio.lm2#L217):**

```lm2
audio\TinySoundFont\tsf_set_output(input_f input_outputmode input_samplerate input_CPP_DEFAULT0)
```

<details>
<summary>Подробности из документации библиотеки</summary>

1. Рендеринг/голоса:

Ваш аудиовыход, который вызывает function tsf_render*, скорее всего, будет работать в другом thread, чем тот, в котором вызываются function воспроизведения tsf_note*. В этом случае необходимо использовать какой-то элемент управления параллелизмом, например mutex, чтобы они не вызывались одновременно. Альтернативно, вы можете заранее выделить максимальное количество голосов, которые могут воспроизводиться одновременно, вызвав tsf_set_max_voices после загрузки.

Таким образом, перераспределение memory не произойдет во время tsf_note_on, а TSF должен стать в основном thread-safe. Существует теоретическая вероятность того, что конечные ноты окажут негативное влияние на голос, воспроизводимый в данный момент, но это трудно сказать. Также имейте в виду, что это не тестировалось.

2. Каналы:

Вызовы function tsf_channel_set_... могут выделять новые каналы, если ранее не использовался канал с таким номером. Обязательно создайте все каналы вначале, если вы вызываете tsf_render* из другого thread.

Настройте parameter method рендеринга голоса global_gain_db: прирост громкости в децибелах (>0 означает выше, <0 означает ниже)

</details>

**Реализация в заголовке:** [tsf.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1528) · [Адаптер LMX: audio.lm2:204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-204)

Источник: [tsf.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-127) · [Адаптер LMX: audio.lm2:204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-204) · [tsf.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-154) · [Адаптер LMX: audio.lm2:204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-204)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_0427211921e9adb4"></a>
## `tsf_set_volume`

Установите глобальный выигрыш как коэффициент объема

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `global_gain` | `float` | желаемый объем, где 1.0 равен 100% |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_set_volume ( tsf * f , float global_gain )
```

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_set_volume`](../audio.lm2#L230):**

```lm2
audio\TinySoundFont\tsf_set_volume(input_f input_global_gain)
```

**Реализация в заголовке:** [tsf.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1535) · [Адаптер LMX: audio.lm2:222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-222)

Источник: [tsf.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-156) · [Адаптер LMX: audio.lm2:222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-222) · [tsf.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-158) · [Адаптер LMX: audio.lm2:222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-222)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)
