# acoustic:quiet — справка по методам

Закреплённая версия исходников: `pinned snapshot 2019-11-15`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `quiet_encoder_get_frame_len`

Нужно передать 60 байтов за один звуковой кадр. Узнаем, сколько байтов полезных данных принимает настроенный кодировщик Quiet.

```lm2
FitsOneFrame:
    const: @audio\modem\quiet\quiet_encoder: encoder
    return: int
    run:
        size_t: capacity := audio\modem\quiet\quiet_encoder_get_frame_len(encoder)
        return: capacity >= 60
```

Если предел равен 64 байтам, сообщение помещается целиком. Для более длинного сообщения проверку повторяют после разделения на части.

[`quiet_encoder_get_frame_len`](#method-capi_c3ffab0581b752ae)

## Практические примеры

- [Передача сообщения через звуковые отсчёты](#scenario-more_science_pcm_message_roundtrip)

## Примеры вызовов

[`quiet_decoder_frame_in_progress`](#worked-capi_e38f27c7853fe360) · [`quiet_encoder_profile_filename`](#worked-capi_7b5d017764978fc6) · [`quiet_profile_keys_filename`](#worked-capi_8a4f9dcad6189c63) · [`quiet_set_last_error`](#worked-capi_d204261396b003a6)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_9a2d321a9ed965e3"></a>
## `constrained_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@sample_t` | Исходные данные операции. † |
| `src_len` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `dst` | `@sample_t` | Целевое хранилище результата операции. † |
| `dest_len` | `size_t` | Максимальное число отсчётов, помещающихся в выходной буфер. † |

**Тип результата LMX:** `size_t`.

```c
size_t constrained_write ( sample_t * src , size_t src_len , sample_t * dst , size_t dest_len )
```

**Нативный результат:** `size_t`.

**Форма вызова [`constrained_write`](../audio.lm2#L58024):**

```lm2
audio\modem\quiet\constrained_write(input_src input_src_len input_dst input_dest_len)
```

**Реализация C:** [utility.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=ru#line-29)

Источник: [common.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fcommon.h&lang=ru#line-39) · [Адаптер LMX: audio.lm2:58013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58013)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_ad517e877569b058"></a>
## `decoder_max_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@decoder` | Декодер аудиокадров с синхронизацией/демодуляцией, буферами отсчётов/символов, кольцом данных и статистикой приёма. † |

**Тип результата LMX:** `size_t`.

```c
static size_t decoder_max_len ( decoder * d )
```

**Нативный результат:** `size_t`.

**Форма вызова [`decoder_max_len`](../audio.lm2#L58256):**

```lm2
audio\modem\quiet\decoder_max_len(input_d)
```

**Реализация C:** [decoder.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-492)

Источник: [decoder.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=ru#line-62) · [Адаптер LMX: audio.lm2:58250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_52fa8c626a83b4a8"></a>
## `decoder_modem_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @decoder_options` | Конфигурация декодирования кадров: модуляция, синхронизация и контроль ошибок. † |
| `d` | `@decoder` | Декодер аудиокадров с синхронизацией/демодуляцией, буферами отсчётов/символов, кольцом данных и статистикой приёма. † |

```c
static void decoder_modem_create ( const decoder_options * opt , decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`decoder_modem_create`](../audio.lm2#L57528):**

```lm2
audio\modem\quiet\decoder_modem_create(input_opt input_d)
```

**Реализация C:** [decoder.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-185)

Источник: [decoder.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=ru#line-61) · [Адаптер LMX: audio.lm2:57520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_b20186b8f100856a"></a>
## `decoder_ofdm_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @decoder_options` | Конфигурация декодирования кадров: модуляция, синхронизация и контроль ошибок. † |
| `d` | `@decoder` | Декодер аудиокадров с синхронизацией/демодуляцией, буферами отсчётов/символов, кольцом данных и статистикой приёма. † |

```c
static void decoder_ofdm_create ( const decoder_options * opt , decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`decoder_ofdm_create`](../audio.lm2#L57536):**

```lm2
audio\modem\quiet\decoder_ofdm_create(input_opt input_d)
```

**Реализация C:** [decoder.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-151)

Источник: [decoder.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=ru#line-60) · [Адаптер LMX: audio.lm2:57520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_8389ebb082ab214c"></a>
## `decoder_on_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `header` | `@uchar` | Байты заголовка кадра от синхронизатора; этот обработчик использует флаг достоверности, а не содержимое заголовка. † |
| `header_valid` | `int` | Принял ли синхронизатор прочитанный заголовок. † |
| `payload` | `@uchar` | Прочитанные полезные байты, помещаемые в очередь приложения при успешной проверке. † |
| `payload_len` | `uint` | Длина или размер данных, на которые ссылается `payload`. † |
| `payload_valid` | `int` | Прошла ли проверка полезных данных; неудачные кадры обновляют статистику ошибок. † |
| `stats` | `framesyncstats_s` | Статистика приёма кадра, например сила сигнала, величина вектора ошибки и сдвиг несущей. † |
| `dvoid` | `@` | Объект декодера, получаемый из контекста обработчика синхронизатора. † |

**Тип результата LMX:** `int`.

```c
static int decoder_on_decode ( unsigned char * header , int header_valid , unsigned char * payload , unsigned int payload_len , int payload_valid , framesyncstats_s stats , void * dvoid )
```

**Нативный результат:** `int`.

**Форма вызова [`decoder_on_decode`](../audio.lm2#L58048):**

```lm2
audio\modem\quiet\decoder_on_decode(input_header input_header_valid input_payload input_payload_len input_payload_valid input_stats input_dvoid)
```

**Реализация C:** [decoder.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-111)

Источник: [decoder.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=ru#line-57) · [Адаптер LMX: audio.lm2:58029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_fd889c1c40dec4e1"></a>
## `demodulator_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @demodulator_options` | Настройки несущей, прореживания и фильтрации для получения комплексных символов из аудио. † |

**Тип результата LMX:** `@demodulator`.

```c
demodulator * demodulator_create ( const demodulator_options * opt )
```

**Нативный результат:** `demodulator *`.

**Форма вызова [`demodulator_create`](../audio.lm2#L58199):**

```lm2
audio\modem\quiet\demodulator_create(input_opt)
```

**Реализация C:** [demodulator.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-3)

Источник: [demodulator.h:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-5) · [Адаптер LMX: audio.lm2:58193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58193)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_3c31c1e8402d1976"></a>
## `demodulator_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@demodulator` | Состояние преобразования аудио в символы: генератор, фильтр прореживания и настройки демодуляции. † |

```c
void demodulator_destroy ( demodulator * d )
```

**Нативный результат:** `void`.

**Форма вызова [`demodulator_destroy`](../audio.lm2#L58265):**

```lm2
audio\modem\quiet\demodulator_destroy(input_d)
```

**Реализация C:** [demodulator.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-83)

Источник: [demodulator.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-9) · [Адаптер LMX: audio.lm2:58261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58261)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_3c19bf963eba24b6"></a>
## `demodulator_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@demodulator` | Состояние преобразования аудио в символы: генератор, фильтр прореживания и настройки демодуляции. † |
| `symbols` | `@float_complex` | Буфер восстановленных комплексных символов основной полосы. † |

**Тип результата LMX:** `size_t`.

```c
size_t demodulator_flush ( demodulator * d , float complex * symbols )
```

**Нативный результат:** `size_t`.

**Форма вызова [`demodulator_flush`](../audio.lm2#L57671):**

```lm2
audio\modem\quiet\demodulator_flush(input_d input_symbols)
```

**Реализация C:** [demodulator.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-69)

Источник: [demodulator.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-8) · [Адаптер LMX: audio.lm2:57664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57664)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_dacde40c894fc75f"></a>
## `demodulator_flush_symbol_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `const: @demodulator` | Состояние преобразования аудио в символы: генератор, фильтр прореживания и настройки демодуляции. † |

**Тип результата LMX:** `size_t`.

```c
size_t demodulator_flush_symbol_len ( const demodulator * d )
```

**Нативный результат:** `size_t`.

**Форма вызова [`demodulator_flush_symbol_len`](../audio.lm2#L58188):**

```lm2
audio\modem\quiet\demodulator_flush_symbol_len(input_d)
```

**Реализация C:** [demodulator.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-61)

Источник: [demodulator.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-10) · [Адаптер LMX: audio.lm2:58182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_9eef1bfd920a1ec3"></a>
## `demodulator_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@demodulator` | Состояние преобразования аудио в символы: генератор, фильтр прореживания и настройки демодуляции. † |
| `samples` | `const: @sample_t` | Входные вещественные аудиоотсчёты для демодуляции. † |
| `sample_len` | `size_t` | Число вещественных аудиоотсчётов. † |
| `symbols` | `@float_complex` | Буфер восстановленных комплексных символов основной полосы. † |

**Тип результата LMX:** `size_t`.

```c
size_t demodulator_recv ( demodulator * d , const sample_t * samples , size_t sample_len , float complex * symbols )
```

**Нативный результат:** `size_t`.

**Форма вызова [`demodulator_recv`](../audio.lm2#L57659):**

```lm2
audio\modem\quiet\demodulator_recv(input_d input_samples input_sample_len input_symbols)
```

**Реализация C:** [demodulator.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-28)

Источник: [demodulator.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-6) · [Адаптер LMX: audio.lm2:57648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57648)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_315b95c4a19a7db9"></a>
## `encoder_fillsymbols`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@encoder` | Кодер аудиокадров с состоянием формирования кадра, буферами символов/отсчётов, очередью данных и изменением частоты отсчётов. † |
| `requested_length` | `size_t` | Запрашиваемое число комплексных символов для буфера символов кодера. † |

**Тип результата LMX:** `size_t`.

```c
static size_t encoder_fillsymbols ( encoder * e , size_t requested_length )
```

**Нативный результат:** `size_t`.

**Форма вызова [`encoder_fillsymbols`](../audio.lm2#L57685):**

```lm2
audio\modem\quiet\encoder_fillsymbols(input_e input_requested_length)
```

**Реализация C:** [encoder.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-323)

Источник: [encoder.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-56) · [Адаптер LMX: audio.lm2:57676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57676)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_c67cceae77bb1d7a"></a>
## `encoder_is_assembled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@encoder` | Кодер аудиокадров с состоянием формирования кадра, буферами символов/отсчётов, очередью данных и изменением частоты отсчётов. † |

**Тип результата LMX:** `int`.

```c
static int encoder_is_assembled ( encoder * e )
```

**Нативный результат:** `int`.

**Форма вызова [`encoder_is_assembled`](../audio.lm2#L58276):**

```lm2
audio\modem\quiet\encoder_is_assembled(input_e)
```

**Реализация C:** [encoder.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-199)

Источник: [encoder.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-55) · [Адаптер LMX: audio.lm2:58270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58270)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_4e27ed8befbe9208"></a>
## `encoder_modem_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @encoder_options` | Конфигурация кодирования кадров: модуляция, формат кадров и контроль ошибок. † |
| `e` | `@encoder` | Кодер аудиокадров с состоянием формирования кадра, буферами символов/отсчётов, очередью данных и изменением частоты отсчётов. † |

```c
static void encoder_modem_create ( const encoder_options * opt , encoder * e )
```

**Нативный результат:** `void`.

**Форма вызова [`encoder_modem_create`](../audio.lm2#L57549):**

```lm2
audio\modem\quiet\encoder_modem_create(input_opt input_e)
```

**Реализация C:** [encoder.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-39)

Источник: [encoder.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-54) · [Адаптер LMX: audio.lm2:57541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_d1ba5239c587908a"></a>
## `encoder_ofdm_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @encoder_options` | Конфигурация кодирования кадров: модуляция, формат кадров и контроль ошибок. † |
| `e` | `@encoder` | Кодер аудиокадров с состоянием формирования кадра, буферами символов/отсчётов, очередью данных и изменением частоты отсчётов. † |

```c
static void encoder_ofdm_create ( const encoder_options * opt , encoder * e )
```

**Нативный результат:** `void`.

**Форма вызова [`encoder_ofdm_create`](../audio.lm2#L57557):**

```lm2
audio\modem\quiet\encoder_ofdm_create(input_opt input_e)
```

**Реализация C:** [encoder.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-3)

Источник: [encoder.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-53) · [Адаптер LMX: audio.lm2:57541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_7048fe1bb98890e1"></a>
## `modulator_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @modulator_options` | Настройки несущей, интерполяции и фильтрации для получения аудиоотсчётов из символов. † |

**Тип результата LMX:** `@modulator`.

```c
modulator * modulator_create ( const modulator_options * opt )
```

**Нативный результат:** `modulator *`.

**Форма вызова [`modulator_create`](../audio.lm2#L58210):**

```lm2
audio\modem\quiet\modulator_create(input_opt)
```

**Реализация C:** [modulator.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-3)

Источник: [modulator.h:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-3) · [Адаптер LMX: audio.lm2:58204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58204)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:3 (quiet: modulator_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-3) · [Адаптер LMX: audio.lm2:58204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58204)


<a id="method-capi_1ff71332100634c9"></a>
## `modulator_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@modulator` | Состояние преобразования символов в аудио: генератор, интерполяционный фильтр, фильтр постоянной составляющей и настройки модуляции. † |

```c
void modulator_destroy ( modulator * m )
```

**Нативный результат:** `void`.

**Форма вызова [`modulator_destroy`](../audio.lm2#L58296):**

```lm2
audio\modem\quiet\modulator_destroy(input_m)
```

**Реализация C:** [modulator.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-114)

Источник: [modulator.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-14) · [Адаптер LMX: audio.lm2:58291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58291)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:14 (quiet: modulator_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-14) · [Адаптер LMX: audio.lm2:58291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58291)


<a id="method-capi_45da342ff200580f"></a>
## `modulator_emit`

modulator_emit предполагает, что выборки достаточно велики для хранения. symbol_len * samples_per_symbol samples возвращает количество выборок, записанных в *samples.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@modulator` | Состояние преобразования символов в аудио: генератор, интерполяционный фильтр, фильтр постоянной составляющей и настройки модуляции. † |
| `symbols` | `const: @float_complex` | Комплексные символы основной полосы для преобразования в вещественные аудиоотсчёты. † |
| `symbol_len` | `size_t` | Число комплексных входных символов. † |
| `samples` | `@sample_t` | Буфер сформированных вещественных аудиоотсчётов. † |

**Тип результата LMX:** `size_t`.

```c
size_t modulator_emit ( modulator * m , const float complex * symbols , size_t symbol_len , sample_t * samples )
```

**Нативный результат:** `size_t`.

**Форма вызова [`modulator_emit`](../audio.lm2#L57704):**

```lm2
audio\modem\quiet\modulator_emit(input_m input_symbols input_symbol_len input_samples)
```

**Реализация C:** [modulator.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-50)

Источник: [modulator.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-47) · [modulator.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-6) · [Адаптер LMX: audio.lm2:57690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57690) · [modulator.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-9) · [Адаптер LMX: audio.lm2:57690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57690)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:9 (quiet: modulator_emit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-9) · [Адаптер LMX: audio.lm2:57690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57690)


<a id="method-capi_18ca618c9d3453c1"></a>
## `modulator_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@modulator` | Состояние преобразования символов в аудио: генератор, интерполяционный фильтр, фильтр постоянной составляющей и настройки модуляции. † |
| `samples` | `@sample_t` | Буфер сформированных вещественных аудиоотсчётов. † |

**Тип результата LMX:** `size_t`.

```c
size_t modulator_flush ( modulator * m , sample_t * samples )
```

**Нативный результат:** `size_t`.

**Форма вызова [`modulator_flush`](../audio.lm2#L57717):**

```lm2
audio\modem\quiet\modulator_flush(input_m input_samples)
```

**Реализация C:** [modulator.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-87)

Источник: [modulator.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-12) · [Адаптер LMX: audio.lm2:57709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:12 (quiet: modulator_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-12) · [Адаптер LMX: audio.lm2:57709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57709)


<a id="method-capi_9c69919fed5f4ddd"></a>
## `modulator_flush_sample_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@modulator` | Состояние преобразования символов в аудио: генератор, интерполяционный фильтр, фильтр постоянной составляющей и настройки модуляции. † |

**Тип результата LMX:** `size_t`.

```c
size_t modulator_flush_sample_len ( modulator * m )
```

**Нативный результат:** `size_t`.

**Форма вызова [`modulator_flush_sample_len`](../audio.lm2#L58287):**

```lm2
audio\modem\quiet\modulator_flush_sample_len(input_m)
```

**Реализация C:** [modulator.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-79)

Источник: [modulator.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-11) · [Адаптер LMX: audio.lm2:58281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58281)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:11 (quiet: modulator_flush_sample_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-11) · [Адаптер LMX: audio.lm2:58281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58281)


<a id="method-capi_0785965b2c132645"></a>
## `modulator_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@modulator` | Состояние преобразования символов в аудио: генератор, интерполяционный фильтр, фильтр постоянной составляющей и настройки модуляции. † |

```c
void modulator_reset ( modulator * m )
```

**Нативный результат:** `void`.

**Форма вызова [`modulator_reset`](../audio.lm2#L58302):**

```lm2
audio\modem\quiet\modulator_reset(input_m)
```

**Реализация C:** [modulator.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-105)

Источник: [modulator.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-13) · [Адаптер LMX: audio.lm2:58291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:13 (quiet: modulator_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-13) · [Адаптер LMX: audio.lm2:58291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58291)


<a id="method-capi_c31771ff710cb99b"></a>
## `modulator_sample_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: @modulator` | Состояние преобразования символов в аудио: генератор, интерполяционный фильтр, фильтр постоянной составляющей и настройки модуляции. † |
| `symbol_len` | `size_t` | Число комплексных входных символов. † |

**Тип результата LMX:** `size_t`.

```c
size_t modulator_sample_len ( const modulator * m , size_t symbol_len )
```

**Нативный результат:** `size_t`.

**Форма вызова [`modulator_sample_len`](../audio.lm2#L57582):**

```lm2
audio\modem\quiet\modulator_sample_len(input_m input_symbol_len)
```

**Реализация C:** [modulator.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-31)

Источник: [modulator.h:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-4) · [Адаптер LMX: audio.lm2:57574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57574)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:4 (quiet: modulator_sample_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-4) · [Адаптер LMX: audio.lm2:57574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57574)


<a id="method-capi_22afed423bac5b92"></a>
## `modulator_symbol_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: @modulator` | Состояние преобразования символов в аудио: генератор, интерполяционный фильтр, фильтр постоянной составляющей и настройки модуляции. † |
| `sample_len` | `size_t` | Число вещественных аудиоотсчётов. † |

**Тип результата LMX:** `size_t`.

```c
size_t modulator_symbol_len ( const modulator * m , size_t sample_len )
```

**Нативный результат:** `size_t`.

**Форма вызова [`modulator_symbol_len`](../audio.lm2#L57570):**

```lm2
audio\modem\quiet\modulator_symbol_len(input_m input_sample_len)
```

**Реализация C:** [modulator.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-39)

Источник: [modulator.h:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-5) · [Адаптер LMX: audio.lm2:57562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57562)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:5 (quiet: modulator_symbol_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-5) · [Адаптер LMX: audio.lm2:57562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57562)


<a id="method-capi_f4085ccd11cfc023"></a>
## `ofdm_subcarriers_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @ofdm_options` | Конфигурация OFDM с размещением поднесущих, защитных и пилотных позиций. † |

**Тип результата LMX:** `@uchar`.

```c
unsigned char * ofdm_subcarriers_create ( const ofdm_options * opt )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`ofdm_subcarriers_create`](../audio.lm2#L58220):**

```lm2
audio\modem\quiet\ofdm_subcarriers_create(input_opt)
```

**Реализация C:** [utility.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=ru#line-3)

Источник: [common.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fcommon.h&lang=ru#line-38) · [Адаптер LMX: audio.lm2:58215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58215)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_bdecd1db82e8fb92"></a>
## `quiet_decoder_checksum_fails`

Возвращает количество неудачных frame

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `const: @quiet_decoder` | object декодера  quiet_decoder_checksum_fails возвращает общее количество декодированных frame, контрольная сумма которых не удалась за время существования декодера. |

**Тип результата LMX:** `uint`.

```c
unsigned int quiet_decoder_checksum_fails ( const quiet_decoder * d )
```

**Результат:** Общее количество полученных frame с неверными контрольными суммами

**Форма вызова [`quiet_decoder_checksum_fails`](../audio.lm2#L58233):**

```lm2
audio\modem\quiet\quiet_decoder_checksum_fails(input_d)
```

**Реализация C:** [decoder.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-3)

Источник: [quiet.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1074) · [Адаптер LMX: audio.lm2:58225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58225) · [quiet.h:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1083) · [Адаптер LMX: audio.lm2:58225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1083 (quiet: quiet_decoder_checksum_fails)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1083) · [Адаптер LMX: audio.lm2:58225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58225)


<a id="method-capi_fe5577b0148ecc62"></a>
## `quiet_decoder_close`

Закрыть декодер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера  quiet_decoder_close закрывает object декодера. Будущие вызовы quiet_decoder_consume по-прежнему будут пытаться выполнить процесс декодирования, но не будут помещать декодированные frame в queue приема, например. они становятся ресурсоемкими для процессора и не работают. Любые ранее поставленные в queue frame по-прежнему могут быть прочитаны quiet_decoder_recv, и как только queue приема станет пустой, quiet_decoder_recv установит последнюю ошибку в quiet_closed. |

```c
void quiet_decoder_close ( quiet_decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_close`](../audio.lm2#L58342):**

```lm2
audio\modem\quiet\quiet_decoder_close(input_d)
```

**Реализация C:** [decoder.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-686)

Источник: [quiet.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1060) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1072) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1072 (quiet: quiet_decoder_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1072) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)


<a id="method-capi_c6f5cf553f50c19e"></a>
## `quiet_decoder_consume`

Подача полученных образцов звука в декодер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера |
| `samplebuf` | `const: @quiet_sample_t` | array сэмплов, полученных со звуковой карты |
| `sample_len` | `size_t` | количество выборок в samplebuf  quiet_decoder_consume потребляет образцы звука и декодирует их в frame. Это могут быть сэмплы, полученные непосредственно из звукового файла, микрофона звуковой карты или любого другого источника, который может принимать quiet_sample_t (float).  . Если вы используете звуковую карту, рекомендуется использовать наибольший предлагаемый размер блока. Обычно это образцы 16384. Большие размеры блоков помогут скрыть неравномерные задержки в процессе декодирования и обеспечить более плавный прием за счет более длительных задержек. |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t quiet_decoder_consume ( quiet_decoder * d , const quiet_sample_t * samplebuf , size_t sample_len )
```

**Результат:** количество использованных выборок или 0, если декодер закрыт

**Форма вызова [`quiet_decoder_consume`](../audio.lm2#L57737):**

```lm2
audio\modem\quiet\quiet_decoder_consume(input_d input_samplebuf input_sample_len)
```

**Реализация C:** [decoder.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-500)

Источник: [quiet.h:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1008) · [Адаптер LMX: audio.lm2:57722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57722) · [quiet.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1025) · [Адаптер LMX: audio.lm2:57722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57722)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1025 (quiet: quiet_decoder_consume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1025) · [Адаптер LMX: audio.lm2:57722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57722)


<a id="method-capi_db2a165a7edcd4a0"></a>
## `quiet_decoder_consume_stats`

Получить статистику с последнего звонка на номер quiet_decoder_consume.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера |
| `num_frames` | `@size_t` | количество frame по возвращаемому pointer  quiet_decoder_consume_stats возвращает подробную информацию о процессе декодирования с момента последнего вызова quiet_decoder_consume_stats. Он сохранит информацию о frame размером до 8. Сюда входят frame, у которых не удалось получить контрольную сумму. Если quiet_decoder_consume нашел более 8 frame, то будет сохранена информация только о первых frame 8.  Чтобы использовать эту function, quiet_decoder_enable_stats необходимо вызвать для object декодера перед вызовом quiet_decoder_consume.  Эту function необходимо вызывать из того же thread, который вызывает quiet_decoder_consume. |

**Тип результата LMX:** `const: @quiet_decoder_frame_stats`.

```c
const quiet_decoder_frame_stats * quiet_decoder_consume_stats ( quiet_decoder * d , size_t * num_frames )
```

**Результат:** quiet_decoder_frame_stats, который представляет собой array структур, содержащих информацию о статистике, длиной num_frames.

**Форма вызова [`quiet_decoder_consume_stats`](../audio.lm2#L57756):**

```lm2
audio\modem\quiet\quiet_decoder_consume_stats(input_d input_num_frames)
```

**Реализация C:** [decoder.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-360)

Источник: [quiet.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1085) · [Адаптер LMX: audio.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57742) · [quiet.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1106) · [Адаптер LMX: audio.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57742)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1106 (quiet: quiet_decoder_consume_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1106) · [Адаптер LMX: audio.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57742)


<a id="method-capi_ba4d7f20467a9a84"></a>
## `quiet_decoder_create`

Создать декодер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @quiet_decoder_options` | quiet_decoder_options, содержащий конфигурацию декодера. |
| `sample_rate` | `float` | Частота дискретизации, которую будет потреблять декодер  quiet_decoder_create создает и инициализирует новый декодер libquiet для заданного набора параметров и частоты дискретизации.  Рекомендуется использовать частоту дискретизации вашего устройства по умолчанию, чтобы избежать возможной неявной повторной выборки, которая может исказить сэмплы. |

**Тип результата LMX:** `@quiet_decoder`.

```c
quiet_decoder * quiet_decoder_create ( const quiet_decoder_options * opt , float sample_rate )
```

**Результат:** pointer на новый object декодера или NULL, если создание не удалось.

**Форма вызова [`quiet_decoder_create`](../audio.lm2#L57598):**

```lm2
audio\modem\quiet\quiet_decoder_create(input_opt input_sample_rate)
```

**Реализация C:** [decoder.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-229)

Источник: [quiet.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-924) · [Адаптер LMX: audio.lm2:57587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57587) · [quiet.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-937) · [Адаптер LMX: audio.lm2:57587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57587)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:937 (quiet: quiet_decoder_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-937) · [Адаптер LMX: audio.lm2:57587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57587)


<a id="method-capi_f1c752e91ae89f36"></a>
## `quiet_decoder_destroy`

Уничтожить декодер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера  quiet_decoder_destroy освобождает все ресурсы, выделенные quiet_decoder. После вызова этой function пользователь не должен вызывать какие-либо другие function декодера. |

```c
void quiet_decoder_destroy ( quiet_decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_destroy`](../audio.lm2#L58350):**

```lm2
audio\modem\quiet\quiet_decoder_destroy(input_d)
```

**Реализация C:** [decoder.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-698)

Источник: [quiet.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1137) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1145) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1145 (quiet: quiet_decoder_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1145) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)


<a id="method-capi_c980e43f2e54ca8b"></a>
## `quiet_decoder_disable_stats`

Отключить сбор статистики

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера  quiet_decoder_disable_stats освобождает всю memory, связанную со сбором статистики. |

```c
void quiet_decoder_disable_stats ( quiet_decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_disable_stats`](../audio.lm2#L58357):**

```lm2
audio\modem\quiet\quiet_decoder_disable_stats(input_d)
```

**Реализация C:** [decoder.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-327)

Источник: [quiet.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1124) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1131) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1131 (quiet: quiet_decoder_disable_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1131) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)


<a id="method-capi_6fab40cb7b8d23ca"></a>
## `quiet_decoder_enable_stats`

Включить сбор статистики

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера  quiet_decoder_enable_stats выделяет необходимую memory, необходимую для сохранения символов и другой информации при декодировании каждого frame. Это также добавляет небольшие накладные расходы, необходимые для копирования этой информации во внутренний buffer.  По умолчанию сбор статистики отключен. Следовательно, если пользователь хочет использовать quiet_decoder_consume_stats, ему необходимо сначала вызвать quiet_decoder_enable_stats. |

```c
void quiet_decoder_enable_stats ( quiet_decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_enable_stats`](../audio.lm2#L58366):**

```lm2
audio\modem\quiet\quiet_decoder_enable_stats(input_d)
```

**Реализация C:** [decoder.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-310)

Источник: [quiet.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1110) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1122) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1122 (quiet: quiet_decoder_enable_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1122) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)


<a id="method-capi_cc7c34e4bb9b11a3"></a>
## `quiet_decoder_flush`

Сбросить существующее состояние через декодер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера  quiet_decoder_flush очищает все внутренние buffer и пытается их декодировать.  Эту function необходимо вызывать только после остановки звукового stream. Это особенно полезно для чтения из звуковых файлов, где нет завершающих семплов, в "push" декодированные данные через фильтры декодера. |

```c
void quiet_decoder_flush ( quiet_decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_flush`](../audio.lm2#L58375):**

```lm2
audio\modem\quiet\quiet_decoder_flush(input_d)
```

**Реализация C:** [decoder.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-615)

Источник: [quiet.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1047) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1058) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1058 (quiet: quiet_decoder_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1058) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)


<a id="method-capi_e38f27c7853fe360"></a>
## `quiet_decoder_frame_in_progress`

Проверьте, вероятно ли получен frame

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера  quiet_decoder_frame_in_progress определяет, вероятно ли, что frame находится в процессе получения. Он проверяет информацию в процессе декодирования и будет иметь отношение к последнему вызову quiet_decoder_consume. Нет никакой гарантии точности этой function, и могут возникнуть как ложноотрицательные, так и ложноположительные результаты.  Выходные данные этой function могут быть полезны, чтобы избежать коллизий, когда две пары кодеров/декодеров используют один и тот же канал, например. в полудуплексе.  Эту function необходимо вызывать из того же thread, который вызывает quiet_decoder_consume. |

**Тип результата LMX:** `native_bool`.

```c
bool quiet_decoder_frame_in_progress ( quiet_decoder * d )
```

**Результат:** true, если frame, вероятно, получен

**Форма вызова [`quiet_decoder_frame_in_progress`](../audio.lm2#L58319):**

```lm2
audio\modem\quiet\quiet_decoder_frame_in_progress(input_d)
```

<a id="worked-capi_e38f27c7853fe360"></a>
**Пример на LMX · `quiet_decoder_frame_in_progress`**

Сохраним ответ `quiet_decoder_frame_in_progress` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := audio\modem\quiet\quiet_decoder_frame_in_progress(d)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [decoder.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-601)

Источник: [quiet.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1027) · [Адаптер LMX: audio.lm2:58307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58307) · [quiet.h:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1045) · [Адаптер LMX: audio.lm2:58307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58307)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1045 (quiet: quiet_decoder_frame_in_progress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1045) · [Адаптер LMX: audio.lm2:58307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58307)


<a id="method-capi_116906d8215329f8"></a>
## `quiet_decoder_profile_file`

Получить профиль декодера из файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | pointer файла, который содержит действительный набор профилей libquiet JSON |
| `profilename` | `const: @char` | строковый ключ профиля для получения  Вариантов конфигурации libquiet довольно много, и тестирование может оказаться неприятным, если конфигурация требует перекомпиляции. По этой причине libquiet предоставляет файл JSON, содержащий несколько наборов конфигурации. -- профили -- и function для их чтения и проверки.  Каждый профиль предоставляет доступ ко всем опциям, содержащимся в quiet_encoder_options/quiet_decoder_options. . Надеемся, что это предоставит хорошие параметры по умолчанию и предоставит пользователям отправную точку для настройки новых профилей.  quiet_decoder_profile_file считывает профиль, заданный именем профиля, из pointer файла и возвращает соответствующий quiet_decoder_options. |

**Тип результата LMX:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_file ( FILE * f , const char * profilename )
```

**Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

**Форма вызова [`quiet_decoder_profile_file`](../audio.lm2#L57483):**

```lm2
audio\modem\quiet\quiet_decoder_profile_file(input_f input_profilename)
```

**Реализация C:** [profile.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-310)

Источник: [quiet.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-557) · [Адаптер LMX: audio.lm2:57467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57467) · [quiet.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-578) · [Адаптер LMX: audio.lm2:57467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57467)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:578 (quiet: quiet_decoder_profile_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-578) · [Адаптер LMX: audio.lm2:57467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57467)


<a id="method-capi_fce922f326d371fb"></a>
## `quiet_decoder_profile_filename`

Получить профиль декодера по имени файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const: @char` | путь к файлу, который будет открыт и прочитан, должен содержать действительный набор профилей liquiet JSON. |
| `profilename` | `const: @char` | строковый ключ профиля для получения  quiet_decoder_profile_filename считывает профиль, заданный именем профиля, из файла, расположенного по имени файла, и возвращает соответствующий quiet_decoder_options. |

**Тип результата LMX:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_filename ( const char * fname , const char * profilename )
```

**Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

**Форма вызова [`quiet_decoder_profile_filename`](../audio.lm2#L57301):**

```lm2
audio\modem\quiet\quiet_decoder_profile_filename(input_fname input_profilename)
```

**Реализация C:** [profile.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-324)

Источник: [quiet.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-581) · [Адаптер LMX: audio.lm2:57289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57289) · [quiet.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-594) · [Адаптер LMX: audio.lm2:57289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57289)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:594 (quiet: quiet_decoder_profile_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-594) · [Адаптер LMX: audio.lm2:57289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57289)


<a id="method-capi_cb9d5f4e8999fd09"></a>
## `quiet_decoder_profile_str`

Получить профиль декодера из string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @char` | string, содержащая действительный набор профилей libquiet JSON |
| `profilename` | `const: @char` | строковый ключ профиля для получения  quiet_decoder_profile_str считывает профиль, заданный именем профиля, из ввода и возвращает соответствующий quiet_decoder_options. |

**Тип результата LMX:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_str ( const char * input , const char * profilename )
```

**Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

**Форма вызова [`quiet_decoder_profile_str`](../audio.lm2#L57331):**

```lm2
audio\modem\quiet\quiet_decoder_profile_str(input_input input_profilename)
```

**Реализация C:** [profile.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-339)

Источник: [quiet.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-597) · [Адаптер LMX: audio.lm2:57321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57321) · [quiet.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-608) · [Адаптер LMX: audio.lm2:57321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57321)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:608 (quiet: quiet_decoder_profile_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-608) · [Адаптер LMX: audio.lm2:57321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57321)


<a id="method-capi_25304eb5bd013e0e"></a>
## `quiet_decoder_recv`

Попробуйте получить один frame

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера |
| `data` | `@uint8_t` | пользовательский buffer, в который будет тихо записываться полученный frame |
| `len` | `size_t` | длина предоставленного пользователем buffer  quiet_decoder_recv считывает один frame из приемного buffer декодера. По умолчанию это неблокирующий вызов, и он быстро завершится ошибкой, если ни один frame не будет готов к приему. Однако если quiet_decoder_set_blocking вызывается до этого вызова, он будет ждать столько, сколько указано там, пока не сможет прочитать frame.  Если предоставленный пользователем buffer меньше длины полученного frame, то в `data` будут скопированы только byte `len`. Остальные byte будут отброшены.  Эта function никогда не вернет frame, для которых контрольная сумма не удалась.  Если libquiet была собрана и связана с pthread, то эту function можно вызывать из любого thread и несколькими thread одновременно.  quiet_decoder_recv вернет 0, если декодер был закрыт и queue приема пуста.  quiet_decoder_recv вернет отрицательное значение и установит последнюю ошибку quiet_timedout, если включен режим блокировки и ни один frame не может быть прочитан до истечения timeout.  quiet_decoder_recv вернет отрицательное значение и установит последнюю ошибку quiet_would_block, если включен неблокирующий режим и нет доступных frame. |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t quiet_decoder_recv ( quiet_decoder * d , uint8_t * data , size_t len )
```

**Результат:** количество byte, записанных в buffer, 0 или EOF или -1, если нет доступных frame.

**Форма вызова [`quiet_decoder_recv`](../audio.lm2#L57782):**

```lm2
audio\modem\quiet\quiet_decoder_recv(input_d input_data input_len)
```

**Реализация C:** [decoder.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-447)

Источник: [quiet.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-939) · [Адаптер LMX: audio.lm2:57761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57761) · [quiet.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-974) · [Адаптер LMX: audio.lm2:57761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57761)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:974 (quiet: quiet_decoder_recv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-974) · [Адаптер LMX: audio.lm2:57761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57761)


<a id="method-capi_209876bbc360b3d2"></a>
## `quiet_decoder_recv_stats`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | Декодер аудиокадров с синхронизацией/демодуляцией, буферами отсчётов/символов, кольцом данных и статистикой приёма. † |

**Тип результата LMX:** `const: @quiet_decoder_frame_stats`.

```c
const quiet_decoder_frame_stats * quiet_decoder_recv_stats ( quiet_decoder * d )
```

**Нативный результат:** `const quiet_decoder_frame_stats *`.

**Форма вызова [`quiet_decoder_recv_stats`](../audio.lm2#L58329):**

```lm2
audio\modem\quiet\quiet_decoder_recv_stats(input_d)
```

**Реализация C:** [decoder.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-366)

Источник: [quiet.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1108) · [Адаптер LMX: audio.lm2:58323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58323)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1108 (quiet: quiet_decoder_recv_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1108) · [Адаптер LMX: audio.lm2:58323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58323)


<a id="method-capi_a069770c8eb9942b"></a>
## `quiet_decoder_set_blocking`

Установить режим блокировки quiet_decoder_recv

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера |
| `sec` | `time_t` | time_t количество секунд для блокировки |
| `nano` | `long` | большое количество наносекунд для блокировки  quiet_decoder_set_blocking изменяет поведение quiet_decoder_recv так, что он блокируется до тех пор, пока frame не будет прочитан. Он будет заблокирован примерно на (нано + 1000000000*сек) наносекунд.  Если `sec` и `nano` оба являются 0, то quiet_decoder_recv будет блокироваться на неопределенный срок до тех пор, пока не будет получен frame.  Эта function поддерживается только в системах с pthread. Вызов quiet_decoder_set_blocking на хосте без pthread вернет false. |

```c
void quiet_decoder_set_blocking ( quiet_decoder * d , time_t sec , long nano )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_set_blocking`](../audio.lm2#L57800):**

```lm2
audio\modem\quiet\quiet_decoder_set_blocking(input_d input_sec input_nano)
```

**Реализация C:** [decoder.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-282)

Источник: [quiet.h:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-976) · [Адаптер LMX: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787) · [quiet.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-994) · [Адаптер LMX: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:994 (quiet: quiet_decoder_set_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-994) · [Адаптер LMX: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787)


<a id="method-capi_cc0dd1c4e0d9d505"></a>
## `quiet_decoder_set_nonblocking`

Установить неблокирующий режим quiet_decoder_recv

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | object декодера  quiet_decoder_set_nonblocking изменяет поведение quiet_decoder_recv, чтобы он не блокировался, если не может прочитать frame. Эта function восстанавливает поведение по умолчанию после вызова quiet_decoder_set_blocking. |

```c
void quiet_decoder_set_nonblocking ( quiet_decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_set_nonblocking`](../audio.lm2#L58383):**

```lm2
audio\modem\quiet\quiet_decoder_set_nonblocking(input_d)
```

**Реализация C:** [decoder.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-288)

Источник: [quiet.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-996) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1006) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1006 (quiet: quiet_decoder_set_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1006) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)


<a id="method-capi_0ba3cb5deca45c8a"></a>
## `quiet_decoder_set_stats_blocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | Декодер аудиокадров с синхронизацией/демодуляцией, буферами отсчётов/символов, кольцом данных и статистикой приёма. † |
| `sec` | `time_t` | Секундная часть запрошенного времени ожидания; действует только с блокирующей реализацией кольца. † |
| `nano` | `long` | Наносекундная часть запрошенного времени ожидания; действует только с блокирующей реализацией кольца. † |

```c
void quiet_decoder_set_stats_blocking ( quiet_decoder * d , time_t sec , long nano )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_set_stats_blocking`](../audio.lm2#L57809):**

```lm2
audio\modem\quiet\quiet_decoder_set_stats_blocking(input_d input_sec input_nano)
```

**Реализация C:** [decoder.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-294)

Источник: [quiet.h:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1133 (quiet: quiet_decoder_set_stats_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787)


<a id="method-capi_c7b5de3b0577df43"></a>
## `quiet_decoder_set_stats_nonblocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@quiet_decoder` | Декодер аудиокадров с синхронизацией/демодуляцией, буферами отсчётов/символов, кольцом данных и статистикой приёма. † |

```c
void quiet_decoder_set_stats_nonblocking ( quiet_decoder * d )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_decoder_set_stats_nonblocking`](../audio.lm2#L58389):**

```lm2
audio\modem\quiet\quiet_decoder_set_stats_nonblocking(input_d)
```

**Реализация C:** [decoder.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-302)

Источник: [quiet.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1135) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1135 (quiet: quiet_decoder_set_stats_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1135) · [Адаптер LMX: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)


<a id="method-capi_bf1513a5b19bd7f6"></a>
## `quiet_encoder_clamp_frame_len`

Зафиксируйте длину рамы до максимально возможной длины образца.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика |
| `sample_len` | `size_t` | размер блока выборки  quiet_encoder_clamp_frame_len включает в кодере режим, который предотвращает перекрытие frame данных несколькими блоками выборок, например множественные вызовы quiet_encoder_emit. Это может быть очень удобно, если ваша среда не может работать в режиме реального времени, например, из-за. GC делает паузу. Передача данных будет успешной, если блоки сэмплов воспроизводятся плавно (промежутки между блоками допустимы, пробелы внутри блоков недопустимы).  Вызов этого параметра с указанием размера вашего блока выборки ограничит длину frame этого кодера и переключит flag `is_close_frame`, который гарантирует, что блоки выборки всегда будут заканчиваться молчанием. Это никогда не приведет к увеличению длины frame по сравнению с той, которая была предусмотрена при создании кодера, но может привести к уменьшению длины frame. |

**Тип результата LMX:** `size_t`.

```c
size_t quiet_encoder_clamp_frame_len ( quiet_encoder * e , size_t sample_len )
```

**Результат:** новая длина frame

**Форма вызова [`quiet_encoder_clamp_frame_len`](../audio.lm2#L57898):**

```lm2
audio\modem\quiet\quiet_encoder_clamp_frame_len(input_e input_sample_len)
```

**Реализация C:** [encoder.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-143)

Источник: [quiet.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-822) · [Адаптер LMX: audio.lm2:57882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57882) · [quiet.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-842) · [Адаптер LMX: audio.lm2:57882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57882)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:842 (quiet: quiet_encoder_clamp_frame_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-842) · [Адаптер LMX: audio.lm2:57882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57882)


<a id="method-capi_04c6aa9866c0aebf"></a>
## `quiet_encoder_close`

Закрыть кодер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика  quiet_encoder_close закрывает object кодировщика. Это приводит к отклонению любых будущих вызовов quiet_encoder_send. Любые ранее поставленные в queue frame будут записаны quiet_encoder_emit. Как только queue отправки станет пустой, quiet_encoder_emit установит последнюю ошибку как quiet_closed. |

```c
void quiet_encoder_close ( quiet_encoder * e )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_encoder_close`](../audio.lm2#L58401):**

```lm2
audio\modem\quiet\quiet_encoder_close(input_e)
```

**Реализация C:** [encoder.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-243)

Источник: [quiet.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-895) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394) · [quiet.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-905) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:905 (quiet: quiet_encoder_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-905) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)


<a id="method-capi_0cf4aaedea334428"></a>
## `quiet_encoder_create`

Создать кодировщик

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `const: @quiet_encoder_options` | quiet_encoder_options, содержащий конфигурацию энкодера |
| `sample_rate` | `float` | Частота дискретизации, которую будет генерировать кодер  quiet_encoder_create создает и инициализирует новый кодировщик libquiet для заданного набора параметров и частоты дискретизации. Поскольку libquiet использует собственный ресэмплер, рекомендуется использовать частоту дискретизации вашего устройства по умолчанию, чтобы не вызывать какие-либо неявные ресэмплеры. |

**Тип результата LMX:** `@quiet_encoder`.

```c
quiet_encoder * quiet_encoder_create ( const quiet_encoder_options * opt , float sample_rate )
```

**Результат:** pointer на новый object кодировщика или NULL, если создание не удалось

**Форма вызова [`quiet_encoder_create`](../audio.lm2#L57614):**

```lm2
audio\modem\quiet\quiet_encoder_create(input_opt input_sample_rate)
```

**Реализация C:** [encoder.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-83)

Источник: [quiet.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-708) · [Адаптер LMX: audio.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57603) · [quiet.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-720) · [Адаптер LMX: audio.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57603)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:720 (quiet: quiet_encoder_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-720) · [Адаптер LMX: audio.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57603)


<a id="method-capi_fd0caecb7e4273ca"></a>
## `quiet_encoder_destroy`

Уничтожить кодировщик

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика  quiet_encoder_destroy освобождает все ресурсы, выделенные quiet_encoder. После вызова этой function пользователь не должен вызывать какие-либо другие function кодировщика на quiet_encoder. |

```c
void quiet_encoder_destroy ( quiet_encoder * e )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_encoder_destroy`](../audio.lm2#L58409):**

```lm2
audio\modem\quiet\quiet_encoder_destroy(input_e)
```

**Реализация C:** [encoder.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-489)

Источник: [quiet.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-907) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394) · [quiet.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-915) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:915 (quiet: quiet_encoder_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-915) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)


<a id="method-capi_9cccdb2085f8c4f3"></a>
## `quiet_encoder_emit`

Выдача образцов foo bar baz qux quuux

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика |
| `samplebuf` | `@quiet_sample_t` | предоставленный пользователем array, куда будут записываться сэмплы |
| `samplebuf_len` | `size_t` | длина предоставленного пользователем array  quiet_encoder_emit заполняет блок семплов, на который указывает samplebuf, считывая frame из своей queue передачи и кодируя их в звук, используя конфигурацию, указанную при создании. Эти семплы можно записать непосредственно в файл или на звуковую карту.  Если вы используете звуковую карту, вам придется тщательно выбирать размер блока выборки. Обычно самый большой размер — это образцы 16384. Большие размеры блоков помогут скрыть неравномерные задержки в процессе кодирования и обеспечить более плавную передачу за счет более длительных задержек.  quiet_encoder_emit может вернуть меньшее количество образцов, чем запрошено. В отличие от quiet_encoder_send, quiet_encoder_emit  не блокируется, даже если включен режим блокировки. Это связано с тем, что интерфейсы звуковых карт обычно требуют генерации сэмплов в реальном времени.  Если quiet_encoder_emit возвращает 0, то queue передачи закрыта и пуста, и никакие будущие вызовы quiet_encoder_emit не будут извлекать больше выборок. |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t quiet_encoder_emit ( quiet_encoder * e , quiet_sample_t * samplebuf , size_t samplebuf_len )
```

**Результат:** количество выборок, записанных в samplebuf, которое никогда не должно превышать samplebuf_len. Если возвращенное количество записанных выборок меньше samplebuf_len, то кодер завершил кодирование payload (его queue передачи пуста и все состояние очищено). Пользователь должен 0 заполнить оставшуюся длину, если блок должен быть передан.

Если quiet_encoder_emit возвращает отрицательную длину, будет установлена ​​тихая ошибка. Чаще всего это происходит, когда queue передачи пуста и нет frame, готовых к отправке, но queue все еще открыта. Если и только если queue *закрыта* и полностью прочитана, quiet_encoder_emit вернет 0 для сигнала EOF.

**Форма вызова [`quiet_encoder_emit`](../audio.lm2#L57865):**

```lm2
audio\modem\quiet\quiet_encoder_emit(input_e input_samplebuf input_samplebuf_len)
```

**Реализация C:** [encoder.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-374)

Источник: [quiet.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-853) · [Адаптер LMX: audio.lm2:57839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57839) · [quiet.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-893) · [Адаптер LMX: audio.lm2:57839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57839)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:893 (quiet: quiet_encoder_emit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-893) · [Адаптер LMX: audio.lm2:57839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57839)


<a id="method-capi_c3ffab0581b752ae"></a>
## `quiet_encoder_get_frame_len`

Получить длину frame кодера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `const: @quiet_encoder` | object кодировщика |

**Тип результата LMX:** `size_t`.

```c
size_t quiet_encoder_get_frame_len ( const quiet_encoder * e )
```

**Результат:** максимальная длина frame кодера, например наибольшая длина, которую можно передать в quiet_encoder_send

**Форма вызова [`quiet_encoder_get_frame_len`](../audio.lm2#L58245):**

```lm2
audio\modem\quiet\quiet_encoder_get_frame_len(input_e)
```

**Реализация C:** [encoder.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-139)

Источник: [quiet.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-844) · [Адаптер LMX: audio.lm2:58238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58238) · [quiet.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-851) · [Адаптер LMX: audio.lm2:58238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58238)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:851 (quiet: quiet_encoder_get_frame_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-851) · [Адаптер LMX: audio.lm2:58238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58238)


<a id="method-capi_96c829dc57bc8c24"></a>
## `quiet_encoder_profile_file`

Получить профиль кодировщика из файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | pointer файла, который содержит действительный набор профилей libquiet JSON |
| `profilename` | `const: @char` | строковый ключ профиля для получения  quiet_encoder_profile_file считывает профиль, заданный именем профиля, из pointer файла и возвращает соответствующий quiet_encoder_options. |

**Тип результата LMX:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_file ( FILE * f , const char * profilename )
```

**Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

**Форма вызова [`quiet_encoder_profile_file`](../audio.lm2#L57498):**

```lm2
audio\modem\quiet\quiet_encoder_profile_file(input_f input_profilename)
```

**Реализация C:** [profile.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-150)

Источник: [quiet.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-611) · [Адаптер LMX: audio.lm2:57487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57487) · [quiet.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-622) · [Адаптер LMX: audio.lm2:57487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57487)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:622 (quiet: quiet_encoder_profile_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-622) · [Адаптер LMX: audio.lm2:57487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57487)


<a id="method-capi_7b5d017764978fc6"></a>
## `quiet_encoder_profile_filename`

Получить профиль кодировщика по имени файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const: @char` | путь к файлу, который будет открыт и прочитан, должен содержать действительный набор профилей liquiet JSON. |
| `profilename` | `const: @char` | строковый ключ профиля для получения  quiet_encoder_profile_filename считывает профиль, заданный именем профиля, из файла, расположенного по имени файла, и возвращает соответствующий quiet_encoder_options. |

**Тип результата LMX:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_filename ( const char * fname , const char * profilename )
```

**Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

**Форма вызова [`quiet_encoder_profile_filename`](../audio.lm2#L57317):**

```lm2
audio\modem\quiet\quiet_encoder_profile_filename(input_fname input_profilename)
```

<a id="worked-capi_7b5d017764978fc6"></a>
**Пример на LMX · `quiet_encoder_profile_filename`**

Сохраним адрес, возвращённый `quiet_encoder_profile_filename`, и проверим его перед обращением к данным.

```lm2
@audio\modem\quiet\quiet_encoder_options: address := audio\modem\quiet\quiet_encoder_profile_filename(fname profilename)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [profile.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-164)

Источник: [quiet.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-625) · [Адаптер LMX: audio.lm2:57305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57305) · [quiet.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-638) · [Адаптер LMX: audio.lm2:57305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57305)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:638 (quiet: quiet_encoder_profile_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-638) · [Адаптер LMX: audio.lm2:57305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57305)


<a id="method-capi_024e421095b591bb"></a>
## `quiet_encoder_profile_str`

Получить профиль кодировщика из string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @char` | string, содержащая действительный набор профилей libquiet JSON |
| `profilename` | `const: @char` | строковый ключ профиля для получения  quiet_encoder_profile_str считывает профиль, заданный именем профиля, из ввода и возвращает соответствующий quiet_encoder_options. |

**Тип результата LMX:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_str ( const char * input , const char * profilename )
```

**Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

**Форма вызова [`quiet_encoder_profile_str`](../audio.lm2#L57345):**

```lm2
audio\modem\quiet\quiet_encoder_profile_str(input_input input_profilename)
```

**Реализация C:** [profile.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-179)

Источник: [quiet.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-641) · [Адаптер LMX: audio.lm2:57335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57335) · [quiet.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-652) · [Адаптер LMX: audio.lm2:57335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:652 (quiet: quiet_encoder_profile_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-652) · [Адаптер LMX: audio.lm2:57335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57335)


<a id="method-capi_0e21f3df7db26238"></a>
## `quiet_encoder_sample_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | Кодер аудиокадров с состоянием формирования кадра, буферами символов/отсчётов, очередью данных и изменением частоты отсчётов. † |
| `data_len` | `size_t` | Длина полезных данных в байтах для оценки числа выдаваемых аудиоотсчётов. † |

**Тип результата LMX:** `size_t`.

```c
static size_t quiet_encoder_sample_len ( quiet_encoder * e , size_t data_len )
```

**Нативный результат:** `size_t`.

**Форма вызова [`quiet_encoder_sample_len`](../audio.lm2#L57878):**

```lm2
audio\modem\quiet\quiet_encoder_sample_len(input_e input_data_len)
```

**Реализация C:** [encoder.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-293)

Источник: [encoder.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-57) · [Адаптер LMX: audio.lm2:57870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57870)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_f89c64e4ade5c11f"></a>
## `quiet_encoder_send`

Отправить один frame

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика |
| `buf` | `const: @` | пользовательский buffer, содержащий payload frame |
| `len` | `size_t` | количество byte в buf  quiet_encoder_send копирует предоставленный пользователем frame во внутреннюю queue передачи. По умолчанию это неблокирующий вызов, и он завершится ошибкой, если queue заполнена. Однако если quiet_encoder_set_blocking был вызван первым, то он будет ждать столько, сколько указано там, если frame не может быть немедленно записан.  Предоставляемый frame не должен быть длиннее максимальной длины frame кодера. Если frame длиннее, он будет полностью отклонен и данные передаваться не будут.  Если libquiet была собрана и связана с pthread, то эту function можно вызывать из любого thread и несколькими thread одновременно.  quiet_encoder_send вернет 0, если queue закрыта для сигнала. EOF.  quiet_encoder_send  вернет отрицательное значение и установит последнюю ошибку в quiet_timedout, если queue отправки заполнена и до истечения timeout не было свободного места.  quiet_encoder_send вернет отрицательное значение и установит последнюю ошибку quiet_would_block, если queue отправки заполнена и кодер находится в неблокирующем режиме. |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t quiet_encoder_send ( quiet_encoder * e , const void * buf , size_t len )
```

**Результат:** количество byte, скопированных из buffer, 0, если queue закрыта, или -1, если отправка не удалась

**Форма вызова [`quiet_encoder_send`](../audio.lm2#L57834):**

```lm2
audio\modem\quiet\quiet_encoder_send(input_e input_buf input_len)
```

**Реализация C:** [encoder.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-210)

Источник: [quiet.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-722) · [Адаптер LMX: audio.lm2:57814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57814) · [quiet.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-754) · [Адаптер LMX: audio.lm2:57814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57814)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:754 (quiet: quiet_encoder_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-754) · [Адаптер LMX: audio.lm2:57814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57814)

<a id="scenario-more_science_pcm_message_roundtrip"></a>
**Передача сообщения через звуковые отсчёты**

Профиль audible модулирует три байта LMX в звуковые отсчёты с частотой 44100 Гц. Передадим эти блоки напрямую декодеру; звуковое устройство для такого опыта не требуется.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/audio.lm2"
include: "fixtures/more_science_quiet_profile.lm3"

PcmMessageRoundtrip:
    return: int
    run:
        const: @char: profile := QuietProfiles\audible
        @audio\modem\quiet\quiet_encoder_options: eo := audio\modem\quiet_encoder_profile_str(profile "audible")
        @audio\modem\quiet\quiet_decoder_options: decoder_options := audio\modem\quiet_decoder_profile_str(profile "audible")
        Standard\assert(eo != 0 && decoder_options != 0)
        @audio\modem\quiet\quiet_encoder: encoder := audio\modem\quiet_encoder_create(eo 44100)
        @audio\modem\quiet\quiet_decoder: decoder := audio\modem\quiet_decoder_create(decoder_options 44100)
        Standard\assert(encoder != 0 && decoder != 0)
        audio\modem\quiet_decoder_set_nonblocking(decoder)
        Standard\assert(audio\modem\quiet_encoder_send(encoder "LMX" 3) = 3)
        audio\modem\quiet_encoder_close(encoder)
        [1024]float: samples
        int:
            blocks := 0
            emitting := 1
        while: emitting
            ssize_t: count := audio\modem\quiet_encoder_emit(encoder @samples[0] 1024)
            blocks := blocks + 1
            Standard\assert(count >= 0 && blocks < 1000)
            if: count = 0
                emitting := 0
            else:
                Standard\assert(audio\modem\quiet_decoder_consume(decoder @samples[0] count) = count)
        size_t: sample := 0
        while: sample < length(@samples)
            samples[sample] := 0
            sample := sample + 1
        int: i := 0
        while: i < 4
            Standard\assert(audio\modem\quiet_decoder_consume(decoder @samples[0] 1024) = 1024)
            i := i + 1
        audio\modem\quiet_decoder_flush(decoder)
        [16]uint8_t: message
        Standard\assert(audio\modem\quiet_decoder_recv(decoder @message[0] 16) = 3)
        Standard\assert(Standard\memcmp(@message[0] "LMX" 3) = 0)
        audio\modem\quiet_decoder_destroy(decoder)
        audio\modem\quiet_encoder_destroy(encoder)
        Standard\free(decoder_options)
        Standard\free(eo)
        Standard\puts("PCM modem round trip = LMX (3 bytes)")
        return: 0
```

После завершения кадра декодер возвращает те же три байта. Профиль включает CRC32 и исправление ошибок; после проверки освобождаются оба кодека и настройки.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_pcm_message_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_pcm_message_roundtrip.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_d0957d499448584d"></a>
## `quiet_encoder_set_blocking`

Установить режим блокировки quiet_encoder_send

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика |
| `sec` | `time_t` | time_t количество секунд для блокировки |
| `nano` | `long` | большое количество наносекунд для блокировки  quiet_encoder_set_blocking изменяет поведение quiet_encoder_send так, что он будет блокироваться до тех пор, пока не будет записан frame. Он будет заблокирован примерно на (нано + 1000000000*сек) наносекунд.  Если `sec` и `nano` оба являются 0, то quiet_encoder_send будет блокироваться на неопределенный срок, пока не будет отправлен frame.  Эта function поддерживается только в системах с pthread. Вызов quiet_encoder_set_blocking на хосте без pthread вернет false. |

```c
void quiet_encoder_set_blocking ( quiet_encoder * e , time_t sec , long nano )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_encoder_set_blocking`](../audio.lm2#L57916):**

```lm2
audio\modem\quiet\quiet_encoder_set_blocking(input_e input_sec input_nano)
```

**Реализация C:** [encoder.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-187)

Источник: [quiet.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-756) · [Адаптер LMX: audio.lm2:57903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57903) · [quiet.h:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-774) · [Адаптер LMX: audio.lm2:57903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57903)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:774 (quiet: quiet_encoder_set_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-774) · [Адаптер LMX: audio.lm2:57903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57903)


<a id="method-capi_92bd1a36c7925ba7"></a>
## `quiet_encoder_set_emit_blocking`

Установить режим блокировки quiet_encoder_emit

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика |
| `sec` | `time_t` | time_t количество секунд для блокировки |
| `nano` | `long` | большое количество наносекунд для блокировки  quiet_encoder_set_emit_blocking изменяет quiet_encoder_emit так, что он блокируется до тех пор, пока не будет прочитан frame. Он будет заблокирован примерно на (нано + 1000000000*сек) наносекунд.  quiet_encoder_emit может выдать несколько пустых (молчащих) выборок, если доступен один frame, но для полной длины блока, заданного quiet_encoder_emit, требуется больше frame. То есть quiet_encoder_emit не будет блокировать хвост одного frame во время ожидания следующего.  Если `sec` и `nano` оба являются 0, то quiet_encoder_emit будет блокироваться на неопределенный срок, пока frame не будет прочитан.  Эта function поддерживается только в системах с pthread. Вызов quiet_encoder_set_blocking на хосте без pthread вернет false. |

```c
void quiet_encoder_set_emit_blocking ( quiet_encoder * e , time_t sec , long nano )
```

**Нативный результат:** `void`.

**Форма вызова `quiet_encoder_set_emit_blocking`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [quiet.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-788) · [Описание LMX: acoustic_quiet.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-101) · [quiet.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-809) · [Описание LMX: acoustic_quiet.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:809 (quiet: quiet_encoder_set_emit_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-809) · [Описание LMX: acoustic_quiet.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-101)


<a id="method-capi_f012e4e3e11e5ee1"></a>
## `quiet_encoder_set_emit_nonblocking`

Установить неблокирующий режим quiet_encoder_emit

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика  quiet_encoder_set_emit_nonblocking изменяет поведение quiet_encoder_emit, чтобы он не блокировался, если не может прочитать frame. Эта function восстанавливает поведение по умолчанию после вызова quiet_encoder_set_emit_blocking. |

```c
void quiet_encoder_set_emit_nonblocking ( quiet_encoder * e )
```

**Нативный результат:** `void`.

**Форма вызова `quiet_encoder_set_emit_nonblocking`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [quiet.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-811) · [Описание LMX: acoustic_quiet.lmx:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-102) · [quiet.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-820) · [Описание LMX: acoustic_quiet.lmx:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-102)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:820 (quiet: quiet_encoder_set_emit_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-820) · [Описание LMX: acoustic_quiet.lmx:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-102)


<a id="method-capi_8810d6f56293753f"></a>
## `quiet_encoder_set_nonblocking`

Установить неблокирующий режим quiet_encoder_send

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@quiet_encoder` | object кодировщика  quiet_encoder_set_nonblocking изменяет поведение quiet_encoder_send, чтобы он не блокировался, если не может записать frame. Эта function восстанавливает поведение по умолчанию после вызова quiet_encoder_set_blocking. |

```c
void quiet_encoder_set_nonblocking ( quiet_encoder * e )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_encoder_set_nonblocking`](../audio.lm2#L58417):**

```lm2
audio\modem\quiet\quiet_encoder_set_nonblocking(input_e)
```

**Реализация C:** [encoder.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-193)

Источник: [quiet.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-776) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394) · [quiet.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-786) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:786 (quiet: quiet_encoder_set_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-786) · [Адаптер LMX: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)


<a id="method-capi_f56657d99d0acccc"></a>
## `quiet_get_last_error`

Получить последнюю ошибку, установленную libquiet

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `quiet_error`.

```c
quiet_error quiet_get_last_error ( )
```

**Нативный результат:** `quiet_error`.

**Форма вызова `quiet_get_last_error`:** Объявление f() в C99 не задаёт требования к argument

<details>
<summary>Подробности из документации библиотеки</summary>

quiet_get_last_error извлекает последний набор ошибок. Если libquiet был скомпилирован с pthread, то эта ошибка будет характерна для thread, в котором он вызывается.

</details>

**Реализация C:** [error.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=ru#line-47)

Источник: [quiet.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-32) · [Описание LMX: acoustic_quiet.lmx:104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-104) · [quiet.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-39) · [Описание LMX: acoustic_quiet.lmx:104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:39 (quiet: quiet_get_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-39) · [Описание LMX: acoustic_quiet.lmx:104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-104)


<a id="method-capi_46a44a880fe38e18"></a>
## `quiet_profile_keys_file`

Получить список ключей профиля из файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@FILE` | pointer файла, который содержит действительный файл JSON |
| `numkeys` | `@size_t` | return value для количества найденных ключей  quiet_profile_keys_file считывает файл JSON и извлекает ключи из словаря верхнего уровня. Он не выполняет проверку самих профилей, которые могут быть недействительными. |

**Тип результата LMX:** `@@char`.

```c
char * * quiet_profile_keys_file ( FILE * f , size_t * numkeys )
```

**Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

**Форма вызова [`quiet_profile_keys_file`](../audio.lm2#L57515):**

```lm2
audio\modem\quiet\quiet_profile_keys_file(input_f input_numkeys)
```

**Реализация C:** [profile.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-374)

Источник: [quiet.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-655) · [Адаптер LMX: audio.lm2:57503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57503) · [quiet.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-668) · [Адаптер LMX: audio.lm2:57503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57503)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:668 (quiet: quiet_profile_keys_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-668) · [Адаптер LMX: audio.lm2:57503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57503)


<a id="method-capi_8a4f9dcad6189c63"></a>
## `quiet_profile_keys_filename`

Получить список ключей профиля из имени файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const: @char` | путь к файлу, который будет открыт и прочитан, должен содержать действительный файл JSON. |
| `numkeys` | `@size_t` | return value для количества найденных ключей  quiet_profile_keys_filename считывает файл JSON, расположенный по адресу fname, и извлекает ключи из словаря верхнего уровня. Он не выполняет проверку самих профилей, которые могут быть недействительными. |

**Тип результата LMX:** `@@char`.

```c
char * * quiet_profile_keys_filename ( const char * fname , size_t * numkeys )
```

**Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

**Форма вызова [`quiet_profile_keys_filename`](../audio.lm2#L57446):**

```lm2
audio\modem\quiet\quiet_profile_keys_filename(input_fname input_numkeys)
```

<a id="worked-capi_8a4f9dcad6189c63"></a>
**Пример на LMX · `quiet_profile_keys_filename`**

Сохраним адрес, возвращённый `quiet_profile_keys_filename`, и проверим его перед обращением к данным.

```lm2
@@char: address := audio\modem\quiet\quiet_profile_keys_filename(fname numkeys)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [profile.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-388)

Источник: [quiet.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-670) · [Адаптер LMX: audio.lm2:57434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57434) · [quiet.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-684) · [Адаптер LMX: audio.lm2:57434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57434)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:684 (quiet: quiet_profile_keys_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-684) · [Адаптер LMX: audio.lm2:57434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57434)


<a id="method-capi_69f4f83cb92fc607"></a>
## `quiet_profile_keys_str`

Получить список ключей профиля из string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @char` | string, содержащая действительный файл JSON |
| `numkeys` | `@size_t` | return value для количества найденных ключей  quiet_profile_keys_str считывает входные данные JSON и извлекает ключи из словаря верхнего уровня. Он не выполняет проверку самих профилей, которые могут быть недействительными. |

**Тип результата LMX:** `@@char`.

```c
char * * quiet_profile_keys_str ( const char * input , size_t * numkeys )
```

**Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

**Форма вызова [`quiet_profile_keys_str`](../audio.lm2#L57462):**

```lm2
audio\modem\quiet\quiet_profile_keys_str(input_input input_numkeys)
```

**Реализация C:** [profile.c:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-402)

Источник: [quiet.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-686) · [Адаптер LMX: audio.lm2:57450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57450) · [quiet.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-699) · [Адаптер LMX: audio.lm2:57450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:699 (quiet: quiet_profile_keys_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-699) · [Адаптер LMX: audio.lm2:57450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57450)


<a id="method-capi_d204261396b003a6"></a>
## `quiet_set_last_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `quiet_error` | Перечисление ошибки Quiet для сохранения текущего состояния ошибки. † |

```c
void quiet_set_last_error ( quiet_error err )
```

**Нативный результат:** `void`.

**Форма вызова [`quiet_set_last_error`](../audio.lm2#L58165):**

```lm2
audio\modem\quiet\quiet_set_last_error(input_err)
```

<a id="worked-capi_d204261396b003a6"></a>
**Пример на LMX · `quiet_set_last_error`**

Вызовем `quiet_set_last_error` только при изменении настроек.

```lm2
if: settingsChanged
    audio\modem\quiet\quiet_set_last_error(err)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация C:** [error.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=ru#line-55)

Источник: [error.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Ferror.h&lang=ru#line-7) · [Адаптер LMX: audio.lm2:58161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)


<a id="method-capi_6a1831984dcd9879"></a>
## `ring_advance_reader`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `len` | `size_t` | Число байтов для потребления, чтения, записи либо резервирования частичной записи. † |

```c
void ring_advance_reader ( ring * r , size_t len )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_advance_reader`](../audio.lm2#L57982):**

```lm2
audio\modem\quiet\ring_advance_reader(input_r input_len)
```

**Реализация C — варианты исходников:** [ring.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-111) · [ring_atomic.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-134) · [ring_blocking.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-354)

Источник: [ring_blocking.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-353) · [ring_blocking.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-51) · [Адаптер LMX: audio.lm2:57974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57974) · [ring.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-22) · [Адаптер LMX: audio.lm2:57974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57974)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:22 (quiet: ring_advance_reader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-22) · [Адаптер LMX: audio.lm2:57974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57974)


<a id="method-capi_3fc302e92b57ec10"></a>
## `ring_calculate_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `const: @ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `p` | `@uint8_t` | Текущая позиция байта для продвижения с обходом границы кольца. † |
| `adv` | `size_t` | Число байтов продвижения по кольцевому буферу. † |

**Тип результата LMX:** `@uint8_t`.

```c
uint8_t * ring_calculate_advance ( const ring * r , uint8_t * p , size_t adv )
```

**Нативный результат:** `uint8_t *`.

**Форма вызова [`ring_calculate_advance`](../audio.lm2#L57643):**

```lm2
audio\modem\quiet\ring_calculate_advance(input_r input_p input_adv)
```

**Реализация C — варианты исходников:** [ring.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-32) · [ring_atomic.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-35) · [ring_blocking.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-101)

Источник: [ring.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-17) · [Адаптер LMX: audio.lm2:57633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57633)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:17 (quiet: ring_calculate_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-17) · [Адаптер LMX: audio.lm2:57633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57633)


<a id="method-capi_d19f3a99be573f06"></a>
## `ring_calculate_distance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `const: @ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `src` | `const: @uint8_t` | Начальная позиция байта для расстояния вперёд по кольцу. † |
| `dst` | `const: @uint8_t` | Конечная позиция байта для расстояния вперёд по кольцу. † |

**Тип результата LMX:** `size_t`.

```c
size_t ring_calculate_distance ( const ring * r , const uint8_t * src , const uint8_t * dst )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ring_calculate_distance`](../audio.lm2#L57628):**

```lm2
audio\modem\quiet\ring_calculate_distance(input_r input_src input_dst)
```

**Реализация C — варианты исходников:** [ring.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-27) · [ring_atomic.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-30) · [ring_blocking.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-96)

Источник: [ring.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-16) · [Адаптер LMX: audio.lm2:57619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:16 (quiet: ring_calculate_distance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-16) · [Адаптер LMX: audio.lm2:57619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57619)


<a id="method-capi_82672a658ef653fe"></a>
## `ring_close`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

```c
void ring_close ( ring * r )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_close`](../audio.lm2#L58449):**

```lm2
audio\modem\quiet\ring_close(input_r)
```

**Реализация C — варианты исходников:** [ring.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-103) · [ring.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-107) · [ring_atomic.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-126) · [ring_blocking.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-347)

Источник: [ring_blocking.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-346) · [ring_blocking.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-47) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443) · [ring.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-20) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:20 (quiet: ring_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-20) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)


<a id="method-capi_4b09f9d6e2f37df2"></a>
## `ring_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `size_t` | Вместимость кольцевого байтового буфера. † |

**Тип результата LMX:** `@ring`.

```c
ring * ring_create ( size_t length )
```

**Нативный результат:** `ring *`.

**Форма вызова [`ring_create`](../audio.lm2#L58532):**

```lm2
audio\modem\quiet\ring_create(input_length)
```

**Реализация C — варианты исходников:** [ring.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-3) · [ring_atomic.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-3) · [ring_blocking.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-68)

Источник: [ring.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-14) · [Адаптер LMX: audio.lm2:58527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58527)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:14 (quiet: ring_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-14) · [Адаптер LMX: audio.lm2:58527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58527)


<a id="method-capi_7b4316fe0baabaf9"></a>
## `ring_destroy`

pointer равны -- можно писать все, но не читать write == читать - 1 -- можно читать все, но не писать ничего

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

```c
void ring_destroy ( ring * r )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_destroy`](../audio.lm2#L58456):**

```lm2
audio\modem\quiet\ring_destroy(input_r)
```

**Реализация C — варианты исходников:** [ring.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-22) · [ring_atomic.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-23) · [ring_blocking.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-88)

Источник: [ring.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-19) · [ring.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-15) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:15 (quiet: ring_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-15) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)


<a id="method-capi_3cd48b2be2d8226b"></a>
## `ring_is_closed`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

**Тип результата LMX:** `native_bool`.

```c
bool ring_is_closed ( ring * r )
```

**Нативный результат:** `bool`.

**Форма вызова [`ring_is_closed`](../audio.lm2#L58429):**

```lm2
audio\modem\quiet\ring_is_closed(input_r)
```

**Реализация C — варианты исходников:** [ring_atomic.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-130) · [ring_blocking.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-359)

Источник: [ring_blocking.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-358) · [ring_blocking.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-49) · [Адаптер LMX: audio.lm2:58422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58422) · [ring.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-21) · [Адаптер LMX: audio.lm2:58422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58422)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:21 (quiet: ring_is_closed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-21) · [Адаптер LMX: audio.lm2:58422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58422)


<a id="method-capi_5ad96b39223401c1"></a>
## `ring_read`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `len` | `size_t` | Число байтов для потребления, чтения, записи либо резервирования частичной записи. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t ring_read ( ring * r , void * dst , size_t len )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`ring_read`](../audio.lm2#L57956):**

```lm2
audio\modem\quiet\ring_read(input_r input_dst input_len)
```

**Реализация C — варианты исходников:** [ring.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-78) · [ring_atomic.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-95) · [ring_blocking.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-293)

Источник: [ring_blocking.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-292) · [ring_blocking.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-45) · [Адаптер LMX: audio.lm2:57945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57945) · [ring.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-19) · [Адаптер LMX: audio.lm2:57945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57945)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:19 (quiet: ring_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-19) · [Адаптер LMX: audio.lm2:57945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57945)


<a id="method-capi_8ba6a8b3130faf4f"></a>
## `ring_reader_lock`

здесь только один mutex, но этот API позволяет нам имитировать атомное кольцо

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

```c
void ring_reader_lock ( ring * r )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_reader_lock`](../audio.lm2#L58463):**

```lm2
audio\modem\quiet\ring_reader_lock(input_r)
```

**Реализация C — варианты исходников:** [ring.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-208) · [ring_atomic.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-246) · [ring_blocking.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-363)

Источник: [ring_blocking.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-67) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443) · [ring.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-37) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:37 (quiet: ring_reader_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-37) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)


<a id="method-capi_e2d472afd3dc9949"></a>
## `ring_reader_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

```c
void ring_reader_unlock ( ring * r )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_reader_unlock`](../audio.lm2#L58469):**

```lm2
audio\modem\quiet\ring_reader_unlock(input_r)
```

**Реализация C — варианты исходников:** [ring.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-212) · [ring_atomic.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-250) · [ring_blocking.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-367)

Источник: [ring.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-38) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:38 (quiet: ring_reader_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-38) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)


<a id="method-capi_c834c70651edaae6"></a>
## `ring_set_reader_blocking`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `sec` | `time_t` | Секундная часть запрошенного времени ожидания; действует только с блокирующей реализацией кольца. † |
| `nano` | `long` | Наносекундная часть запрошенного времени ожидания; действует только с блокирующей реализацией кольца. † |

```c
void ring_set_reader_blocking ( ring * r , time_t sec , long nano )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_set_reader_blocking`](../audio.lm2#L57998):**

```lm2
audio\modem\quiet\ring_set_reader_blocking(input_r input_sec input_nano)
```

**Реализация C:** [ring_blocking.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-107)

Источник: [ring_blocking.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-106) · [ring_blocking.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-58) · [Адаптер LMX: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987) · [ring.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-29) · [Адаптер LMX: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:29 (quiet: ring_set_reader_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-29) · [Адаптер LMX: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987)


<a id="method-capi_aed6be02968ea959"></a>
## `ring_set_reader_nonblocking`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

```c
void ring_set_reader_nonblocking ( ring * r )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_set_reader_nonblocking`](../audio.lm2#L58476):**

```lm2
audio\modem\quiet\ring_set_reader_nonblocking(input_r)
```

**Реализация C:** [ring_blocking.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-112)

Источник: [ring_blocking.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-111) · [ring_blocking.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-60) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443) · [ring.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-30) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:30 (quiet: ring_set_reader_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-30) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)


<a id="method-capi_bbfd7803707643d4"></a>
## `ring_set_writer_blocking`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `sec` | `time_t` | Секундная часть запрошенного времени ожидания; действует только с блокирующей реализацией кольца. † |
| `nano` | `long` | Наносекундная часть запрошенного времени ожидания; действует только с блокирующей реализацией кольца. † |

```c
void ring_set_writer_blocking ( ring * r , time_t sec , long nano )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_set_writer_blocking`](../audio.lm2#L58008):**

```lm2
audio\modem\quiet\ring_set_writer_blocking(input_r input_sec input_nano)
```

**Реализация C:** [ring_blocking.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-117)

Источник: [ring_blocking.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-116) · [ring_blocking.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-62) · [Адаптер LMX: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987) · [ring.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-31) · [Адаптер LMX: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:31 (quiet: ring_set_writer_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-31) · [Адаптер LMX: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987)


<a id="method-capi_9723e856999ee46c"></a>
## `ring_set_writer_nonblocking`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

```c
void ring_set_writer_nonblocking ( ring * r )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_set_writer_nonblocking`](../audio.lm2#L58483):**

```lm2
audio\modem\quiet\ring_set_writer_nonblocking(input_r)
```

**Реализация C:** [ring_blocking.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-122)

Источник: [ring_blocking.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-121) · [ring_blocking.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-64) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443) · [ring.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-32) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:32 (quiet: ring_set_writer_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-32) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)


<a id="method-capi_ce916305adad7817"></a>
## `ring_write`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `buf` | `const: @` | Исходные байты для копирования в кольцевой буфер. † |
| `len` | `size_t` | Число байтов для потребления, чтения, записи либо резервирования частичной записи. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t ring_write ( ring * r , const void * buf , size_t len )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`ring_write`](../audio.lm2#L57932):**

```lm2
audio\modem\quiet\ring_write(input_r input_buf input_len)
```

**Реализация C — варианты исходников:** [ring.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-37) · [ring_atomic.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-40) · [ring_blocking.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-127)

Источник: [ring_blocking.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-126) · [ring_blocking.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-43) · [Адаптер LMX: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921) · [ring.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-18) · [Адаптер LMX: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:18 (quiet: ring_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-18) · [Адаптер LMX: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921)


<a id="method-capi_4d3da08581ea7e5a"></a>
## `ring_write_partial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `buf` | `const: @` | Исходные байты для копирования в кольцевой буфер. † |
| `len` | `size_t` | Число байтов для потребления, чтения, записи либо резервирования частичной записи. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t ring_write_partial ( ring * r , const void * buf , size_t len )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`ring_write_partial`](../audio.lm2#L57940):**

```lm2
audio\modem\quiet\ring_write_partial(input_r input_buf input_len)
```

**Реализация C — варианты исходников:** [ring.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-148) · [ring_atomic.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-176) · [ring_blocking.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-247)

Источник: [ring.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-25) · [Адаптер LMX: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:25 (quiet: ring_write_partial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-25) · [Адаптер LMX: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921)


<a id="method-capi_399beb87027a9a63"></a>
## `ring_write_partial_commit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t ring_write_partial_commit ( ring * r )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`ring_write_partial_commit`](../audio.lm2#L58439):**

```lm2
audio\modem\quiet\ring_write_partial_commit(input_r)
```

**Реализация C — варианты исходников:** [ring.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-173) · [ring_atomic.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-201) · [ring_blocking.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-272)

Источник: [ring.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-26) · [Адаптер LMX: audio.lm2:58433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58433)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:26 (quiet: ring_write_partial_commit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-26) · [Адаптер LMX: audio.lm2:58433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58433)


<a id="method-capi_3389c9d9dc929d62"></a>
## `ring_write_partial_init`

необходимо вызывать с удержанием lock

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |
| `len` | `size_t` | Число байтов для потребления, чтения, записи либо резервирования частичной записи. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t ring_write_partial_init ( ring * r , size_t len )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`ring_write_partial_init`](../audio.lm2#L57970):**

```lm2
audio\modem\quiet\ring_write_partial_init(input_r input_len)
```

**Реализация C — варианты исходников:** [ring.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-115) · [ring_atomic.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-140) · [ring_blocking.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-193)

Источник: [ring_blocking.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-192) · [ring.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-24) · [Адаптер LMX: audio.lm2:57961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57961)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:24 (quiet: ring_write_partial_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-24) · [Адаптер LMX: audio.lm2:57961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57961)


<a id="method-capi_ac1e1fa6bd4b09d2"></a>
## `ring_writer_lock`

function lock ring_atomic поддерживает одно устройство чтения и одно устройство записи одновременно без какой-либо lock. Если одновременно будет работать более 1 устройств записи, то каждый модуль записи должен использовать ring_writer_lock/ring_writer_unlock . Если будет одновременное число устройств чтения более 1, то каждое устройство чтения должно использовать ring_reader_lock/ring_reader_unlock.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

```c
void ring_writer_lock ( ring * r )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_writer_lock`](../audio.lm2#L58492):**

```lm2
audio\modem\quiet\ring_writer_lock(input_r)
```

**Реализация C — варианты исходников:** [ring.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-216) · [ring_atomic.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-238) · [ring_blocking.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-371)

Источник: [ring_atomic.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_atomic.h&lang=ru#line-46) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443) · [ring.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-35) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:35 (quiet: ring_writer_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-35) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)


<a id="method-capi_24c942741dff2696"></a>
## `ring_writer_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@ring` | Состояние кольцевого буфера байтов: границы памяти, позиции чтения/записи, закрытие и незавершённая запись. † |

```c
void ring_writer_unlock ( ring * r )
```

**Нативный результат:** `void`.

**Форма вызова [`ring_writer_unlock`](../audio.lm2#L58498):**

```lm2
audio\modem\quiet\ring_writer_unlock(input_r)
```

**Реализация C — варианты исходников:** [ring.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-220) · [ring_atomic.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-242) · [ring_blocking.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-375)

Источник: [ring.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-36) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:36 (quiet: ring_writer_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-36) · [Адаптер LMX: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)
