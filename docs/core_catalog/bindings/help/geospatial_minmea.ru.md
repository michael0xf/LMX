# geospatial:minmea — справка по методам

Закреплённая версия исходников: `1.0.0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `minmea_tofloat`

После разбора сообщения приёмника в поле `reading` записано целое 25 и масштаб 10. Восстановим дробное значение.

```lm2
ReadDecimal:
    const: reading :@geo.minmea\struct_minmea_float
    return: float
    run:
        return: geo.minmea\minmea_tofloat(reading)
```

Деление на масштаб даёт 2,5. Единица измерения зависит от поля исходного сообщения.

[`minmea_tofloat`](#method-capi_5c12e8e371fabc52)

## Практические примеры

- [Координаты из сообщения GPS](#scenario-more_science_gps_position)

## Примеры вызовов

[`minmea_check`](#worked-capi_ffe28c23608dfadc)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_ffe28c23608dfadc"></a>
## `minmea_check`

Проверьте валидность предложения и контрольную сумму. Возвращает true для допустимых предложений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |
| `strict` | `native_bool` | Истина требует контрольную сумму; ложь допускает её отсутствие, сохраняя проверку присутствующей суммы. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_check ( const char * sentence , bool strict )
```

**Нативный результат:** `bool`.

**Форма вызова [`minmea_check`](../geo.lm2#L3713):**

```lm2
geo.minmea\minmea_check(input_sentence input_strict)
```

<a id="worked-capi_ffe28c23608dfadc"></a>
**Пример на LMX · `minmea_check`**

Сохраним ответ `minmea_check` и отметим его в счётчике истинных ответов.

```lm2
matches :int 0
flag :native_bool geo.minmea\minmea_check(sentence strict)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [minmea.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-44)

Источник: [minmea.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-204) · [LMX adapter: geo.lm2:3703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3703) · [minmea.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-207) · [LMX adapter: geo.lm2:3703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3703)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_72612dea011e4473"></a>
## `minmea_checksum`

Вычислить контрольную сумму необработанного предложения. Не проверяет целостность предложения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t minmea_checksum ( const char * sentence )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`minmea_checksum`](../geo.lm2#L3659):**

```lm2
geo.minmea\minmea_checksum(input_sentence)
```

**Реализация C:** [minmea.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-29)

Источник: [minmea.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-199) · [LMX adapter: geo.lm2:3652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3652) · [minmea.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-202) · [LMX adapter: geo.lm2:3652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3652)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_c1d1e5a55f0feeb5"></a>
## `minmea_getdatetime`

Преобразуйте представление даты/времени GPS UTC  в календарное время UNIX.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@tm` | Принимает календарные дату и время UTC в структуре календарного времени C. † |
| `date` | `const: @struct_minmea_date` | Календарная дата GPS в UTC с днём, месяцем и двузначным годом. † |
| `time_` | `const: @struct_minmea_time` | Время GPS в UTC с часами, минутами, секундами и долями секунды. † |

**Тип результата LMX:** `int`.

```c
int minmea_getdatetime ( struct tm * tm , const struct minmea_date * date , const struct minmea_time * time_ )
```

**Нативный результат:** `int`.

**Форма вызова [`minmea_getdatetime`](../geo.lm2#L3884):**

```lm2
geo.minmea\minmea_getdatetime(input_tm input_date input_time_)
```

**Реализация C:** [minmea.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-643)

Источник: [minmea.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-253) · [LMX adapter: geo.lm2:3874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3874) · [minmea.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-256) · [LMX adapter: geo.lm2:3874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3874)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_d2bd8ac8ffe0feae"></a>
## `minmea_gettime`

Преобразуйте представление даты/времени GPS UTC  в метку времени UNIX.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ts` | `@timespec` | Принимает время Unix в секундах и наносекундах, полученное из даты и времени GPS. † |
| `date` | `const: @struct_minmea_date` | Календарная дата GPS в UTC с днём, месяцем и двузначным годом. † |
| `time_` | `const: @struct_minmea_time` | Время GPS в UTC с часами, минутами, секундами и долями секунды. † |

**Тип результата LMX:** `int`.

```c
int minmea_gettime ( struct timespec * ts , const struct minmea_date * date , const struct minmea_time * time_ )
```

**Нативный результат:** `int`.

**Форма вызова [`minmea_gettime`](../geo.lm2#L3869):**

```lm2
geo.minmea\minmea_gettime(input_ts input_date input_time_)
```

**Реализация C:** [minmea.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-665)

Источник: [minmea.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-258) · [LMX adapter: geo.lm2:3859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3859) · [minmea.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-261) · [LMX adapter: geo.lm2:3859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3859)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_a204273c8c74d68f"></a>
## `minmea_isfield`

Проверьте, принадлежит ли символ к набору символов, разрешенному в field данных предложения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Входной символ, проверяемый на принадлежность допустимым символам поля данных NMEA. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool minmea_isfield ( char c )
```

**Нативный результат:** `bool`.

**Форма вызова [`minmea_isfield`](../geo.lm2#L3647):**

```lm2
geo.minmea\minmea_isfield(input_c)
```

**Реализация в заголовке:** [minmea.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-310) · [LMX adapter: geo.lm2:3641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3641)

Источник: [minmea.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-306) · [LMX adapter: geo.lm2:3641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3641) · [minmea.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-310) · [LMX adapter: geo.lm2:3641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3641)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_b16e16f90adabc8f"></a>
## `minmea_parse_gbs`

Разберите определенный type предложения. Возвращает true в случае успеха.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gbs` | Целевая запись, принимающая оценки обнаружения сбоев GPS для широты, долготы и высоты, а также сведения об ошибках спутников. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gbs ( struct minmea_sentence_gbs * frame , const char * sentence )
```

**Нативный результат:** `bool`.

**Форма вызова [`minmea_parse_gbs`](../geo.lm2#L3742):**

```lm2
geo.minmea\minmea_parse_gbs(input_frame input_sentence)
```

**Реализация C:** [minmea.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-395)

Источник: [minmea.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-240) · [LMX adapter: geo.lm2:3732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3732) · [minmea.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-243) · [LMX adapter: geo.lm2:3732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3732)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_c3d5f3b2f957ecaa"></a>
## `minmea_parse_gga`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gga` | Целевая запись, принимающая время UTC, положение, качество фиксации, число спутников, снижение точности и высоту. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gga ( struct minmea_sentence_gga * frame , const char * sentence )
```

**Нативный результат:** `bool`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_parse_gga`](../geo.lm2#L3756):**

```lm2
geo.minmea\minmea_parse_gga(input_frame input_sentence)
```

**Реализация C:** [minmea.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-445)

Источник: [minmea.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-245) · [LMX adapter: geo.lm2:3747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3747) · [example.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-45)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_c0a964df13f1aeac"></a>
## `minmea_parse_gll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gll` | Целевая запись, принимающая широту, долготу, время UTC и признаки достоверности и режима. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gll ( struct minmea_sentence_gll * frame , const char * sentence )
```

**Нативный результат:** `bool`.

**Форма вызова [`minmea_parse_gll`](../geo.lm2#L3770):**

```lm2
geo.minmea\minmea_parse_gll(input_frame input_sentence)
```

**Реализация C:** [minmea.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-502)

Источник: [minmea.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-247) · [LMX adapter: geo.lm2:3761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3761)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_7bfd3430e1f19f99"></a>
## `minmea_parse_gsa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gsa` | Целевая запись, принимающая режим фиксации, идентификаторы активных спутников и значения геометрического снижения точности. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gsa ( struct minmea_sentence_gsa * frame , const char * sentence )
```

**Нативный результат:** `bool`.

**Форма вызова [`minmea_parse_gsa`](../geo.lm2#L3784):**

```lm2
geo.minmea\minmea_parse_gsa(input_frame input_sentence)
```

**Реализация C:** [minmea.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-472)

Источник: [minmea.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-246) · [LMX adapter: geo.lm2:3775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3775)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_7adef0d696e6d37a"></a>
## `minmea_parse_gst`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gst` | Целевая запись, принимающая статистику шума псевдодальности и эллипса ошибки положения. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gst ( struct minmea_sentence_gst * frame , const char * sentence )
```

**Нативный результат:** `bool`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_parse_gst`](../geo.lm2#L3798):**

```lm2
geo.minmea\minmea_parse_gst(input_frame input_sentence)
```

**Реализация C:** [minmea.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-525)

Источник: [minmea.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-248) · [LMX adapter: geo.lm2:3789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3789) · [example.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-55)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_57b96ee0349422e6"></a>
## `minmea_parse_gsv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gsv` | Целевая запись, принимающая идентификаторы видимых спутников, высоту над горизонтом, азимут и отношения сигнала к шуму. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gsv ( struct minmea_sentence_gsv * frame , const char * sentence )
```

**Нативный результат:** `bool`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_parse_gsv`](../geo.lm2#L3812):**

```lm2
geo.minmea\minmea_parse_gsv(input_frame input_sentence)
```

**Реализация C:** [minmea.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-545)

Источник: [minmea.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-249) · [LMX adapter: geo.lm2:3803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3803) · [example.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-77)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_22ea8328bbc6c294"></a>
## `minmea_parse_rmc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_rmc` | Целевая запись, принимающая дату и время UTC, достоверность, положение, путевую скорость, курс и магнитное склонение. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_rmc ( struct minmea_sentence_rmc * frame , const char * sentence )
```

**Нативный результат:** `bool`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_parse_rmc`](../geo.lm2#L3826):**

```lm2
geo.minmea\minmea_parse_rmc(input_frame input_sentence)
```

**Реализация C:** [minmea.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-416)

Источник: [minmea.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-244) · [LMX adapter: geo.lm2:3817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3817) · [example.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-24)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)

<a id="scenario-more_science_gps_position"></a>
**Координаты из сообщения GPS**

Разберём сообщение RMC, где координаты записаны в градусах и минутах. Проверим контрольную сумму и признак действительного измерения, затем переведём координаты в десятичные градусы.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/geo.lm2"
include: "../bindings/math.lm2"

GpsPosition:
    return: int
    run:
        const: sentence :@char "$GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A"
        fix :geo.minmea\struct_minmea_sentence_rmc
        standard.assert(geo.minmea_check(sentence 1))
        standard.assert(geo.minmea_parse_rmc(@fix sentence) && fix\valid)
        standard.assert(math.fabs(geo.minmea_tocoord(@(fix\latitude)) - 48.1173) < 1e-5)
        standard.assert(math.fabs(geo.minmea_tocoord(@(fix\longitude)) - 11.5166666667) < 1e-5)
        standard.assert(fix\time\hours = 12 && fix\time\minutes = 35 && fix\time\seconds = 19)
        standard.puts("GPS = 48.117300, 11.516667; time = 12:35:19")
        return: 0
```

Получаем широту 48.1173° и долготу 11.5166667° с допуском 0,00001°. Поля времени содержат 12:35:19.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gps_position.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gps_position.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_802f6638a71ed755"></a>
## `minmea_parse_vtg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_vtg` | Целевая запись, принимающая истинный и магнитный путевой курс, путевые скорости и режим определения положения. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_vtg ( struct minmea_sentence_vtg * frame , const char * sentence )
```

**Нативный результат:** `bool`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_parse_vtg`](../geo.lm2#L3840):**

```lm2
geo.minmea\minmea_parse_vtg(input_frame input_sentence)
```

**Реализация C:** [minmea.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-583)

Источник: [minmea.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-250) · [LMX adapter: geo.lm2:3831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3831) · [example.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-94)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_18931d033ad88495"></a>
## `minmea_parse_zda`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_zda` | Целевая запись, принимающая время UTC, календарную дату и смещения местного часового пояса. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_zda ( struct minmea_sentence_zda * frame , const char * sentence )
```

**Нативный результат:** `bool`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_parse_zda`](../geo.lm2#L3854):**

```lm2
geo.minmea\minmea_parse_zda(input_frame input_sentence)
```

**Реализация C:** [minmea.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-619)

Источник: [minmea.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-251) · [LMX adapter: geo.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3845) · [example.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-111)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_2c74ad8341cd0418"></a>
## `minmea_rescale`

Измените масштаб значения с фиксированной точкой на другой масштаб. Округляет в сторону нуля.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `const: @struct_minmea_float` | Число с фиксированной точкой, представленное целым числителем и делителем масштаба. † |
| `new_scale` | `int_least32_t` | Новый делитель для представления того же числа с фиксированной точкой с усечением к нулю. † |

**Тип результата LMX:** `int_least32_t`.

```c
static inline int_least32_t minmea_rescale ( const struct minmea_float * f , int_least32_t new_scale )
```

**Нативный результат:** `int_least32_t`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_rescale`](../geo.lm2#L3727):**

```lm2
geo.minmea\minmea_rescale(input_f input_new_scale)
```

**Реализация в заголовке:** [minmea.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-266) · [LMX adapter: geo.lm2:3718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3718)

Источник: [minmea.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-263) · [LMX adapter: geo.lm2:3718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3718) · [minmea.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-266) · [LMX adapter: geo.lm2:3718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3718) · [example.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-30)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_22cb006ea8444816"></a>
## `minmea_scan`

Scanf-подобный процессор для предложений NMEA. Поддерживает следующие format: c — одиночный символ (char *) d — направление, возвращается как 1/-1, default 0 (int *) f — дробный, возвращается как значение + масштаб (struct minmea_float *) i — десятичный, ноль по умолчанию (int *) s — string (char *) t - идентификатор и type говорящего (объединение minmea_type *) D - дата (struct minmea_date *) T - отметка времени (struct minmea_time *) _ - игнорировать это field; - следующие field являются необязательными. В случае успеха возвращается true. Подробности смотрите в исходном коде библиотеки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |
| `format` | `const: @char` | Шаблон декодирования полей, выбирающий символы, числа, строки, поля даты и времени и необязательные поля. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
bool minmea_scan ( const char * sentence , const char * format , ... )
```

**Нативный результат:** `bool`.

**Форма вызова `minmea_scan`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [minmea.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-88)

Источник: [minmea.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-224) · [Описание LMX: geospatial_minmea.lmx:56](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_minmea.lmx&lang=ru#line-56) · [minmea.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-238) · [Описание LMX: geospatial_minmea.lmx:56](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_minmea.lmx&lang=ru#line-56)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_268fe564b358c56c"></a>
## `minmea_sentence`

Получите идентификатор предложения в виде string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `id` | `enum_minmea_sentence_id` | Перечисление вида предложения NMEA, для которого запрашивается текстовый идентификатор. † |

**Тип результата LMX:** `const: @char`.

```c
const char * minmea_sentence ( enum minmea_sentence_id id )
```

**Нативный результат:** `const char *`.

**Форма вызова [`minmea_sentence`](../geo.lm2#L3670):**

```lm2
geo.minmea\minmea_sentence(input_id)
```

**Реализация C:** [minmea.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-370)

Источник: [minmea.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-214) · [LMX adapter: geo.lm2:3664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3664) · [minmea.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-217) · [LMX adapter: geo.lm2:3664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3664)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_a933f08abb88d77f"></a>
## `minmea_sentence_id`

Определите идентификатор предложения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |
| `strict` | `native_bool` | Истина требует контрольную сумму; ложь допускает её отсутствие, сохраняя проверку присутствующей суммы. † |

**Тип результата LMX:** `enum_minmea_sentence_id`.

```c
enum minmea_sentence_id minmea_sentence_id ( const char * sentence , bool strict )
```

**Нативный результат:** `enum minmea_sentence_id`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_sentence_id`](../geo.lm2#L3699):**

```lm2
geo.minmea\minmea_sentence_id(input_sentence input_strict)
```

**Реализация C:** [minmea.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-377)

Источник: [minmea.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-219) · [LMX adapter: geo.lm2:3689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3689) · [minmea.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-222) · [LMX adapter: geo.lm2:3689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3689) · [example.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-21)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_567659d9bef60a12"></a>
## `minmea_talker_id`

Определить идентификатор говорящего.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `talker` | `@[]char` | Трёхбайтовый целевой буфер для двухсимвольного идентификатора отправителя и завершающего нуля. † |
| `sentence` | `const: @char` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_talker_id ( char talker [ 3 ] , const char * sentence )
```

**Нативный результат:** `bool`.

**Форма вызова [`minmea_talker_id`](../geo.lm2#L3684):**

```lm2
geo.minmea\minmea_talker_id(input_talker input_sentence)
```

**Реализация C:** [minmea.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-339)

Источник: [minmea.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-209) · [LMX adapter: geo.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3675) · [minmea.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-212) · [LMX adapter: geo.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3675)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_d7ad54cddeb8a504"></a>
## `minmea_tocoord`

Преобразуйте необработанную координату в значение DD.DDD...  с плавающей запятой. Возвращает NaN для значений "unknown".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `const: @struct_minmea_float` | Широта либо долгота NMEA в градусах и минутах с фиксированной точкой для преобразования в десятичные градусы. † |

**Тип результата LMX:** `float`.

```c
static inline float minmea_tocoord ( const struct minmea_float * f )
```

**Нативный результат:** `float`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_tocoord`](../geo.lm2#L3896):**

```lm2
geo.minmea\minmea_tocoord(input_f)
```

**Реализация в заголовке:** [minmea.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-293) · [LMX adapter: geo.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3889)

Источник: [minmea.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-289) · [LMX adapter: geo.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3889) · [minmea.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-293) · [LMX adapter: geo.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3889) · [example.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-34)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)


<a id="method-capi_5c12e8e371fabc52"></a>
## `minmea_tofloat`

Преобразуйте значение с фиксированной точкой в значение с плавающей запятой. Возвращает NaN для значений "unknown".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `const: @struct_minmea_float` | Число с фиксированной точкой, представленное целым числителем и делителем масштаба. † |

**Тип результата LMX:** `float`.

```c
static inline float minmea_tofloat ( const struct minmea_float * f )
```

**Нативный результат:** `float`.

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

Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

**Форма вызова [`minmea_tofloat`](../geo.lm2#L3902):**

```lm2
geo.minmea\minmea_tofloat(input_f)
```

**Реализация в заголовке:** [minmea.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-282) · [LMX adapter: geo.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3889)

Источник: [minmea.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-278) · [LMX adapter: geo.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3889) · [minmea.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-282) · [LMX adapter: geo.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3889) · [example.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-36)

[По теме: Как geodesics определяют расстояния и направления на Земле](../../../../html/read.html?doc=html/reading/geodesy.ru.md&lang=ru)
