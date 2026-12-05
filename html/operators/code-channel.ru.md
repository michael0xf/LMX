# Коды коррекции ошибок

Коды коррекции ошибок — библиотека libcorrect.

[Все группы операторов](../operators.ru.md)

Группа: `code\channel`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libcorrect | [Справка](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3) | [Каталог](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx) |

## Содержание

- [Кодирование](#purpose-encoding)
- [Декодирование и исправление ошибок](#purpose-decoding)
- [Параметры кода и рабочая память](#purpose-configuration)

<a id="purpose-encoding"></a>
## Кодирование

- [`code\channel\correct_convolutional_encode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L51) — Закодировать блок данных свёрточным кодом и записать результат в `encoded`.
- [`code\channel\correct_convolutional_encode_len`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L52) — Получить число выходных битов для сообщения длины `msg_len` байтов.
- [`code\channel\correct_convolutional_sse_encode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L57)
- [`code\channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L58)
- [`code\channel\correct_reed_solomon_encode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L63) — Дополнить блок проверочными данными Reed–Solomon; `msg_length` не должен превышать ёмкость блока, например `223` для кода `(255,223)`.
- [`code\channel\encode_rs_char`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L73)
- [`code\channel\parity`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L80)

<a id="example-capi_3a3fdd65c233230c"></a>
### Пример: `code\channel\parity`

Проверка нечётности числа единичных битов беззнакового значения 7.

```lmx
Examples:
    usage:
        unsigned: x 7
        return: int
        run:
            return: C99Direct_capi_3a3fdd65c233230c\invoke(x := x)
```

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx)

<a id="purpose-decoding"></a>
## Декодирование и исправление ошибок

- [`code\channel\correct_convolutional_create`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L47) — Выделить и инициализировать кодировщик-декодировщик свёрточного кода с заданными параметрами.
- [`code\channel\correct_convolutional_decode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L48) — Декодировать блок свёрточного кода с помощью контекста `conv`.
- [`code\channel\correct_convolutional_decode_soft`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L49) — Декодировать свёрточный код после модуляции и демодуляции в 8-битные символы с мягким решением.
- [`code\channel\correct_convolutional_destroy`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L50) — Освободить все ресурсы контекста свёрточного кода `conv`.
- [`code\channel\correct_convolutional_sse_create`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L53)
- [`code\channel\correct_convolutional_sse_decode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L54)
- [`code\channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L55)
- [`code\channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L56)
- [`code\channel\correct_reed_solomon_create`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L59) — Выделить и инициализировать кодировщик-декодировщик выбранного кода Reed–Solomon.
- [`code\channel\correct_reed_solomon_decode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L60) — Декодировать полезные данные блока Reed–Solomon, содержащего данные и проверочные байты.
- [`code\channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L61) — Декодировать полезные данные блока Reed–Solomon с учётом стираний.
- [`code\channel\correct_reed_solomon_destroy`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L62) — Освободить ресурсы контекста Reed–Solomon `rs`.
- [`code\channel\decode_rs_char`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L68)

<a id="purpose-configuration"></a>
## Параметры кода и рабочая память

- [`code\channel\chainback_viterbi27`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L43)
- [`code\channel\chainback_viterbi29`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L44)
- [`code\channel\chainback_viterbi39`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L45)
- [`code\channel\chainback_viterbi615`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L46)
- [`code\channel\create_viterbi27`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L64)
- [`code\channel\create_viterbi29`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L65)
- [`code\channel\create_viterbi39`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L66)
- [`code\channel\create_viterbi615`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L67)
- [`code\channel\delete_viterbi27`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L69)
- [`code\channel\delete_viterbi29`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L70)
- [`code\channel\delete_viterbi39`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L71)
- [`code\channel\delete_viterbi615`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L72)
- [`code\channel\free_rs_char`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L74)
- [`code\channel\init_rs_char`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L75)
- [`code\channel\init_viterbi27`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L76)
- [`code\channel\init_viterbi29`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L77)
- [`code\channel\init_viterbi39`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L78)
- [`code\channel\init_viterbi615`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L79)
- [`code\channel\update_viterbi27_blk`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L81)
- [`code\channel\update_viterbi29_blk`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L82)
- [`code\channel\update_viterbi39_blk`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L83)
- [`code\channel\update_viterbi615_blk`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L84)

[Все группы операторов](../operators.ru.md)
