# media:TinySoundFont — справка по методам

Закреплённая версия исходников: `header v0.9; pinned commit`. Лицензия: MIT (TinySoundFont); Zlib (TinyMidiLoader, встроен в tml.h).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_5afbbd2e0744d75a"></a>
## `tml_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tml_message` | Первое сообщение связного списка загруженных MIDI-событий с их временем и данными каналов. † |

**Тип результата LMX:** `TMLDEF_void`.

```c
TMLDEF void tml_free ( tml_message * f )
```

Освободите всю memory связанного списка сообщений (также можно вызвать free() вручную)

**Нативный результат:** `TMLDEF void`.

**Форма вызова [`tml_free`](../audio.lm2#L714):**

```lm2
audio\TinySoundFont\tml_free(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tml.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-522)

Источник: [tml.h:140](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L140) · [tml.h:141](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L141)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_4ad8a8d6d2152512"></a>
## `tml_get_info`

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

Получите информацию об этом загруженном файле MIDI, возвращает количество нот. NULL может быть передан для любого pointer выходного значения, если он не нужен. (т. е. 1, если используется канал 15, а не другой)

**Нативный результат:** `TMLDEF int`.

**Форма вызова [`tml_get_info`](../audio.lm2#L252):**

```lm2
audio\TinySoundFont\tml_get_info(input_first_message input_used_channels input_used_programs input_total_notes input_time_first_note input_time_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tml.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-491)

Источник: [tml.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L127) · [tml.h:135](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L135)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7a84557756d9192b"></a>
## `tml_get_tempo_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `set_tempo_message` | `@tml_message` | MIDI-сообщение изменения темпа, из которого читается число микросекунд на четвертную ноту. † |

**Тип результата LMX:** `TMLDEF_int`.

```c
TMLDEF int tml_get_tempo_value ( tml_message * set_tempo_message )
```

Считайте значение темпа (микросекунды на четвертную ноту) из сообщения type TML_SET_TEMPO.

**Нативный результат:** `TMLDEF int`.

**Форма вызова [`tml_get_tempo_value`](../audio.lm2#L724):**

```lm2
audio\TinySoundFont\tml_get_tempo_value(input_set_tempo_message)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tml.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-514)

Источник: [tml.h:137](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L137) · [tml.h:138](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L138)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ddc63b9a40b06947"></a>
## `tml_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@struct_tml_stream` | Входной MIDI-поток с обработчиком чтения байтов и пользовательским контекстом. † |

**Тип результата LMX:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load ( struct tml_stream * stream )
```

Общий method загрузки Midi с использованием приведенной выше structure stream.

**Нативный результат:** `TMLDEF tml_message *`.

**Форма вызова [`tml_load`](../audio.lm2#L683):**

```lm2
audio\TinySoundFont\tml_load(input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tml.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-384)

Источник: [tml.h:153](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L153) · [tml.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L154)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_c493c7a42dd2b68f"></a>
## `tml_load_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_filename ( const char * filename )
```

Непосредственно загрузите файл MIDI по пути к файлу .mid.

**Нативный результат:** `TMLDEF tml_message *`.

**Форма вызова [`tml_load_filename`](../audio.lm2#L103):**

```lm2
audio\TinySoundFont\tml_load_filename(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tml.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-210)

Источник: [tml.h:120](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L120) · [tml.h:121](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_8f224458342e90f4"></a>
## `tml_load_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Память, содержащая закодированный MIDI-файл. † |
| `size` | `int` | Число доступных байтов во входном файловом буфере. † |

**Тип результата LMX:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_memory ( const void * buffer , int size )
```

Загрузите файл MIDI из блока memory.

**Нативный результат:** `TMLDEF tml_message *`.

**Форма вызова [`tml_load_memory`](../audio.lm2#L176):**

```lm2
audio\TinySoundFont\tml_load_memory(input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tml.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-229)

Источник: [tml.h:124](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L124) · [tml.h:125](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L125)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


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

**Форма вызова [`tml_load_tsf_stream`](../audio.lm2#L693):**

```lm2
audio\TinySoundFont\tml_load_tsf_stream(input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tml.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-486)

Источник: [tml.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L158)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_f2e9ece13cafbdf3"></a>
## `tsf_active_voice_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_active_voice_count ( tsf * f )
```

Возвращает количество активных голосов

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_active_voice_count`](../audio.lm2#L735):**

```lm2
audio\TinySoundFont\tsf_active_voice_count(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1702)

Источник: [tsf.h:186](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L186) · [tsf.h:187](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L187)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_85175a4c92ab2315"></a>
## `tsf_bank_get_presetname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@const_tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `bank` | `int` | Номер инструментального банка SoundFont для выбора пресета. † |
| `preset_number` | `int` | Номер пресета внутри выбранного банка SoundFont. † |

**Тип результата LMX:** `@TSFDEF_const_char`.

```c
TSFDEF const char * tsf_bank_get_presetname ( const tsf * f , int bank , int preset_number )
```

Возвращает имя пресета по банку и номеру пресета.

**Нативный результат:** `TSFDEF const char *`.

**Форма вызова [`tsf_bank_get_presetname`](../audio.lm2#L230):**

```lm2
audio\TinySoundFont\tsf_bank_get_presetname(input_f input_bank input_preset_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1523)

Источник: [tsf.h:113](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L113) · [tsf.h:114](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L114)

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

**Форма вызова [`tsf_bank_note_off`](../audio.lm2#L562):**

```lm2
audio\TinySoundFont\tsf_bank_note_off(input_f input_bank input_preset_number input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1687)

Источник: [tsf.h:181](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L181)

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

**Форма вызова [`tsf_bank_note_on`](../audio.lm2#L626):**

```lm2
audio\TinySoundFont\tsf_bank_note_on(input_f input_bank input_preset_number input_key input_vel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1660)

Источник: [tsf.h:176](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L176)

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

**Форма вызова [`tsf_channel_get_pan`](../audio.lm2#L294):**

```lm2
audio\TinySoundFont\tsf_channel_get_pan(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:2050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2050)

Источник: [tsf.h:241](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L241)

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

**Форма вызова [`tsf_channel_get_pitchrange`](../audio.lm2#L300):**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchrange(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2065)

Источник: [tsf.h:244](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L244)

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

**Форма вызова [`tsf_channel_get_pitchwheel`](../audio.lm2#L323):**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchwheel(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2060)

Источник: [tsf.h:243](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L243)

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

**Форма вызова [`tsf_channel_get_preset_bank`](../audio.lm2#L329):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_bank(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2040)

Источник: [tsf.h:239](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L239)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e497da609bd35e47"></a>
## `tsf_channel_get_preset_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `channel` | `int` | Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_preset_index ( tsf * f , int channel )
```

Получить текущие значения, установленные на каналах

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_get_preset_index`](../audio.lm2#L336):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_index(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:2035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2035)

Источник: [tsf.h:237](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L237) · [tsf.h:238](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L238)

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

**Форма вызова [`tsf_channel_get_preset_number`](../audio.lm2#L342):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_number(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2045)

Источник: [tsf.h:240](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L240)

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

**Форма вызова [`tsf_channel_get_tuning`](../audio.lm2#L306):**

```lm2
audio\TinySoundFont\tsf_channel_get_tuning(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2070)

Источник: [tsf.h:245](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L245)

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

**Форма вызова [`tsf_channel_get_volume`](../audio.lm2#L312):**

```lm2
audio\TinySoundFont\tsf_channel_get_volume(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2055)

Источник: [tsf.h:242](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L242)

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

**Форма вызова [`tsf_channel_midi_control`](../audio.lm2#L592):**

```lm2
audio\TinySoundFont\tsf_channel_midi_control(input_f input_channel input_controller input_control_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1985)

Источник: [tsf.h:235](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L235)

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

**Форма вызова [`tsf_channel_note_off`](../audio.lm2#L466):**

```lm2
audio\TinySoundFont\tsf_channel_note_off(input_f input_channel input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1943)

Источник: [tsf.h:229](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L229)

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

**Форма вызова [`tsf_channel_note_off_all`](../audio.lm2#L353):**

```lm2
audio\TinySoundFont\tsf_channel_note_off_all(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1968)

Источник: [tsf.h:230](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L230)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_b32accd926dcfba4"></a>
## `tsf_channel_note_on`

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

Запуск или остановка воспроизведения нот на канале (необходимо установить предустановку канала) (tsf_channel_note_on возвращает 0 в случае неудачи выделения нового голоса, в противном случае 1)

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_note_on`](../audio.lm2#L528):**

```lm2
audio\TinySoundFont\tsf_channel_note_on(input_f input_channel input_key input_vel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1931)

Источник: [tsf.h:223](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L223) · [tsf.h:228](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L228)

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

**Форма вызова [`tsf_channel_set_bank`](../audio.lm2#L440):**

```lm2
audio\TinySoundFont\tsf_channel_set_bank(input_f input_channel input_bank)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1834)

Источник: [tsf.h:214](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L214)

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

**Форма вызова [`tsf_channel_set_bank_preset`](../audio.lm2#L577):**

```lm2
audio\TinySoundFont\tsf_channel_set_bank_preset(input_f input_channel input_bank input_preset_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1842)

Источник: [tsf.h:215](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L215)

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

**Форма вызова [`tsf_channel_set_pan`](../audio.lm2#L387):**

```lm2
audio\TinySoundFont\tsf_channel_set_pan(input_f input_channel input_pan)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1854)

Источник: [tsf.h:216](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L216)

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

**Форма вызова [`tsf_channel_set_pitchrange`](../audio.lm2#L400):**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchrange(input_f input_channel input_pitch_range)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1895)

Источник: [tsf.h:219](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L219)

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

**Форма вызова [`tsf_channel_set_pitchwheel`](../audio.lm2#L479):**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchwheel(input_f input_channel input_pitch_wheel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1885)

Источник: [tsf.h:218](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L218)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_3516db733864dbaa"></a>
## `tsf_channel_set_presetindex`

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

function канала более высокого уровня, настройка parameter канала preset_number: номер пресета (альтернативно preset_index) flag_mididrums: 0  для обычных каналов, в противном случае примените MIDI правила канала ударных. Bank: номер банка инструментов (альтернативно preset_index). Pan: значение стереопанорамирования от 0.0 (слева) до 1.0. (справа) (по умолчанию 0.5 в центре) объем: линейный масштабный коэффициент объема (по умолчанию 1.0 полный) pitch_wheel: положение колеса шага от 0 до 16383 (по умолчанию 8192) без изменения высоты тона) pitch_range: диапазон pitch wheel в полутонах (по умолчанию 2.0, всего +/- 2 полутона) tuning: настройка всех звучащих voices в полутонах (по умолчанию 0.0, стандартная настройка (A440)) flag_sustain: 0 завершает notes, удерживаемые sustain, и отключает удержание sustain; иначе включает его (tsf_set_preset_number и set_bank_preset возвращают 0, если preset не существует, иначе 1) (tsf_channel_set_... возвращают 0, если новому channel требовалось allocation и оно не удалось, иначе 1)

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_channel_set_presetindex`](../audio.lm2#L496):**

```lm2
audio\TinySoundFont\tsf_channel_set_presetindex(input_f input_channel input_preset_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1804)

Источник: [tsf.h:198](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L198) · [tsf.h:212](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L212)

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

**Форма вызова [`tsf_channel_set_presetnumber`](../audio.lm2#L608):**

```lm2
audio\TinySoundFont\tsf_channel_set_presetnumber(input_f input_channel input_preset_number input_CPP_DEFAULT0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1812)

Источник: [tsf.h:213](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L213)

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

**Форма вызова [`tsf_channel_set_sustain`](../audio.lm2#L453):**

```lm2
audio\TinySoundFont\tsf_channel_set_sustain(input_f input_channel input_flag_sustain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1915)

Источник: [tsf.h:221](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L221)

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

**Форма вызова [`tsf_channel_set_tuning`](../audio.lm2#L413):**

```lm2
audio\TinySoundFont\tsf_channel_set_tuning(input_f input_channel input_tuning)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1905)

Источник: [tsf.h:220](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L220)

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

**Форма вызова [`tsf_channel_set_volume`](../audio.lm2#L426):**

```lm2
audio\TinySoundFont\tsf_channel_set_volume(input_f input_channel input_volume)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1871)

Источник: [tsf.h:217](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L217)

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

**Форма вызова [`tsf_channel_sounds_off_all`](../audio.lm2#L359):**

```lm2
audio\TinySoundFont\tsf_channel_sounds_off_all(input_f input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1977)

Источник: [tsf.h:231](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L231)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_25392c31f14654c5"></a>
## `tsf_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_close ( tsf * f )
```

Освободите memory, связанную с этим instance tsf.

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_close`](../audio.lm2#L745):**

```lm2
audio\TinySoundFont\tsf_close(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1478)

Источник: [tsf.h:98](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L98) · [tsf.h:99](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L99)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_df9a966c4510b295"></a>
## `tsf_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_copy ( tsf * f )
```

Скопируйте instance tsf из существующего, также используйте tsf_close, чтобы закрыть его. Все скопированные instance tsf и их исходный instance связаны между собой и используют общий звуковой шрифт. Это позволяет загрузить звуковой шрифт только один раз, но использовать его для нескольких независимых воспроизведений. (Эта function не является thread-safe без блокировки.)

**Нативный результат:** `TSFDEF tsf *`.

**Форма вызова [`tsf_copy`](../audio.lm2#L769):**

```lm2
audio\TinySoundFont\tsf_copy(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1458)

Источник: [tsf.h:92](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L92) · [tsf.h:96](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L96)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_1c8aa7870cef8a56"></a>
## `tsf_get_presetcount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@const_tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_get_presetcount ( const tsf * f )
```

Возвращает количество пресетов в загруженном SoundFont.

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_get_presetcount`](../audio.lm2#L672):**

```lm2
audio\TinySoundFont\tsf_get_presetcount(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1513)

Источник: [tsf.h:107](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L107) · [tsf.h:108](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L108)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_486b056f147d2cf9"></a>
## `tsf_get_presetindex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@const_tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `bank` | `int` | Номер инструментального банка SoundFont для выбора пресета. † |
| `preset_number` | `int` | Номер пресета внутри выбранного банка SoundFont. † |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_get_presetindex ( const tsf * f , int bank , int preset_number )
```

Возвращает index пресета из банка и номера пресета или -1, если он не существует в загруженном SoundFont.

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_get_presetindex`](../audio.lm2#L216):**

```lm2
audio\TinySoundFont\tsf_get_presetindex(input_f input_bank input_preset_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1503)

Источник: [tsf.h:104](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L104) · [tsf.h:105](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L105)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_8a4eb5f102dd917f"></a>
## `tsf_get_presetname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@const_tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `preset_index` | `int` | Индекс пресета в массиве загруженного SoundFont, начиная с нуля. † |

**Тип результата LMX:** `@TSFDEF_const_char`.

```c
TSFDEF const char * tsf_get_presetname ( const tsf * f , int preset_index )
```

Возвращает имя предустановленного index >= 0 и < tsf_get_presetcount().

**Нативный результат:** `TSFDEF const char *`.

**Форма вызова [`tsf_get_presetname`](../audio.lm2#L201):**

```lm2
audio\TinySoundFont\tsf_get_presetname(input_f input_preset_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1518)

Источник: [tsf.h:110](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L110) · [tsf.h:111](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L111)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_2d1cec361388f64c"></a>
## `tsf_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@struct_tsf_stream` | Входной поток с пользовательским контекстом и обработчиками чтения байтов и пропуска данных вперёд. † |

**Тип результата LMX:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load ( struct tsf_stream * stream )
```

Общий method загрузки SoundFont с использованием приведенной выше structure stream.

**Нативный результат:** `TSFDEF tsf *`.

**Форма вызова [`tsf_load`](../audio.lm2#L703):**

```lm2
audio\TinySoundFont\tsf_load(input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1361)

Источник: [tsf.h:89](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L89) · [tsf.h:90](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L90)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_eff01f1da4cf7ae6"></a>
## `tsf_load_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load_filename ( const char * filename )
```

Непосредственно загрузите SoundFont из пути к файлу .sf2.

**Нативный результат:** `TSFDEF tsf *`.

**Форма вызова [`tsf_load_filename`](../audio.lm2#L113):**

```lm2
audio\TinySoundFont\tsf_load_filename(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-351)

Источник: [tsf.h:69](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L69) · [tsf.h:70](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L70)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_bc1551804c844b00"></a>
## `tsf_load_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Память, содержащая банк SoundFont SF2. † |
| `size` | `int` | Число доступных байтов во входном файловом буфере. † |

**Тип результата LMX:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load_memory ( const void * buffer , int size )
```

Загрузите SoundFont из блока memory

**Нативный результат:** `TSFDEF tsf *`.

**Форма вызова [`tsf_load_memory`](../audio.lm2#L188):**

```lm2
audio\TinySoundFont\tsf_load_memory(input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-375)

Источник: [tsf.h:73](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L73) · [tsf.h:74](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L74)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e7488aa46dd5910f"></a>
## `tsf_note_off`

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

Остановить воспроизведение ноты (bank_note_off возвращает 0, если пресет не существует, в противном случае 1)

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_note_off`](../audio.lm2#L510):**

```lm2
audio\TinySoundFont\tsf_note_off(input_f input_preset_index input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1667)

Источник: [tsf.h:178](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L178) · [tsf.h:180](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7b29f6374cd9f265"></a>
## `tsf_note_off_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_note_off_all ( tsf * f )
```

Остановить воспроизведение всех нот (завершить сустейном и отпустить)

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_note_off_all`](../audio.lm2#L751):**

```lm2
audio\TinySoundFont\tsf_note_off_all(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1695)

Источник: [tsf.h:183](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L183) · [tsf.h:184](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L184)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ed4d04c2447d0540"></a>
## `tsf_note_on`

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

Начало воспроизведения банка нот: номер банка инструментов (альтернативный номер предустановки preset_index) preset_number:  (альтернатива preset_index) (tsf_note_on  возвращает 0, если не удалось выделить новый голос, в противном случае 1) (tsf_bank_note_on  возвращает 0, если пресет не существует или выделение не удалось, в противном случае 1)

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_note_on`](../audio.lm2#L546):**

```lm2
audio\TinySoundFont\tsf_note_on(input_f input_preset_index input_key input_vel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1553)

Источник: [tsf.h:167](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L167) · [tsf.h:175](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L175)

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

**Форма вызова [`tsf_render_float`](../audio.lm2#L642):**

```lm2
audio\TinySoundFont\tsf_render_float(input_f input_buffer input_samples input_CPP_DEFAULT0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1738)

Источник: [tsf.h:196](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L196)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_35a64b7fc0b0dff8"></a>
## `tsf_render_short`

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

Рендеринг выходных выборок в buffer. Вы можете визуализировать либо как signed значения bit 16 (tsf_render_short), либо как значения bit 32 float (tsf_render_float) flag_mixing: , если 0 сначала очищает buffer, в противном случае смешивайте с существующими данными).

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_render_short`](../audio.lm2#L661):**

```lm2
audio\TinySoundFont\tsf_render_short(input_f input_buffer input_samples input_CPP_DEFAULT0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1710)

Источник: [tsf.h:189](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L189) · [tsf.h:195](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L195)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_67ce18d22980401c"></a>
## `tsf_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_reset ( tsf * f )
```

Немедленно остановите воспроизведение всех нот и сбросьте все parameter канала.

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_reset`](../audio.lm2#L757):**

```lm2
audio\TinySoundFont\tsf_reset(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1494)

Источник: [tsf.h:101](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L101) · [tsf.h:102](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L102)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_bcd2e06d1ba68838"></a>
## `tsf_set_max_voices`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `max_voices` | `int` | максимальное число для предварительного выделения и установки ограничения на |

**Тип результата LMX:** `TSFDEF_int`.

```c
TSFDEF int tsf_set_max_voices ( tsf * f , int max_voices )
```

Установите максимальное количество голосов для одновременного воспроизведения. В зависимости от звукового фонда одна нота может вызвать запуск множества новых голосов, поэтому не делайте это число слишком маленьким, иначе звуки могут не воспроизводиться. (tsf_set_max_voices возвращает 0, если выделение не удалось, в противном случае 1)

**Нативный результат:** `TSFDEF int`.

**Форма вызова [`tsf_set_max_voices`](../audio.lm2#L373):**

```lm2
audio\TinySoundFont\tsf_set_max_voices(input_f input_max_voices)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1540)

Источник: [tsf.h:160](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L160) · [tsf.h:165](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L165)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7119b990a0e5d12c"></a>
## `tsf_set_output`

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

Безопасность резьбы:

1. Рендеринг/голоса:

Ваш аудиовыход, который вызывает function tsf_render*, скорее всего, будет работать в другом thread, чем тот, в котором вызываются function воспроизведения tsf_note*. В этом случае необходимо использовать какой-то элемент управления параллелизмом, например mutex, чтобы они не вызывались одновременно.
Альтернативно, вы можете заранее выделить максимальное количество голосов, которые могут воспроизводиться одновременно, вызвав tsf_set_max_voices после загрузки.
Таким образом, перераспределение memory не произойдет во время tsf_note_on, а TSF должен стать в основном thread-safe.
Существует теоретическая вероятность того, что конечные ноты окажут негативное влияние на голос, воспроизводимый в данный момент, но это трудно сказать.
Также имейте в виду, что это не тестировалось.

2. Каналы:

Вызовы function tsf_channel_set_... могут выделять новые каналы, если ранее не использовался канал с таким номером. Обязательно создайте все каналы вначале, если вы вызываете tsf_render* из другого thread.

Настройте parameter method рендеринга голоса global_gain_db: прирост громкости в децибелах (>0 означает выше, <0 означает ниже)

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_set_output`](../audio.lm2#L269):**

```lm2
audio\TinySoundFont\tsf_set_output(input_f input_outputmode input_samplerate input_CPP_DEFAULT0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1528)

Источник: [tsf.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L127) · [tsf.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L154)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_0427211921e9adb4"></a>
## `tsf_set_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@tsf` | Состояние синтезатора SoundFont, включая инструменты и голоса. † |
| `global_gain` | `float` | желаемый объем, где 1.0 равен 100% |

**Тип результата LMX:** `TSFDEF_void`.

```c
TSFDEF void tsf_set_volume ( tsf * f , float global_gain )
```

Установите глобальный выигрыш как коэффициент объема

**Нативный результат:** `TSFDEF void`.

**Форма вызова [`tsf_set_volume`](../audio.lm2#L282):**

```lm2
audio\TinySoundFont\tsf_set_volume(input_f input_global_gain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tsf.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1535)

Источник: [tsf.h:156](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L156) · [tsf.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L158)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)
