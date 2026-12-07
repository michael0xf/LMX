# media:TinySoundFont — справка по методам

Закреплённая версия исходников: `header v0.9; pinned commit`. Лицензия: MIT (TinySoundFont); Zlib (TinyMidiLoader, встроен в tml.h).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_5afbbd2e0744d75a"></a>
## `tml_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tml_message *` | Параметр исходного C-объявления. |

```c
TMLDEF void tml_free ( tml_message * f )
```

Освободите всю memory связанного списка сообщений (также можно вызвать free() вручную)

**Native result:** `TMLDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tml_free(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tml.h:140](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L140) · [tml.h:141](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L141)


<a id="method-capi_4ad8a8d6d2152512"></a>
## `tml_get_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `first_message` | `tml_message *` | Параметр исходного C-объявления. |
| `used_channels` | `int *` | Будет установлено количество каналов, воспроизводящих ноты. |
| `used_programs` | `int *` | Будет установлено количество используемых различных программ. |
| `total_notes` | `int *` | Будет установлено общее количество примечаний к сообщениям. |
| `time_first_note` | `unsigned int *` | Будет установлено время первой заметки в сообщении. |
| `time_length` | `unsigned int *` | Будет установлено общее время в миллисекундах. |

```c
TMLDEF int tml_get_info ( tml_message * first_message , int * used_channels , int * used_programs , int * total_notes , unsigned int * time_first_note , unsigned int * time_length )
```

Получите информацию об этом загруженном файле MIDI, возвращает количество нот. NULL может быть передан для любого pointer выходного значения, если он не нужен. (т. е. 1, если используется канал 15, а не другой)

**Native result:** `TMLDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tml_get_info(first_message := input_first_message; used_channels := input_used_channels; used_programs := input_used_programs; total_notes := input_total_notes; time_first_note := input_time_first_note; time_length := input_time_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tml.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L127) · [tml.h:135](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L135)


<a id="method-capi_7a84557756d9192b"></a>
## `tml_get_tempo_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `set_tempo_message` | `tml_message *` | Параметр исходного C-объявления. |

```c
TMLDEF int tml_get_tempo_value ( tml_message * set_tempo_message )
```

Считайте значение темпа (микросекунды на четвертную ноту) из сообщения type TML_SET_TEMPO.

**Native result:** `TMLDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tml_get_tempo_value(set_tempo_message := input_set_tempo_message)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tml.h:137](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L137) · [tml.h:138](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L138)


<a id="method-capi_ddc63b9a40b06947"></a>
## `tml_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `struct tml_stream *` | Параметр исходного C-объявления. |

```c
TMLDEF tml_message * tml_load ( struct tml_stream * stream )
```

Общий method загрузки Midi с использованием приведенной выше structure stream.

**Native result:** `TMLDEF tml_message *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tml_load(stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tml.h:153](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L153) · [tml.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L154)


<a id="method-capi_c493c7a42dd2b68f"></a>
## `tml_load_filename`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |

```c
TMLDEF tml_message * tml_load_filename ( const char * filename )
```

Непосредственно загрузите файл MIDI по пути к файлу .mid.

**Native result:** `TMLDEF tml_message *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tml_load_filename(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tml.h:120](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L120) · [tml.h:121](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L121)


<a id="method-capi_8f224458342e90f4"></a>
## `tml_load_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const void *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |

```c
TMLDEF tml_message * tml_load_memory ( const void * buffer , int size )
```

Загрузите файл MIDI из блока memory.

**Native result:** `TMLDEF tml_message *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tml_load_memory(buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tml.h:124](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L124) · [tml.h:125](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L125)


<a id="method-capi_89daeabab65789da"></a>
## `tml_load_tsf_stream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `struct tsf_stream *` | Параметр исходного C-объявления. |

```c
TMLDEF tml_message * tml_load_tsf_stream ( struct tsf_stream * stream )
```

**Native result:** `TMLDEF tml_message *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tml_load_tsf_stream(stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tml.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2e9ece13cafbdf3"></a>
## `tsf_active_voice_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_active_voice_count ( tsf * f )
```

Возвращает количество активных голосов

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_active_voice_count(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:186](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L186) · [tsf.h:187](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L187)


<a id="method-capi_85175a4c92ab2315"></a>
## `tsf_bank_get_presetname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `const tsf *` | Параметр исходного C-объявления. |
| `bank` | `int` | Параметр исходного C-объявления. |
| `preset_number` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF const char * tsf_bank_get_presetname ( const tsf * f , int bank , int preset_number )
```

Возвращает имя пресета по банку и номеру пресета.

**Native result:** `TSFDEF const char *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_bank_get_presetname(f := input_f; bank := input_bank; preset_number := input_preset_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:113](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L113) · [tsf.h:114](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L114)


<a id="method-capi_ffac70403c7a305e"></a>
## `tsf_bank_note_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `bank` | `int` | Параметр исходного C-объявления. |
| `preset_number` | `int` | Параметр исходного C-объявления. |
| `key` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_bank_note_off ( tsf * f , int bank , int preset_number , int key )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_bank_note_off(f := input_f; bank := input_bank; preset_number := input_preset_number; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:181](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca5d802ff3da1cf9"></a>
## `tsf_bank_note_on`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `bank` | `int` | Параметр исходного C-объявления. |
| `preset_number` | `int` | Параметр исходного C-объявления. |
| `key` | `int` | Параметр исходного C-объявления. |
| `vel` | `float` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_bank_note_on ( tsf * f , int bank , int preset_number , int key , float vel )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_bank_note_on(f := input_f; bank := input_bank; preset_number := input_preset_number; key := input_key; vel := input_vel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:176](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8797dd94873af92"></a>
## `tsf_channel_get_pan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF float tsf_channel_get_pan ( tsf * f , int channel )
```

**Native result:** `TSFDEF float`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_get_pan(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:241](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b936e162d73bae2"></a>
## `tsf_channel_get_pitchrange`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF float tsf_channel_get_pitchrange ( tsf * f , int channel )
```

**Native result:** `TSFDEF float`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchrange(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:244](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7177723fd49006ad"></a>
## `tsf_channel_get_pitchwheel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_get_pitchwheel ( tsf * f , int channel )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchwheel(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:243](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c05fcbbcaabccced"></a>
## `tsf_channel_get_preset_bank`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_get_preset_bank ( tsf * f , int channel )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_bank(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:239](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L239)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e497da609bd35e47"></a>
## `tsf_channel_get_preset_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_get_preset_index ( tsf * f , int channel )
```

Получить текущие значения, установленные на каналах

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_index(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:237](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L237) · [tsf.h:238](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L238)


<a id="method-capi_054e2cf4591ee664"></a>
## `tsf_channel_get_preset_number`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_get_preset_number ( tsf * f , int channel )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_number(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:240](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L240)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a22cdae3eeaf4418"></a>
## `tsf_channel_get_tuning`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF float tsf_channel_get_tuning ( tsf * f , int channel )
```

**Native result:** `TSFDEF float`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_get_tuning(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:245](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4be8b14810c9ad54"></a>
## `tsf_channel_get_volume`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF float tsf_channel_get_volume ( tsf * f , int channel )
```

**Native result:** `TSFDEF float`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_get_volume(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:242](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6546233be2c9254"></a>
## `tsf_channel_midi_control`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `controller` | `int` | Параметр исходного C-объявления. |
| `control_value` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_midi_control ( tsf * f , int channel , int controller , int control_value )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_midi_control(f := input_f; channel := input_channel; controller := input_controller; control_value := input_control_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:235](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_194ec59560ebb39f"></a>
## `tsf_channel_note_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `key` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_channel_note_off ( tsf * f , int channel , int key )
```

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_note_off(f := input_f; channel := input_channel; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:229](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c0f79d2ff75cf11"></a>
## `tsf_channel_note_off_all`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_channel_note_off_all ( tsf * f , int channel )
```

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_note_off_all(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:230](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L230)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b32accd926dcfba4"></a>
## `tsf_channel_note_on`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | номер канала |
| `key` | `int` | обратите внимание, что значение между 0 и 127 (60  находится в середине C) |
| `vel` | `float` | скорость как float между 0.0 (равна отметке) и 1.0 (полная) |

```c
TSFDEF int tsf_channel_note_on ( tsf * f , int channel , int key , float vel )
```

Запуск или остановка воспроизведения нот на канале (необходимо установить предустановку канала) (tsf_channel_note_on возвращает 0 в случае неудачи выделения нового голоса, в противном случае 1)

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_note_on(f := input_f; channel := input_channel; key := input_key; vel := input_vel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:223](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L223) · [tsf.h:228](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L228)


<a id="method-capi_4e5ebb1de501f411"></a>
## `tsf_channel_set_bank`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `bank` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_bank ( tsf * f , int channel , int bank )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_bank(f := input_f; channel := input_channel; bank := input_bank)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:214](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L214)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a524fcfe5fcab86e"></a>
## `tsf_channel_set_bank_preset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `bank` | `int` | Параметр исходного C-объявления. |
| `preset_number` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_bank_preset ( tsf * f , int channel , int bank , int preset_number )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_bank_preset(f := input_f; channel := input_channel; bank := input_bank; preset_number := input_preset_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:215](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04728fc46dade23e"></a>
## `tsf_channel_set_pan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `pan` | `float` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_pan ( tsf * f , int channel , float pan )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_pan(f := input_f; channel := input_channel; pan := input_pan)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:216](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85d6991570e2b95d"></a>
## `tsf_channel_set_pitchrange`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `pitch_range` | `float` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_pitchrange ( tsf * f , int channel , float pitch_range )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchrange(f := input_f; channel := input_channel; pitch_range := input_pitch_range)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:219](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_146b47c5e1f98ed6"></a>
## `tsf_channel_set_pitchwheel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `pitch_wheel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_pitchwheel ( tsf * f , int channel , int pitch_wheel )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchwheel(f := input_f; channel := input_channel; pitch_wheel := input_pitch_wheel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:218](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3516db733864dbaa"></a>
## `tsf_channel_set_presetindex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | номер канала |
| `preset_index` | `int` | index предустановки >= 0 и < tsf_get_presetcount() |

```c
TSFDEF int tsf_channel_set_presetindex ( tsf * f , int channel , int preset_index )
```

function канала более высокого уровня, настройка parameter канала preset_number: номер пресета (альтернативно preset_index) flag_mididrums: 0  для обычных каналов, в противном случае примените MIDI правила канала ударных. Bank: номер банка инструментов (альтернативно preset_index). Pan: значение стереопанорамирования от 0.0 (слева) до 1.0. (справа) (по умолчанию 0.5 в центре) объем: линейный масштабный коэффициент объема (по умолчанию 1.0 полный) pitch_wheel: положение колеса шага от 0 до 16383 (по умолчанию 8192) без изменения высоты тона) pitch_range: диапазон pitch wheel в полутонах (по умолчанию 2.0, всего +/- 2 полутона) tuning: настройка всех звучащих voices в полутонах (по умолчанию 0.0, стандартная настройка (A440)) flag_sustain: 0 завершает notes, удерживаемые sustain, и отключает удержание sustain; иначе включает его (tsf_set_preset_number и set_bank_preset возвращают 0, если preset не существует, иначе 1) (tsf_channel_set_... возвращают 0, если новому channel требовалось allocation и оно не удалось, иначе 1)

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_presetindex(f := input_f; channel := input_channel; preset_index := input_preset_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:198](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L198) · [tsf.h:212](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L212)


<a id="method-capi_d6e4eae2c1006f2f"></a>
## `tsf_channel_set_presetnumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `preset_number` | `int` | Параметр исходного C-объявления. |
| `CPP_DEFAULT0` | `int flag_mididrums` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_presetnumber ( tsf * f , int channel , int preset_number , int flag_mididrums CPP_DEFAULT0 )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_presetnumber(f := input_f; channel := input_channel; preset_number := input_preset_number; CPP_DEFAULT0 := input_CPP_DEFAULT0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:213](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bde72d49baceb0f"></a>
## `tsf_channel_set_sustain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `flag_sustain` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_sustain ( tsf * f , int channel , int flag_sustain )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_sustain(f := input_f; channel := input_channel; flag_sustain := input_flag_sustain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:221](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L221)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_881b6b9fbdd9bf25"></a>
## `tsf_channel_set_tuning`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `tuning` | `float` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_tuning ( tsf * f , int channel , float tuning )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_tuning(f := input_f; channel := input_channel; tuning := input_tuning)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:220](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L220)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0247e4e8de2c29a"></a>
## `tsf_channel_set_volume`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `volume` | `float` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_channel_set_volume ( tsf * f , int channel , float volume )
```

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_set_volume(f := input_f; channel := input_channel; volume := input_volume)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:217](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de912829bc4d2845"></a>
## `tsf_channel_sounds_off_all`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_channel_sounds_off_all ( tsf * f , int channel )
```

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_channel_sounds_off_all(f := input_f; channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:231](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L231)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25392c31f14654c5"></a>
## `tsf_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_close ( tsf * f )
```

Освободите memory, связанную с этим instance tsf.

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_close(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:98](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L98) · [tsf.h:99](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L99)


<a id="method-capi_df9a966c4510b295"></a>
## `tsf_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |

```c
TSFDEF tsf * tsf_copy ( tsf * f )
```

Скопируйте instance tsf из существующего, также используйте tsf_close, чтобы закрыть его. Все скопированные instance tsf и их исходный instance связаны между собой и используют общий звуковой шрифт. Это позволяет загрузить звуковой шрифт только один раз, но использовать его для нескольких независимых воспроизведений. (Эта function не является thread-safe без блокировки.)

**Native result:** `TSFDEF tsf *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_copy(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:92](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L92) · [tsf.h:96](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L96)


<a id="method-capi_1c8aa7870cef8a56"></a>
## `tsf_get_presetcount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `const tsf *` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_get_presetcount ( const tsf * f )
```

Возвращает количество пресетов в загруженном SoundFont.

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_get_presetcount(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:107](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L107) · [tsf.h:108](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L108)


<a id="method-capi_486b056f147d2cf9"></a>
## `tsf_get_presetindex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `const tsf *` | Параметр исходного C-объявления. |
| `bank` | `int` | Параметр исходного C-объявления. |
| `preset_number` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF int tsf_get_presetindex ( const tsf * f , int bank , int preset_number )
```

Возвращает index пресета из банка и номера пресета или -1, если он не существует в загруженном SoundFont.

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_get_presetindex(f := input_f; bank := input_bank; preset_number := input_preset_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:104](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L104) · [tsf.h:105](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L105)


<a id="method-capi_8a4eb5f102dd917f"></a>
## `tsf_get_presetname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `const tsf *` | Параметр исходного C-объявления. |
| `preset_index` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF const char * tsf_get_presetname ( const tsf * f , int preset_index )
```

Возвращает имя предустановленного index >= 0 и < tsf_get_presetcount().

**Native result:** `TSFDEF const char *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_get_presetname(f := input_f; preset_index := input_preset_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:110](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L110) · [tsf.h:111](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L111)


<a id="method-capi_2d1cec361388f64c"></a>
## `tsf_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `struct tsf_stream *` | Параметр исходного C-объявления. |

```c
TSFDEF tsf * tsf_load ( struct tsf_stream * stream )
```

Общий method загрузки SoundFont с использованием приведенной выше structure stream.

**Native result:** `TSFDEF tsf *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_load(stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:89](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L89) · [tsf.h:90](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L90)


<a id="method-capi_eff01f1da4cf7ae6"></a>
## `tsf_load_filename`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |

```c
TSFDEF tsf * tsf_load_filename ( const char * filename )
```

Непосредственно загрузите SoundFont из пути к файлу .sf2.

**Native result:** `TSFDEF tsf *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_load_filename(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:69](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L69) · [tsf.h:70](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L70)


<a id="method-capi_bc1551804c844b00"></a>
## `tsf_load_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const void *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF tsf * tsf_load_memory ( const void * buffer , int size )
```

Загрузите SoundFont из блока memory

**Native result:** `TSFDEF tsf *`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_load_memory(buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:73](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L73) · [tsf.h:74](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L74)


<a id="method-capi_e7488aa46dd5910f"></a>
## `tsf_note_off`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `preset_index` | `int` | Параметр исходного C-объявления. |
| `key` | `int` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_note_off ( tsf * f , int preset_index , int key )
```

Остановить воспроизведение ноты (bank_note_off возвращает 0, если пресет не существует, в противном случае 1)

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_note_off(f := input_f; preset_index := input_preset_index; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:178](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L178) · [tsf.h:180](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L180)


<a id="method-capi_7b29f6374cd9f265"></a>
## `tsf_note_off_all`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_note_off_all ( tsf * f )
```

Остановить воспроизведение всех нот (завершить сустейном и отпустить)

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_note_off_all(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:183](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L183) · [tsf.h:184](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L184)


<a id="method-capi_ed4d04c2447d0540"></a>
## `tsf_note_on`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `preset_index` | `int` | index предустановки >= 0 и < tsf_get_presetcount() |
| `key` | `int` | обратите внимание, что значение между 0 и 127 (60  находится в середине C) |
| `vel` | `float` | скорость как float между 0.0 (равна отметке) и 1.0 (полная) |

```c
TSFDEF int tsf_note_on ( tsf * f , int preset_index , int key , float vel )
```

Начало воспроизведения банка нот: номер банка инструментов (альтернативный номер предустановки preset_index) preset_number:  (альтернатива preset_index) (tsf_note_on  возвращает 0, если не удалось выделить новый голос, в противном случае 1) (tsf_bank_note_on  возвращает 0, если пресет не существует или выделение не удалось, в противном случае 1)

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_note_on(f := input_f; preset_index := input_preset_index; key := input_key; vel := input_vel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:167](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L167) · [tsf.h:175](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L175)


<a id="method-capi_eb73428d6a125c45"></a>
## `tsf_render_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `buffer` | `float *` | Параметр исходного C-объявления. |
| `samples` | `int` | Параметр исходного C-объявления. |
| `CPP_DEFAULT0` | `int flag_mixing` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_render_float ( tsf * f , float * buffer , int samples , int flag_mixing CPP_DEFAULT0 )
```

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_render_float(f := input_f; buffer := input_buffer; samples := input_samples; CPP_DEFAULT0 := input_CPP_DEFAULT0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:196](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35a64b7fc0b0dff8"></a>
## `tsf_render_short`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `buffer` | `short *` | целевой buffer выборок размера * output_channels * sizeof(type) |
| `samples` | `int` | количество образцов для рендеринга |
| `CPP_DEFAULT0` | `int flag_mixing` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_render_short ( tsf * f , short * buffer , int samples , int flag_mixing CPP_DEFAULT0 )
```

Рендеринг выходных выборок в buffer. Вы можете визуализировать либо как signed значения bit 16 (tsf_render_short), либо как значения bit 32 float (tsf_render_float) flag_mixing: , если 0 сначала очищает buffer, в противном случае смешивайте с существующими данными).

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_render_short(f := input_f; buffer := input_buffer; samples := input_samples; CPP_DEFAULT0 := input_CPP_DEFAULT0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:189](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L189) · [tsf.h:195](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L195)


<a id="method-capi_67ce18d22980401c"></a>
## `tsf_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |

```c
TSFDEF void tsf_reset ( tsf * f )
```

Немедленно остановите воспроизведение всех нот и сбросьте все parameter канала.

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_reset(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:101](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L101) · [tsf.h:102](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L102)


<a id="method-capi_bcd2e06d1ba68838"></a>
## `tsf_set_max_voices`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `max_voices` | `int` | максимальное число для предварительного выделения и установки ограничения на |

```c
TSFDEF int tsf_set_max_voices ( tsf * f , int max_voices )
```

Установите максимальное количество голосов для одновременного воспроизведения. В зависимости от звукового фонда одна нота может вызвать запуск множества новых голосов, поэтому не делайте это число слишком маленьким, иначе звуки могут не воспроизводиться. (tsf_set_max_voices возвращает 0, если выделение не удалось, в противном случае 1)

**Native result:** `TSFDEF int`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_set_max_voices(f := input_f; max_voices := input_max_voices)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:160](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L160) · [tsf.h:165](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L165)


<a id="method-capi_7119b990a0e5d12c"></a>
## `tsf_set_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `outputmode` | `enum TSFOutputMode` | моно или стерео и как упорядочиваются данные стереоканала |
| `samplerate` | `int` | количество выборок в секунду (выходная частота) |
| `CPP_DEFAULT0` | `float global_gain_db` | Параметр исходного C-объявления. |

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

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_set_output(f := input_f; outputmode := input_outputmode; samplerate := input_samplerate; CPP_DEFAULT0 := input_CPP_DEFAULT0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L127) · [tsf.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L154)


<a id="method-capi_0427211921e9adb4"></a>
## `tsf_set_volume`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `tsf *` | Параметр исходного C-объявления. |
| `global_gain` | `float` | желаемый объем, где 1.0 равен 100% |

```c
TSFDEF void tsf_set_volume ( tsf * f , float global_gain )
```

Установите глобальный выигрыш как коэффициент объема

**Native result:** `TSFDEF void`.

**Форма вызова:**

```lm2
audio\TinySoundFont\tsf_set_volume(f := input_f; global_gain := input_global_gain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tsf.h:156](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L156) · [tsf.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L158)
