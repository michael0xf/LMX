# geospatial:minmea — справка по методам

Закреплённая версия исходников: `1.0.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_ffe28c23608dfadc"></a>
## `minmea_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |
| `strict` | `native_bool` | Истина требует контрольную сумму; ложь допускает её отсутствие, сохраняя проверку присутствующей суммы. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_check ( const char * sentence , bool strict )
```

Проверьте валидность предложения и контрольную сумму. Возвращает true для допустимых предложений.

**Нативный результат:** `bool`.

**Форма вызова [`minmea_check`](../geo.lm2#L3859):**

```lm2
geo\minmea\minmea_check(input_sentence input_strict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-44)

Источник: [minmea.h:204](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L204) · [minmea.h:207](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_check](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)


<a id="method-capi_72612dea011e4473"></a>
## `minmea_checksum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t minmea_checksum ( const char * sentence )
```

Вычислить контрольную сумму необработанного предложения. Не проверяет целостность предложения.

**Нативный результат:** `uint8_t`.

**Форма вызова [`minmea_checksum`](../geo.lm2#L3770):**

```lm2
geo\minmea\minmea_checksum(input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-29)

Источник: [minmea.h:199](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L199) · [minmea.h:202](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_checksum](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)


<a id="method-capi_c1d1e5a55f0feeb5"></a>
## `minmea_getdatetime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@tm` | Принимает календарные дату и время UTC в структуре календарного времени C. † |
| `date` | `@const_struct_minmea_date` | Календарная дата GPS в UTC с днём, месяцем и двузначным годом. † |
| `time_` | `@const_struct_minmea_time` | Время GPS в UTC с часами, минутами, секундами и долями секунды. † |

**Тип результата LMX:** `int`.

```c
int minmea_getdatetime ( struct tm * tm , const struct minmea_date * date , const struct minmea_time * time_ )
```

Преобразуйте представление даты/времени GPS UTC  в календарное время UNIX.

**Нативный результат:** `int`.

**Форма вызова [`minmea_getdatetime`](../geo.lm2#L4011):**

```lm2
geo\minmea\minmea_getdatetime(input_tm input_date input_time_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-643)

Источник: [minmea.h:253](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L253) · [minmea.h:256](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_getdatetime](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)


<a id="method-capi_d2bd8ac8ffe0feae"></a>
## `minmea_gettime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ts` | `@timespec` | Принимает время Unix в секундах и наносекундах, полученное из даты и времени GPS. † |
| `date` | `@const_struct_minmea_date` | Календарная дата GPS в UTC с днём, месяцем и двузначным годом. † |
| `time_` | `@const_struct_minmea_time` | Время GPS в UTC с часами, минутами, секундами и долями секунды. † |

**Тип результата LMX:** `int`.

```c
int minmea_gettime ( struct timespec * ts , const struct minmea_date * date , const struct minmea_time * time_ )
```

Преобразуйте представление даты/времени GPS UTC  в метку времени UNIX.

**Нативный результат:** `int`.

**Форма вызова [`minmea_gettime`](../geo.lm2#L3996):**

```lm2
geo\minmea\minmea_gettime(input_ts input_date input_time_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-665)

Источник: [minmea.h:258](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L258) · [minmea.h:261](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_gettime](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)


<a id="method-capi_a204273c8c74d68f"></a>
## `minmea_isfield`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Входной символ, проверяемый на принадлежность допустимым символам поля данных NMEA. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool minmea_isfield ( char c )
```

Проверьте, принадлежит ли символ к набору символов, разрешенному в field данных предложения.

**Нативный результат:** `bool`.

**Форма вызова [`minmea_isfield`](../geo.lm2#L3759):**

```lm2
geo\minmea\minmea_isfield(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [minmea.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-310)

Источник: [minmea.h:306](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L306) · [minmea.h:310](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_isfield](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)


<a id="method-capi_b16e16f90adabc8f"></a>
## `minmea_parse_gbs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gbs` | Целевая запись, принимающая оценки обнаружения сбоев GPS для широты, долготы и высоты, а также сведения об ошибках спутников. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gbs ( struct minmea_sentence_gbs * frame , const char * sentence )
```

Разберите определенный type предложения. Возвращает true в случае успеха.

**Нативный результат:** `bool`.

**Форма вызова [`minmea_parse_gbs`](../geo.lm2#L3885):**

```lm2
geo\minmea\minmea_parse_gbs(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-395)

Источник: [minmea.h:240](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L240) · [minmea.h:243](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gbs](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)


<a id="method-capi_c3d5f3b2f957ecaa"></a>
## `minmea_parse_gga`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gga` | Целевая запись, принимающая время UTC, положение, качество фиксации, число спутников, снижение точности и высоту. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_parse_gga`](../geo.lm2#L3897):**

```lm2
geo\minmea\minmea_parse_gga(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-445)

Источник: [minmea.h:245](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245) · [example.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L45)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gga](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245)


<a id="method-capi_c0a964df13f1aeac"></a>
## `minmea_parse_gll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gll` | Целевая запись, принимающая широту, долготу, время UTC и признаки достоверности и режима. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gll ( struct minmea_sentence_gll * frame , const char * sentence )
```

**Нативный результат:** `bool`.

**Форма вызова [`minmea_parse_gll`](../geo.lm2#L3909):**

```lm2
geo\minmea\minmea_parse_gll(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-502)

Источник: [minmea.h:247](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gll](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)


<a id="method-capi_7bfd3430e1f19f99"></a>
## `minmea_parse_gsa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gsa` | Целевая запись, принимающая режим фиксации, идентификаторы активных спутников и значения геометрического снижения точности. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_parse_gsa ( struct minmea_sentence_gsa * frame , const char * sentence )
```

**Нативный результат:** `bool`.

**Форма вызова [`minmea_parse_gsa`](../geo.lm2#L3921):**

```lm2
geo\minmea\minmea_parse_gsa(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-472)

Источник: [minmea.h:246](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gsa](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)


<a id="method-capi_7adef0d696e6d37a"></a>
## `minmea_parse_gst`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gst` | Целевая запись, принимающая статистику шума псевдодальности и эллипса ошибки положения. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_parse_gst`](../geo.lm2#L3933):**

```lm2
geo\minmea\minmea_parse_gst(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-525)

Источник: [minmea.h:248](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248) · [example.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L55)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gst](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248)


<a id="method-capi_57b96ee0349422e6"></a>
## `minmea_parse_gsv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gsv` | Целевая запись, принимающая идентификаторы видимых спутников, высоту над горизонтом, азимут и отношения сигнала к шуму. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_parse_gsv`](../geo.lm2#L3945):**

```lm2
geo\minmea\minmea_parse_gsv(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-545)

Источник: [minmea.h:249](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249) · [example.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L77)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gsv](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249)


<a id="method-capi_22ea8328bbc6c294"></a>
## `minmea_parse_rmc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_rmc` | Целевая запись, принимающая дату и время UTC, достоверность, положение, путевую скорость, курс и магнитное склонение. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_parse_rmc`](../geo.lm2#L3957):**

```lm2
geo\minmea\minmea_parse_rmc(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-416)

Источник: [minmea.h:244](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244) · [example.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L24)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_rmc](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244)


<a id="method-capi_802f6638a71ed755"></a>
## `minmea_parse_vtg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_vtg` | Целевая запись, принимающая истинный и магнитный путевой курс, путевые скорости и режим определения положения. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_parse_vtg`](../geo.lm2#L3969):**

```lm2
geo\minmea\minmea_parse_vtg(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-583)

Источник: [minmea.h:250](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250) · [example.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L94)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_vtg](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250)


<a id="method-capi_18931d033ad88495"></a>
## `minmea_parse_zda`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame` | `@struct_minmea_sentence_zda` | Целевая запись, принимающая время UTC, календарную дату и смещения местного часового пояса. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_parse_zda`](../geo.lm2#L3981):**

```lm2
geo\minmea\minmea_parse_zda(input_frame input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-619)

Источник: [minmea.h:251](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251) · [example.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L111)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_zda](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251)


<a id="method-capi_2c74ad8341cd0418"></a>
## `minmea_rescale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@const_struct_minmea_float` | Число с фиксированной точкой, представленное целым числителем и делителем масштаба. † |
| `new_scale` | `int_least32_t` | Новый делитель для представления того же числа с фиксированной точкой с усечением к нулю. † |

**Тип результата LMX:** `int_least32_t`.

```c
static inline int_least32_t minmea_rescale ( const struct minmea_float * f , int_least32_t new_scale )
```

Измените масштаб значения с фиксированной точкой на другой масштаб. Округляет в сторону нуля.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_rescale`](../geo.lm2#L3872):**

```lm2
geo\minmea\minmea_rescale(input_f input_new_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [minmea.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-266)

Источник: [minmea.h:263](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L263) · [minmea.h:266](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266) · [example.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L30)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_rescale](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266)


<a id="method-capi_22cb006ea8444816"></a>
## `minmea_scan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |
| `format` | `const_char_ptr` | Шаблон декодирования полей, выбирающий символы, числа, строки, поля даты и времени и необязательные поля. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
bool minmea_scan ( const char * sentence , const char * format , ... )
```

Scanf-подобный процессор для предложений NMEA. Поддерживает следующие format: c — одиночный символ (char *) d — направление, возвращается как 1/-1, default 0 (int *) f — дробный, возвращается как значение + масштаб (struct minmea_float *) i — десятичный, ноль по умолчанию (int *) s — string (char *) t - идентификатор и type говорящего (объединение minmea_type *) D - дата (struct minmea_date *) T - отметка времени (struct minmea_time *) _ - игнорировать это field; - следующие field являются необязательными. В случае успеха возвращается true. Подробности смотрите в исходном коде библиотеки.

**Нативный результат:** `bool`.

**Форма вызова `minmea_scan`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [minmea.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-88)

Источник: [minmea.h:224](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L224) · [minmea.h:238](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_scan](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)


<a id="method-capi_268fe564b358c56c"></a>
## `minmea_sentence`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `id` | `enum_minmea_sentence_id` | Перечисление вида предложения NMEA, для которого запрашивается текстовый идентификатор. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * minmea_sentence ( enum minmea_sentence_id id )
```

Получите идентификатор предложения в виде string.

**Нативный результат:** `const char *`.

**Форма вызова [`minmea_sentence`](../geo.lm2#L3821):**

```lm2
geo\minmea\minmea_sentence(input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-370)

Источник: [minmea.h:214](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L214) · [minmea.h:217](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_sentence](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)


<a id="method-capi_a933f08abb88d77f"></a>
## `minmea_sentence_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |
| `strict` | `native_bool` | Истина требует контрольную сумму; ложь допускает её отсутствие, сохраняя проверку присутствующей суммы. † |

**Тип результата LMX:** `enum_minmea_sentence_id`.

```c
enum minmea_sentence_id minmea_sentence_id ( const char * sentence , bool strict )
```

Определите идентификатор предложения.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_sentence_id`](../geo.lm2#L3847):**

```lm2
geo\minmea\minmea_sentence_id(input_sentence input_strict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-377)

Источник: [minmea.h:219](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L219) · [minmea.h:222](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222) · [example.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L21)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_sentence_id](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222)


<a id="method-capi_567659d9bef60a12"></a>
## `minmea_talker_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `talker` | `char_array_3_parameter` | Трёхбайтовый целевой буфер для двухсимвольного идентификатора отправителя и завершающего нуля. † |
| `sentence` | `const_char_ptr` | Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой. † |

**Тип результата LMX:** `native_bool`.

```c
bool minmea_talker_id ( char talker [ 3 ] , const char * sentence )
```

Определить идентификатор говорящего.

**Нативный результат:** `bool`.

**Форма вызова [`minmea_talker_id`](../geo.lm2#L3834):**

```lm2
geo\minmea\minmea_talker_id(input_talker input_sentence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minmea.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-339)

Источник: [minmea.h:209](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L209) · [minmea.h:212](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_talker_id](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)


<a id="method-capi_d7ad54cddeb8a504"></a>
## `minmea_tocoord`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@const_struct_minmea_float` | Широта либо долгота NMEA в градусах и минутах с фиксированной точкой для преобразования в десятичные градусы. † |

**Тип результата LMX:** `float`.

```c
static inline float minmea_tocoord ( const struct minmea_float * f )
```

Преобразуйте необработанную координату в значение DD.DDD...  с плавающей запятой. Возвращает NaN для значений "unknown".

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_tocoord`](../geo.lm2#L4022):**

```lm2
geo\minmea\minmea_tocoord(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [minmea.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-293)

Источник: [minmea.h:289](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L289) · [minmea.h:293](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293) · [example.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L34)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_tocoord](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293)


<a id="method-capi_5c12e8e371fabc52"></a>
## `minmea_tofloat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@const_struct_minmea_float` | Число с фиксированной точкой, представленное целым числителем и делителем масштаба. † |

**Тип результата LMX:** `float`.

```c
static inline float minmea_tofloat ( const struct minmea_float * f )
```

Преобразуйте значение с фиксированной точкой в значение с плавающей запятой. Возвращает NaN для значений "unknown".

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Текст NMEA в stdin; GPS-устройство не требуется.

**Форма вызова [`minmea_tofloat`](../geo.lm2#L4028):**

```lm2
geo\minmea\minmea_tofloat(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [minmea.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-282)

Источник: [minmea.h:278](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L278) · [minmea.h:282](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L36)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_tofloat](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282)
