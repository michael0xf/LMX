# geospatial:minmea — справка по методам

Закреплённая версия исходников: `1.0.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_ffe28c23608dfadc"></a>
## `minmea_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sentence` | `const char *` | Параметр исходного C-объявления. |
| `strict` | `bool` | Параметр исходного C-объявления. |

```c
bool minmea_check ( const char * sentence , bool strict )
```

Проверьте валидность предложения и контрольную сумму. Возвращает true для допустимых предложений.

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\minmea\minmea_check(sentence := input_sentence; strict := input_strict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:204](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L204) · [minmea.h:207](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)


<a id="method-capi_72612dea011e4473"></a>
## `minmea_checksum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
uint8_t minmea_checksum ( const char * sentence )
```

Вычислить контрольную сумму необработанного предложения. Не проверяет целостность предложения.

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
geo\minmea\minmea_checksum(sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:199](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L199) · [minmea.h:202](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)


<a id="method-capi_c1d1e5a55f0feeb5"></a>
## `minmea_getdatetime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `struct tm *` | Параметр исходного C-объявления. |
| `date` | `const struct minmea_date *` | Параметр исходного C-объявления. |
| `time_` | `const struct minmea_time *` | Параметр исходного C-объявления. |

```c
int minmea_getdatetime ( struct tm * tm , const struct minmea_date * date , const struct minmea_time * time_ )
```

Преобразуйте представление даты/времени GPS UTC  в календарное время UNIX.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\minmea\minmea_getdatetime(tm := input_tm; date := input_date; time_ := input_time_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:253](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L253) · [minmea.h:256](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)


<a id="method-capi_d2bd8ac8ffe0feae"></a>
## `minmea_gettime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ts` | `struct timespec *` | Параметр исходного C-объявления. |
| `date` | `const struct minmea_date *` | Параметр исходного C-объявления. |
| `time_` | `const struct minmea_time *` | Параметр исходного C-объявления. |

```c
int minmea_gettime ( struct timespec * ts , const struct minmea_date * date , const struct minmea_time * time_ )
```

Преобразуйте представление даты/времени GPS UTC  в метку времени UNIX.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\minmea\minmea_gettime(ts := input_ts; date := input_date; time_ := input_time_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:258](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L258) · [minmea.h:261](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)


<a id="method-capi_a204273c8c74d68f"></a>
## `minmea_isfield`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
static inline bool minmea_isfield ( char c )
```

Проверьте, принадлежит ли символ к набору символов, разрешенному в field данных предложения.

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\minmea\minmea_isfield(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:306](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L306) · [minmea.h:310](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)


<a id="method-capi_b16e16f90adabc8f"></a>
## `minmea_parse_gbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_gbs *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_gbs ( struct minmea_sentence_gbs * frame , const char * sentence )
```

Разберите определенный type предложения. Возвращает true в случае успеха.

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_gbs(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:240](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L240) · [minmea.h:243](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)


<a id="method-capi_c3d5f3b2f957ecaa"></a>
## `minmea_parse_gga`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_gga *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_gga ( struct minmea_sentence_gga * frame , const char * sentence )
```

**Native result:** `bool`.

**Фрагмент исходного примера:**

```c
    }
} break;

case MINMEA_SENTENCE_GGA: {
    struct minmea_sentence_gga frame;
    if (minmea_parse_gga(&frame, line)) {
        printf(INDENT_SPACES "$xxGGA: fix quality: %d\n", frame.fix_quality);
    }
    else {
        printf(INDENT_SPACES "$xxGGA sentence is not parsed\n");
    }
} break;

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_gga(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:245](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245) · [example.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0a964df13f1aeac"></a>
## `minmea_parse_gll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_gll *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_gll ( struct minmea_sentence_gll * frame , const char * sentence )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_gll(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:247](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7bfd3430e1f19f99"></a>
## `minmea_parse_gsa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_gsa *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_gsa ( struct minmea_sentence_gsa * frame , const char * sentence )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_gsa(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:246](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7adef0d696e6d37a"></a>
## `minmea_parse_gst`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_gst *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_gst ( struct minmea_sentence_gst * frame , const char * sentence )
```

**Native result:** `bool`.

**Фрагмент исходного примера:**

```c
    }
} break;

case MINMEA_SENTENCE_GST: {
    struct minmea_sentence_gst frame;
    if (minmea_parse_gst(&frame, line)) {
        printf(INDENT_SPACES "$xxGST: raw latitude,longitude and altitude error deviation: (%d/%d,%d/%d,%d/%d)\n",
                frame.latitude_error_deviation.value, frame.latitude_error_deviation.scale,
                frame.longitude_error_deviation.value, frame.longitude_error_deviation.scale,
                frame.altitude_error_deviation.value, frame.altitude_error_deviation.scale);
        printf(INDENT_SPACES "$xxGST fixed point latitude,longitude and altitude error deviation"
               " scaled to one decimal place: (%d,%d,%d)\n",
                minmea_rescale(&frame.latitude_error_deviation, 10),
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_gst(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:248](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248) · [example.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57b96ee0349422e6"></a>
## `minmea_parse_gsv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_gsv *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_gsv ( struct minmea_sentence_gsv * frame , const char * sentence )
```

**Native result:** `bool`.

**Фрагмент исходного примера:**

```c
    }
} break;

case MINMEA_SENTENCE_GSV: {
    struct minmea_sentence_gsv frame;
    if (minmea_parse_gsv(&frame, line)) {
        printf(INDENT_SPACES "$xxGSV: message %d of %d\n", frame.msg_nr, frame.total_msgs);
        printf(INDENT_SPACES "$xxGSV: satellites in view: %d\n", frame.total_sats);
        for (int i = 0; i < 4; i++)
            printf(INDENT_SPACES "$xxGSV: sat nr %d, elevation: %d, azimuth: %d, snr: %f dbm\n",
                frame.sats[i].nr,
                frame.sats[i].elevation,
                frame.sats[i].azimuth,
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_gsv(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:249](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249) · [example.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22ea8328bbc6c294"></a>
## `minmea_parse_rmc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_rmc *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_rmc ( struct minmea_sentence_rmc * frame , const char * sentence )
```

**Native result:** `bool`.

**Фрагмент исходного примера:**

```c
while (fgets(line, sizeof(line), stdin) != NULL) {
    printf("%s", line);
    switch (minmea_sentence_id(line, false)) {
        case MINMEA_SENTENCE_RMC: {
            struct minmea_sentence_rmc frame;
            if (minmea_parse_rmc(&frame, line)) {
                printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
                        frame.latitude.value, frame.latitude.scale,
                        frame.longitude.value, frame.longitude.scale,
                        frame.speed.value, frame.speed.scale);
                printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
                        minmea_rescale(&frame.latitude, 1000),
                        minmea_rescale(&frame.longitude, 1000),
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_rmc(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:244](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244) · [example.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_802f6638a71ed755"></a>
## `minmea_parse_vtg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_vtg *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_vtg ( struct minmea_sentence_vtg * frame , const char * sentence )
```

**Native result:** `bool`.

**Фрагмент исходного примера:**

```c
    }
} break;

case MINMEA_SENTENCE_VTG: {
   struct minmea_sentence_vtg frame;
   if (minmea_parse_vtg(&frame, line)) {
        printf(INDENT_SPACES "$xxVTG: true track degrees = %f\n",
               minmea_tofloat(&frame.true_track_degrees));
        printf(INDENT_SPACES "        magnetic track degrees = %f\n",
               minmea_tofloat(&frame.magnetic_track_degrees));
        printf(INDENT_SPACES "        speed knots = %f\n",
                minmea_tofloat(&frame.speed_knots));
        printf(INDENT_SPACES "        speed kph = %f\n",
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_vtg(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:250](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250) · [example.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18931d033ad88495"></a>
## `minmea_parse_zda`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame` | `struct minmea_sentence_zda *` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_parse_zda ( struct minmea_sentence_zda * frame , const char * sentence )
```

**Native result:** `bool`.

**Фрагмент исходного примера:**

```c
   }
} break;

case MINMEA_SENTENCE_ZDA: {
    struct minmea_sentence_zda frame;
    if (minmea_parse_zda(&frame, line)) {
        printf(INDENT_SPACES "$xxZDA: %d:%d:%d %02d.%02d.%d UTC%+03d:%02d\n",
               frame.time.hours,
               frame.time.minutes,
               frame.time.seconds,
               frame.date.day,
               frame.date.month,
               frame.date.year,
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_parse_zda(frame := input_frame; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:251](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251) · [example.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c74ad8341cd0418"></a>
## `minmea_rescale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `const struct minmea_float *` | Параметр исходного C-объявления. |
| `new_scale` | `int_least32_t` | Параметр исходного C-объявления. |

```c
static inline int_least32_t minmea_rescale ( const struct minmea_float * f , int_least32_t new_scale )
```

Измените масштаб значения с фиксированной точкой на другой масштаб. Округляет в сторону нуля.

**Native result:** `int_least32_t`.

**Фрагмент исходного примера:**

```c
    printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
            frame.latitude.value, frame.latitude.scale,
            frame.longitude.value, frame.longitude.scale,
            frame.speed.value, frame.speed.scale);
    printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
            minmea_rescale(&frame.latitude, 1000),
            minmea_rescale(&frame.longitude, 1000),
            minmea_rescale(&frame.speed, 1000));
    printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
            minmea_tocoord(&frame.latitude),
            minmea_tocoord(&frame.longitude),
            minmea_tofloat(&frame.speed));
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_rescale(f := input_f; new_scale := input_new_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:263](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L263) · [minmea.h:266](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266) · [example.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L30)


<a id="method-capi_22cb006ea8444816"></a>
## `minmea_scan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sentence` | `const char *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
bool minmea_scan ( const char * sentence , const char * format , ... )
```

Scanf-подобный процессор для предложений NMEA. Поддерживает следующие format: c — одиночный символ (char *) d — направление, возвращается как 1/-1, default 0 (int *) f — дробный, возвращается как значение + масштаб (struct minmea_float *) i — десятичный, ноль по умолчанию (int *) s — string (char *) t - идентификатор и type говорящего (объединение minmea_type *) D - дата (struct minmea_date *) T - отметка времени (struct minmea_time *) _ - игнорировать это field; - следующие field являются необязательными. В случае успеха возвращается true. Подробности смотрите в исходном коде библиотеки.

**Native result:** `bool`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [minmea.h:224](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L224) · [minmea.h:238](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)


<a id="method-capi_268fe564b358c56c"></a>
## `minmea_sentence`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `id` | `enum minmea_sentence_id` | Параметр исходного C-объявления. |

```c
const char * minmea_sentence ( enum minmea_sentence_id id )
```

Получите идентификатор предложения в виде string.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
geo\minmea\minmea_sentence(id := input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:214](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L214) · [minmea.h:217](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)


<a id="method-capi_a933f08abb88d77f"></a>
## `minmea_sentence_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sentence` | `const char *` | Параметр исходного C-объявления. |
| `strict` | `bool` | Параметр исходного C-объявления. |

```c
enum minmea_sentence_id minmea_sentence_id ( const char * sentence , bool strict )
```

Определите идентификатор предложения.

**Native result:** `enum minmea_sentence_id`.

**Фрагмент исходного примера:**

```c
int main(void)
{
    char line[MINMEA_MAX_SENTENCE_LENGTH];
    while (fgets(line, sizeof(line), stdin) != NULL) {
        printf("%s", line);
        switch (minmea_sentence_id(line, false)) {
            case MINMEA_SENTENCE_RMC: {
                struct minmea_sentence_rmc frame;
                if (minmea_parse_rmc(&frame, line)) {
                    printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
                            frame.latitude.value, frame.latitude.scale,
                            frame.longitude.value, frame.longitude.scale,
                            frame.speed.value, frame.speed.scale);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_sentence_id(sentence := input_sentence; strict := input_strict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:219](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L219) · [minmea.h:222](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222) · [example.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L21)


<a id="method-capi_567659d9bef60a12"></a>
## `minmea_talker_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `talker` | `char [ 3 ]` | Параметр исходного C-объявления. |
| `sentence` | `const char *` | Параметр исходного C-объявления. |

```c
bool minmea_talker_id ( char talker [ 3 ] , const char * sentence )
```

Определить идентификатор говорящего.

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\minmea\minmea_talker_id(talker := input_talker; sentence := input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:209](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L209) · [minmea.h:212](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)


<a id="method-capi_d7ad54cddeb8a504"></a>
## `minmea_tocoord`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `const struct minmea_float *` | Параметр исходного C-объявления. |

```c
static inline float minmea_tocoord ( const struct minmea_float * f )
```

Преобразуйте необработанную координату в значение DD.DDD...  с плавающей запятой. Возвращает NaN для значений "unknown".

**Native result:** `float`.

**Фрагмент исходного примера:**

```c
        printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
                minmea_rescale(&frame.latitude, 1000),
                minmea_rescale(&frame.longitude, 1000),
                minmea_rescale(&frame.speed, 1000));
        printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
                minmea_tocoord(&frame.latitude),
                minmea_tocoord(&frame.longitude),
                minmea_tofloat(&frame.speed));
    }
    else {
        printf(INDENT_SPACES "$xxRMC sentence is not parsed\n");
    }
} break;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_tocoord(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:289](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L289) · [minmea.h:293](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293) · [example.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L34)


<a id="method-capi_5c12e8e371fabc52"></a>
## `minmea_tofloat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `const struct minmea_float *` | Параметр исходного C-объявления. |

```c
static inline float minmea_tofloat ( const struct minmea_float * f )
```

Преобразуйте значение с фиксированной точкой в значение с плавающей запятой. Возвращает NaN для значений "unknown".

**Native result:** `float`.

**Фрагмент исходного примера:**

```c
                minmea_rescale(&frame.longitude, 1000),
                minmea_rescale(&frame.speed, 1000));
        printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
                minmea_tocoord(&frame.latitude),
                minmea_tocoord(&frame.longitude),
                minmea_tofloat(&frame.speed));
    }
    else {
        printf(INDENT_SPACES "$xxRMC sentence is not parsed\n");
    }
} break;

case MINMEA_SENTENCE_GGA: {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова:**

```lm2
geo\minmea\minmea_tofloat(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minmea.h:278](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L278) · [minmea.h:282](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L36)
