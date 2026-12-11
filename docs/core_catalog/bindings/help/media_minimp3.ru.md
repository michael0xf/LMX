# media:minimp3 — справка по методам

Закреплённая версия исходников: `48e3a085f0e1a99446b34614e1e7f17f09dc2e82`. Лицензия: CC0-1.0.

<a id="example"></a>
## Пример на LMX · `mp3dec_detect_buf`

Попробуем определить формат по буферу из 16 нулевых байтов.

```lm2
DetectMp3:
    const_uint8_t_ptr: bytes
    return: int
    run:
        size_t: length 16
        return: audio\minimp3\mp3dec_detect_buf(bytes length)
```

Результат −4 сообщает, что не найдено ни метки ID3, ни звукового кадра MP3. Такой буфер нельзя принять за начало записи.

[`mp3dec_detect_buf`](#method-capi_7e39e65659d399ff)

## Практические примеры

- [Декодировать бесшумный кадр MP3](#scenario-more_systems_mp3_silent_frame)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_78e4e0e0ed659329"></a>
## `mp3dec_decode_frame`

Декодирует один frame MPEG, сначала находя следующий frame и пропуская любой начальный мусор или тег ID3v2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_t` | состояние декодера, инициализируемое с помощью mp3dec_init |
| `mp3` | `const_uint8_t_ptr` | buffer сжатых данных MPEG |
| `mp3_bytes` | `int` | количество byte, доступных в mp3 |
| `pcm` | `@mp3d_sample_t` | output buffer для образцов PCM или NULL для проверки только заголовка |
| `info` | `@mp3dec_frame_info_t` | получает метаданные frame; info->frame_bytes всегда установлено на количество использованных (или пропускаемых) byte, даже если возвращается 0. |

**Тип результата LMX:** `int`.

```c
int mp3dec_decode_frame ( mp3dec_t * dec , const uint8_t * mp3 , int mp3_bytes , mp3d_sample_t * pcm , mp3dec_frame_info_t * info )
```

**Результат:** количество выборок PCM на канал или 0 при ошибке/EOF

**Форма вызова [`mp3dec_decode_frame`](../audio.lm2#L56671):**

```lm2
audio\minimp3\mp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
```

**Реализация в заголовке:** [minimp3.h:1802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1802)

Источник: [minimp3.h:1791](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L1791) · [minimp3.h:36](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_decode_frame](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)


<a id="method-capi_b313b25441d4e1f5"></a>
## `mp3dec_detect`

stdio-версии обнаружения файлов, загрузки, итерации и потоковой передачи

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_detect ( const char * file_name )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_detect`](../audio.lm2#L56418):**

```lm2
audio\minimp3\mp3dec_detect(input_file_name)
```

**Реализация в заголовке:** [minimp3_ex.h:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1429)

Источник: [minimp3_ex.h:128](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L128) · [minimp3_ex.h:129](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_detect](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)


<a id="method-capi_7e39e65659d399ff"></a>
## `mp3dec_detect_buf`

определить format mp3/mpa

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_uint8_t_ptr` | Входная память со сжатыми кадрами MPEG-звука. † |
| `buf_size` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_detect_buf ( const uint8_t * buf , size_t buf_size )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_detect_buf`](../audio.lm2#L56468):**

```lm2
audio\minimp3\mp3dec_detect_buf(input_buf input_buf_size)
```

**Реализация в заголовке:** [minimp3_ex.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-285)

Источник: [minimp3_ex.h:111](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L111) · [minimp3_ex.h:112](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_detect_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)


<a id="method-capi_b5821f136a1da6ac"></a>
## `mp3dec_detect_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `io` | `@mp3dec_io_t` | Обработчики чтения и перемещения, каждый со своим контекстом приложения. † |
| `buf` | `@uint8_t` | Рабочий входной буфер, заполняемый сжатыми байтами через обработчики ввода-вывода. † |
| `buf_size` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_detect_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_detect_cb`](../audio.lm2#L56614):**

```lm2
audio\minimp3\mp3dec_detect_cb(input_io input_buf input_buf_size)
```

**Реализация в заголовке:** [minimp3_ex.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-290)

Источник: [minimp3_ex.h:113](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_detect_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)


<a id="method-capi_4dc354e12a705be6"></a>
## `mp3dec_detect_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const_wchar_t_ptr` | Путь к файлу MPEG-звука в виде строки из широких символов. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_detect_w ( const wchar_t * file_name )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_detect_w`](../audio.lm2#L56428):**

```lm2
audio\minimp3\mp3dec_detect_w(input_file_name)
```

**Реализация в заголовке:** [minimp3_ex.h:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1483)

Источник: [minimp3_ex.h:134](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_detect_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)


<a id="method-capi_e09c6536df236407"></a>
## `mp3dec_ex_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата. † |

```c
void mp3dec_ex_close ( mp3dec_ex_t * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`mp3dec_ex_close`](../audio.lm2#L56801):**

```lm2
audio\minimp3\mp3dec_ex_close(input_dec)
```

**Реализация в заголовке — варианты исходников:** [minimp3_ex.h:1466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1466) · [minimp3_ex.h:1519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1519)

Источник: [minimp3_ex.h:123](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_ex_close](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)


<a id="method-capi_52d2135103a491db"></a>
## `mp3dec_ex_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата. † |
| `file_name` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `int` | Маска параметров декодера: переход по байтам или отсчётам и возможность пропустить начальное сканирование длительности. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_ex_open ( mp3dec_ex_t * dec , const char * file_name , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_ex_open`](../audio.lm2#L56513):**

```lm2
audio\minimp3\mp3dec_ex_open(input_dec input_file_name input_flags)
```

**Реализация в заголовке:** [minimp3_ex.h:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1456)

Источник: [minimp3_ex.h:132](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_ex_open](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)


<a id="method-capi_bbb82ed76de042e8"></a>
## `mp3dec_ex_open_buf`

потоковый декодер с возможностью поиска

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата. † |
| `buf` | `const_uint8_t_ptr` | Входная память со сжатыми кадрами MPEG-звука. † |
| `buf_size` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `flags` | `int` | Маска параметров декодера: переход по байтам или отсчётам и возможность пропустить начальное сканирование длительности. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_ex_open_buf ( mp3dec_ex_t * dec , const uint8_t * buf , size_t buf_size , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_ex_open_buf`](../audio.lm2#L56530):**

```lm2
audio\minimp3\mp3dec_ex_open_buf(input_dec input_buf input_buf_size input_flags)
```

**Реализация в заголовке:** [minimp3_ex.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-737)

Источник: [minimp3_ex.h:120](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L120) · [minimp3_ex.h:121](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_ex_open_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)


<a id="method-capi_56c1d346c362e5a7"></a>
## `mp3dec_ex_open_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата. † |
| `io` | `@mp3dec_io_t` | Обработчики чтения и перемещения, каждый со своим контекстом приложения. † |
| `flags` | `int` | Маска параметров декодера: переход по байтам или отсчётам и возможность пропустить начальное сканирование длительности. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_ex_open_cb ( mp3dec_ex_t * dec , mp3dec_io_t * io , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_ex_open_cb`](../audio.lm2#L56572):**

```lm2
audio\minimp3\mp3dec_ex_open_cb(input_dec input_io input_flags)
```

**Реализация в заголовке:** [minimp3_ex.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1064)

Источник: [minimp3_ex.h:122](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_ex_open_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)


<a id="method-capi_9bc6cfce8e6365db"></a>
## `mp3dec_ex_open_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата. † |
| `file_name` | `const_wchar_t_ptr` | Путь к файлу MPEG-звука в виде строки из широких символов. † |
| `flags` | `int` | Маска параметров декодера: переход по байтам или отсчётам и возможность пропустить начальное сканирование длительности. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_ex_open_w ( mp3dec_ex_t * dec , const wchar_t * file_name , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_ex_open_w`](../audio.lm2#L56544):**

```lm2
audio\minimp3\mp3dec_ex_open_w(input_dec input_file_name input_flags)
```

**Реализация в заголовке:** [minimp3_ex.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1510)

Источник: [minimp3_ex.h:137](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_ex_open_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)


<a id="method-capi_d90207d202d0351e"></a>
## `mp3dec_ex_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата. † |
| `buf` | `@mp3d_sample_t` | Целевой массив декодированных PCM-отсчётов с вместимостью для запрошенного числа отсчётов. † |
| `samples` | `size_t` | Запрошенное число отдельных PCM-отсчётов, включая отсчёты всех каналов. † |

**Тип результата LMX:** `size_t`.

```c
size_t mp3dec_ex_read ( mp3dec_ex_t * dec , mp3d_sample_t * buf , size_t samples )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mp3dec_ex_read`](../audio.lm2#L56558):**

```lm2
audio\minimp3\mp3dec_ex_read(input_dec input_buf input_samples)
```

**Реализация в заголовке:** [minimp3_ex.h:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1037)

Источник: [minimp3_ex.h:126](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_ex_read](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)


<a id="method-capi_b27b07194f0c01b3"></a>
## `mp3dec_ex_read_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата. † |
| `buf` | `@@mp3d_sample_t` | Принимает указатель на доступный участок PCM-отсчётов текущего кадра во внутреннем буфере декодера. † |
| `frame_info` | `@mp3dec_frame_info_t` | Принимает размер кадра в байтах, число каналов, частоту дискретизации, слой MPEG и битрейт. † |
| `max_samples` | `size_t` | Максимальное число отдельных PCM-отсчётов всех каналов, выдаваемых из этого кадра. † |

**Тип результата LMX:** `size_t`.

```c
size_t mp3dec_ex_read_frame ( mp3dec_ex_t * dec , mp3d_sample_t * * buf , mp3dec_frame_info_t * frame_info , size_t max_samples )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mp3dec_ex_read_frame`](../audio.lm2#L56588):**

```lm2
audio\minimp3\mp3dec_ex_read_frame(input_dec input_buf input_frame_info input_max_samples)
```

**Реализация в заголовке:** [minimp3_ex.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-937)

Источник: [minimp3_ex.h:125](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_ex_read_frame](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)


<a id="method-capi_006e1e36ac88decf"></a>
## `mp3dec_ex_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата. † |
| `position` | `uint64_t` | Целевое байтовое смещение потока или индекс декодированного отсчёта согласно режиму перехода, выбранному при открытии декодера. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_ex_seek ( mp3dec_ex_t * dec , uint64_t position )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_ex_seek`](../audio.lm2#L56600):**

```lm2
audio\minimp3\mp3dec_ex_seek(input_dec input_position)
```

**Реализация в заголовке:** [minimp3_ex.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-781)

Источник: [minimp3_ex.h:124](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_ex_seek](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)


<a id="method-capi_688dd86b048a6b71"></a>
## `mp3dec_f32_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `const_float_ptr` | Входные звуковые отсчёты с плавающей точкой. † |
| `out` | `@int16_t` | Целевой массив знаковых 16-битных PCM-отсчётов. † |
| `num_samples` | `int` | Число преобразуемых отдельных отсчётов. † |

```c
void mp3dec_f32_to_s16 ( const float * in , int16_t * out , int num_samples )
```

**Нативный результат:** `void`.

**Форма вызова [`mp3dec_f32_to_s16`](../audio.lm2#L56455):**

```lm2
audio\minimp3\mp3dec_f32_to_s16(input_in input_out input_num_samples)
```

**Реализация в заголовке:** [minimp3.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1899)

Источник: [minimp3.h:34](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_f32_to_s16](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)


<a id="method-capi_826d8c880af3e96c"></a>
## `mp3dec_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_t` | Состояние синтеза MP3 с историей фильтров и резервуаром сжатых данных. † |

```c
void mp3dec_init ( mp3dec_t * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`mp3dec_init`](../audio.lm2#L56810):**

```lm2
audio\minimp3\mp3dec_init(input_dec)
```

**Реализация в заголовке:** [minimp3.h:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1786)

Источник: [minimp3.h:29](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_init](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

<a id="scenario-more_systems_mp3_silent_frame"></a>
**Декодировать бесшумный кадр MP3**

Составим кадр MPEG-1 Layer III с частотой 44,1 кГц и нулевыми аудиоданными. Декодер получает один целый кадр из 417 байтов.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMp3SilentFrame:
    return: int
    run:
        [417]uchar: frame
        Standard\memset(@frame[0] 0 417)
        frame[0] := 0xff
        frame[1] := 0xfb
        frame[2] := 0x90
        audio\minimp3\mp3dec_t: decoder
        audio\minimp3\mp3dec_frame_info_t: info
        [2304]short: pcm
        audio\minimp3\mp3dec_init(@decoder)
        int: samples audio\minimp3\mp3dec_decode_frame(@decoder @frame[0] 417 @pcm[0] @info)
        Standard\assert(samples = 1152 && info\channels = 2 && info\hz = 44100)
        Standard\assert(info\frame_bytes = 417)
        int: i 0
        while: i < samples * info\channels
            Standard\assert(pcm[i] = 0)
            i += 1
        Standard\puts("MP3: 1152 silent stereo samples at 44100 Hz")
        return: 0
```

Результат — 1152 стереоотсчёта на канал, все значения PCM равны нулю. Метаданные показывают два канала и частоту 44100 Гц.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_48960870eab676e3"></a>
## `mp3dec_iterate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `callback` | `MP3D_ITERATE_CB` | Обработчик каждого сжатого кадра, получающий его байтовое смещение, размер и разобранные сведения о формате MPEG-звука. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_iterate ( const char * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_iterate`](../audio.lm2#L56442):**

```lm2
audio\minimp3\mp3dec_iterate(input_file_name input_callback input_user_data)
```

**Реализация в заголовке:** [minimp3_ex.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1447)

Источник: [minimp3_ex.h:131](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_iterate](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)


<a id="method-capi_5c23372f0261e08c"></a>
## `mp3dec_iterate_buf`

перебирать frame

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_uint8_t_ptr` | Входная память со сжатыми кадрами MPEG-звука. † |
| `buf_size` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `callback` | `MP3D_ITERATE_CB` | Обработчик каждого сжатого кадра, получающий его байтовое смещение, размер и разобранные сведения о формате MPEG-звука. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_iterate_buf ( const uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_iterate_buf`](../audio.lm2#L56485):**

```lm2
audio\minimp3\mp3dec_iterate_buf(input_buf input_buf_size input_callback input_user_data)
```

**Реализация в заголовке:** [minimp3_ex.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-557)

Источник: [minimp3_ex.h:117](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L117) · [minimp3_ex.h:118](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_iterate_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)


<a id="method-capi_e2a7abe504114a0c"></a>
## `mp3dec_iterate_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `io` | `@mp3dec_io_t` | Обработчики чтения и перемещения, каждый со своим контекстом приложения. † |
| `buf` | `@uint8_t` | Рабочий входной буфер, заполняемый сжатыми байтами через обработчики ввода-вывода. † |
| `buf_size` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `callback` | `MP3D_ITERATE_CB` | Обработчик каждого сжатого кадра, получающий его байтовое смещение, размер и разобранные сведения о формате MPEG-звука. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_iterate_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_iterate_cb`](../audio.lm2#L56632):**

```lm2
audio\minimp3\mp3dec_iterate_cb(input_io input_buf input_buf_size input_callback input_user_data)
```

**Реализация в заголовке:** [minimp3_ex.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-597)

Источник: [minimp3_ex.h:119](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_iterate_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)


<a id="method-capi_49daa7512a1cc6a1"></a>
## `mp3dec_iterate_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const_wchar_t_ptr` | Путь к файлу MPEG-звука в виде строки из широких символов. † |
| `callback` | `MP3D_ITERATE_CB` | Обработчик каждого сжатого кадра, получающий его байтовое смещение, размер и разобранные сведения о формате MPEG-звука. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_iterate_w ( const wchar_t * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_iterate_w`](../audio.lm2#L56499):**

```lm2
audio\minimp3\mp3dec_iterate_w(input_file_name input_callback input_user_data)
```

**Реализация в заголовке:** [minimp3_ex.h:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1501)

Источник: [minimp3_ex.h:136](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_iterate_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)


<a id="method-capi_412788c6a4131acd"></a>
## `mp3dec_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_t` | Состояние синтеза MP3 с историей фильтров и резервуаром сжатых данных. † |
| `file_name` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `info` | `@mp3dec_file_info_t` | Принимает выделенный буфер декодированных отсчётов, их общее число с учётом каналов и сведения о формате звука. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Обработчик хода декодирования, получающий размер входных данных, текущее байтовое смещение и сведения о формате кадра. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_load ( mp3dec_t * dec , const char * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_load`](../audio.lm2#L56650):**

```lm2
audio\minimp3\mp3dec_load(input_dec input_file_name input_info input_progress_cb input_user_data)
```

**Реализация в заголовке:** [minimp3_ex.h:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1438)

Источник: [minimp3_ex.h:130](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_load](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)


<a id="method-capi_d1c3fc89c8031670"></a>
## `mp3dec_load_buf`

декодировать весь буферный блок

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_t` | Состояние синтеза MP3 с историей фильтров и резервуаром сжатых данных. † |
| `buf` | `const_uint8_t_ptr` | Входная память со сжатыми кадрами MPEG-звука. † |
| `buf_size` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `info` | `@mp3dec_file_info_t` | Принимает выделенный буфер декодированных отсчётов, их общее число с учётом каналов и сведения о формате звука. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Обработчик хода декодирования, получающий размер входных данных, текущее байтовое смещение и сведения о формате кадра. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_load_buf ( mp3dec_t * dec , const uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_load_buf`](../audio.lm2#L56692):**

```lm2
audio\minimp3\mp3dec_load_buf(input_dec input_buf input_buf_size input_info input_progress_cb input_user_data)
```

**Реализация в заголовке:** [minimp3_ex.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-329)

Источник: [minimp3_ex.h:114](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L114) · [minimp3_ex.h:115](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_load_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)


<a id="method-capi_b387f78a758f511f"></a>
## `mp3dec_load_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_t` | Состояние синтеза MP3 с историей фильтров и резервуаром сжатых данных. † |
| `io` | `@mp3dec_io_t` | Обработчики чтения и перемещения, каждый со своим контекстом приложения. † |
| `buf` | `@uint8_t` | Рабочий входной буфер, заполняемый сжатыми байтами через обработчики ввода-вывода. † |
| `buf_size` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `info` | `@mp3dec_file_info_t` | Принимает выделенный буфер декодированных отсчётов, их общее число с учётом каналов и сведения о формате звука. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Обработчик хода декодирования, получающий размер входных данных, текущее байтовое смещение и сведения о формате кадра. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_load_cb ( mp3dec_t * dec , mp3dec_io_t * io , uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_load_cb`](../audio.lm2#L56732):**

```lm2
audio\minimp3\mp3dec_load_cb(input_dec input_io input_buf input_buf_size input_info input_progress_cb input_user_data)
```

**Реализация в заголовке:** [minimp3_ex.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-334)

Источник: [minimp3_ex.h:116](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_load_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)


<a id="method-capi_09ef368158620a73"></a>
## `mp3dec_load_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mp3dec_t` | Состояние синтеза MP3 с историей фильтров и резервуаром сжатых данных. † |
| `file_name` | `const_wchar_t_ptr` | Путь к файлу MPEG-звука в виде строки из широких символов. † |
| `info` | `@mp3dec_file_info_t` | Принимает выделенный буфер декодированных отсчётов, их общее число с учётом каналов и сведения о формате звука. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Обработчик хода декодирования, получающий размер входных данных, текущее байтовое смещение и сведения о формате кадра. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int mp3dec_load_w ( mp3dec_t * dec , const wchar_t * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Нативный результат:** `int`.

**Форма вызова [`mp3dec_load_w`](../audio.lm2#L56710):**

```lm2
audio\minimp3\mp3dec_load_w(input_dec input_file_name input_info input_progress_cb input_user_data)
```

**Реализация в заголовке:** [minimp3_ex.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1492)

Источник: [minimp3_ex.h:135](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: minimp3: mp3dec_load_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)
