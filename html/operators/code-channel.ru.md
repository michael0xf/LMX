# Коды коррекции ошибок

Коды коррекции ошибок — библиотека libcorrect.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\channel`.

Кодирование добавляет к данным избыточность, по которой декодер обнаруживает и исправляет ошибки передачи. Сначала выбирают параметры кода и создают рабочее состояние, затем кодируют или декодируют блоки; функции размера помогают заранее выделить выходной массив.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcorrect | [Справка](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L7) | Свёрточные коды, коды Рида — Соломона и вспомогательные операции совместимости. |

## Содержание

- [Кодирование](#purpose-encoding)
- [Декодирование и исправление ошибок](#purpose-decoding)
- [Параметры кода и рабочая память](#purpose-configuration)

<a id="purpose-encoding"></a>
## Кодирование

Кодировщик дополняет входные данные проверочными битами или байтами. Размер выхода получают до записи результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `conv`, `rs` | Подготовленный объект свёрточного кодера или Reed–Solomon. |
| `msg`, `msg_len`, `msg_length` | Входные байты и длина сообщения в байтах. |
| `encoded`, `parity` | `encoded` получает кодовый блок, `parity` — проверочные байты Reed–Solomon. `encode_len` свёрточного кодера возвращает биты; ёмкость `encoded` в байтах округляют вверх. |
| `x` | Слово для `parity`: результат 1 при нечётном числе единичных битов, иначе 0. |

- [`code\channel\correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L276)

  correct_convolutional_encode использует данный instance conv для кодирования блока данных и записи его в закодированный. Длина закодированного значения должна быть достаточно длинной, чтобы вместить результирующую закодированную длину, которую можно вычислить, вызвав correct_convolutional_encode_len. Однако эту длину сначала следует преобразовать в byte, поскольку эта function возвращает длину в bit.

  **Форма вызова [`correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L276):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_encode(input_conv input_msg input_msg_len input_encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encode.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-14)

  Источник: [encode.c:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/encode.c#L9) · [correct.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_128e6e0a854da17b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L73)

- [`code\channel\correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L310)

  correct_convolutional_encode_len возвращает количество *bit* в msg_len заданного размера в *byte*. Чтобы преобразовать полученную длину в byte, сохраните результат длины по модулю 8. Если оно не равно нулю, то длина в byte равна длине/8 + 1. . Если оно равно нулю, то длина равна просто длине/8.

  **Форма вызова [`correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L310):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_encode_len(input_conv input_msg_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encode.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-3)

  Источник: [correct.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L53) · [correct.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_7417b0b7eb49a01f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_encode_len](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)

- [`code\channel\correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L341)

  **Форма вызова [`correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L341):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_encode(input_conv input_msg input_msg_len input_encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [correct-sse.h:20](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_dac08bc78825b8dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)

- [`code\channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L369)

  **Форма вызова [`correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L369):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_encode_len(input_conv input_msg_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [correct-sse.h:18](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_35a518dcb32ca340).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_encode_len](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)

- [`code\channel\correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L429)

  correct_reed_solomon_encode использует instance rs для кодирования информации о четности в блок данных. msg_length не должен превышать размер payload для одного блока, например не более 223 для (255, 223) code. Более короткие блоки будут закодированы с виртуальным заполнением, где дополнение не создается.

  **Форма вызова [`correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L429):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_encode(input_rs input_msg input_msg_length input_encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encode.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fencode.c&lang=ru#line-3)

  Источник: [correct.h:203](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L203) · [correct.h:217](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_320400d09ffa620f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)

- [`code\channel\encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L118)

  **Форма вызова [`encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L118):**

  ```lm2
  code\channel\libcorrect\encode_rs_char(input_rs input_msg input_parity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-45)

  Источник: [fec_shim.h:12](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_8dc624226f7b146c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: encode_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)

- [`code\channel\parity`](../../docs/core_catalog/bindings/code.lm2#L553)

  Разное другое

  **Пример LMX:**

  ```lm2
  code\channel\libcorrect\parity(7)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 1. Пример не запускался (NOT_RUN).

  **Форма вызова [`parity`](../../docs/core_catalog/bindings/code.lm2#L553):**

  ```lm2
  code\channel\libcorrect\parity(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fec_shim.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-65)

  Источник: [fec_shim.h:64](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L64) · [fec_shim.h:65](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_3a3fdd65c233230c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: parity](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)

<a id="example-capi_3a3fdd65c233230c"></a>
### Пример: `code\channel\parity`

Проверка нечётности числа единичных битов беззнакового значения 7.

```lm2
Examples:
    usage:
        uint: x 7
        return: int
        run:
            return: code\channel\parity(x)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_channel_codes_libcorrect\Examples\usage\run()
```

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L42) · [Проверка LMX](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L54)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `7` | `1` |
| `3` | `0` |

<a id="purpose-decoding"></a>
## Декодирование и исправление ошибок

Декодер использует избыточность выбранного кода для восстановления полезных данных. Soft-вариант принимает информацию о достоверности символов, а erasures — известные места потерь.

| Аргументы | Назначение и применение |
| --- | --- |
| `conv`, `rs` | Состояние декодера с теми же параметрами, что использовались при кодировании. |
| `encoded`, `num_encoded_bits`, `encoded_length` | Входной кодовый блок. Свёрточная длина измеряется в битах и кратна inv_rate; Reed–Solomon `encoded_length` — байты. |
| `msg`, `block` | `msg` принимает декодированные байты. FEC `decode_rs_char` исправляет переданный `block` на месте. |
| `erasure_locations`, `erasure_length`, `num_erasures` | Позиции известных стираний и их число помогают Reed–Solomon восстановить блок. |

В soft-варианте `encoded` содержит оценки 0…255: 0 обозначает бит 0, 255 — бит 1, 128 — стирание. Декодеры `correct_*` возвращают число записанных байтов либо −1 при ошибке. Обёртка `decode_rs_char` в libcorrect возвращает `void` и записывает восстановленные данные в начало `block`. Целостность восстановленного сообщения проверяют отдельно.

- [`code\channel\correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L258)

  correct_convolutional_decode использует данный instance conv для декодирования блока, закодированного correct_convolutional_encode. Этот вызов может справиться с повреждением некоторых bit. Однако эта function не может обнаружить, если повреждено слишком много bit, и все равно запишет сообщение, даже если оно не будет восстановлено правильно. Пользователь должен выполнить контрольные суммы или CRC, чтобы гарантировать целостность декодированного сообщения.

  **Форма вызова [`correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L258):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_decode(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [decode.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-294)

  Источник: [decode.c:292](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/decode.c#L292) · [correct.h:76](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_993620d9b9309b06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L99)

- [`code\channel\correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L295)

  correct_convolutional_decode_soft использует данный instance conv для декодирования блока, закодированного correct_convolutional_encode, а затем модулированного/демодулированного в битовые символы 8. Эта function ожидает, что 1 сопоставлен с 255, а 0 — с 0. Стертый символ должен быть установлен на 128. Декодированное сообщение может содержать ошибки.

  **Форма вызова [`correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L295):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [decode.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-309)

  Источник: [correct.h:102](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L102) · [correct.h:123](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_0798ab870cb95668).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_decode_soft](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)

- [`code\channel\correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L326)

  **Форма вызова [`correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L326):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_decode(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [correct-sse.h:23](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_62ba1c366a2693ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)

- [`code\channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L357)

  **Форма вызова [`correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L357):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [correct-sse.h:26](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_6c101c1e93ca8fc8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_decode_soft](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)

- [`code\channel\correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L411)

  correct_reed_solomon_decode использует instance rs для декодирования payload из блока, содержащего byte payload и четности. Эта function может восстановиться, несмотря на повреждение некоторых byte.

  **Форма вызова [`correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L411):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_decode(input_rs input_encoded input_encoded_length input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [decode.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=ru#line-299)

  Источник: [correct.h:220](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L220) · [correct.h:235](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_bb61b7190aef74af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)

- [`code\channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L393)

  correct_reed_solomon_decode_with_erasures использует instance rs для декодирования payload из блока, содержащего byte payload и четности. Кроме того, пользователь может предоставить index byte, которые предположительно повреждены. Эта информация об удалении обычно предоставляется демодулирующим или приемным устройством. Эта function может восстанавливаться с некоторыми дополнительными ошибками помимо стираний.

  **Форма вызова [`correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L393):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(input_rs input_encoded input_encoded_length input_erasure_locations input_erasure_length input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [decode.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=ru#line-381)

  Источник: [correct.h:238](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L238) · [correct.h:265](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_4e1e5b57421ba93e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_decode_with_erasures](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)

- [`code\channel\decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L198)

  **Форма вызова [`decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L198):**

  ```lm2
  code\channel\libcorrect\decode_rs_char(input_rs input_block input_erasure_locations input_num_erasures)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-51)

  Источник: [fec_shim.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_5ca74bd1b5fba838).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: decode_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)

<a id="purpose-configuration"></a>
## Параметры кода и рабочая память

Контекст сохраняет параметры кодирования и рабочие массивы между блоками; создание и освобождение относятся к одному семейству.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `vit` | Состояние Viterbi для обновления, получения результата или освобождения. |
| `encoded_soft`, `n_encoded_groups` | Оценки кодовых битов 0…255; `n_encoded_groups` — число групп по 2, 2, 3 или 6 оценок для вариантов 27, 29, 39, 615. |
| `decoded`, `n_decoded_bits` | Выходные восстановленные байты и требуемое число декодированных битов. |
| `_mystery` | Параметр совместимости интерфейса `chainback`; эта обёртка его игнорирует, передавайте 0. |

- [`code\channel\chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L214)

  **Форма вызова [`chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L214):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi27(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179)

  Источник: [fec_shim.h:43](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_9c69bf27d8d6e854).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: chainback_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43)

- [`code\channel\chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L222)

  **Форма вызова [`chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L222):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi29(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203)

  Источник: [fec_shim.h:49](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_56e18e9879de279c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: chainback_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49)

- [`code\channel\chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L230)

  **Форма вызова [`chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L230):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi39(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227)

  Источник: [fec_shim.h:55](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_973feced513ef94f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: chainback_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55)

- [`code\channel\chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L238)

  **Форма вызова [`chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L238):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi615(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

  Источник: [fec_shim.h:61](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_33f36c148b5822b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: chainback_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61)

- [`code\channel\delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L496)

  **Форма вызова [`delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L496):**

  ```lm2
  code\channel\libcorrect\delete_viterbi27(input_vit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-166)

  Источник: [fec_shim.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_6f40a0da46ff3025).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: delete_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)

- [`code\channel\delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L501)

  **Форма вызова [`delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L501):**

  ```lm2
  code\channel\libcorrect\delete_viterbi29(input_vit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-190)

  Источник: [fec_shim.h:50](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_f0bd3dfb5c9cf168).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: delete_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)

- [`code\channel\delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L506)

  **Форма вызова [`delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L506):**

  ```lm2
  code\channel\libcorrect\delete_viterbi39(input_vit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-214)

  Источник: [fec_shim.h:56](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_ed6311cb1c6231d6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: delete_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)

- [`code\channel\delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L511)

  **Форма вызова [`delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L511):**

  ```lm2
  code\channel\libcorrect\delete_viterbi615(input_vit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-238)

  Источник: [fec_shim.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_825b0d1b5f0746b8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: delete_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)

- [`code\channel\update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L162)

  **Форма вызова [`update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L162):**

  ```lm2
  code\channel\libcorrect\update_viterbi27_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-173)

  Источник: [fec_shim.h:42](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_06465746ed8393b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: update_viterbi27_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)

- [`code\channel\update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L169)

  **Форма вызова [`update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L169):**

  ```lm2
  code\channel\libcorrect\update_viterbi29_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-197)

  Источник: [fec_shim.h:48](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_08298eab287c426a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: update_viterbi29_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)

- [`code\channel\update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L176)

  **Форма вызова [`update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L176):**

  ```lm2
  code\channel\libcorrect\update_viterbi39_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-221)

  Источник: [fec_shim.h:54](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_bfc2c1072983a795).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: update_viterbi39_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)

- [`code\channel\update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L183)

  **Форма вызова [`update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L183):**

  ```lm2
  code\channel\libcorrect\update_viterbi615_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-245)

  Источник: [fec_shim.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_6fa3f67d6947da85).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: update_viterbi615_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `inv_rate`, `rate`, `order`, `poly` | Параметры свёрточного кода: обратная скорость, `order` и массив полиномов. `poly` содержит `inv_rate` элементов; например, скорость 1/2 задаётся `inv_rate` = 2. |
| `primitive_polynomial`, `first_consecutive_root`, `generator_root_gap`, `root_gap`, `num_roots`, `number_roots` | Параметры Reed–Solomon согласуют между кодером и декодером. Число корней задаёт число проверочных байтов; типичный `first_consecutive_root`/`root_gap` равен 1. |
| `symbol_size`, `pad` | `init_rs_char` получает `symbol_size` = 8; `pad` сокращает блок с 255 до 255 − `pad` байтов. |
| `num_decoded_bits`, `vit`, `_mystery` | `create_viterbi` получает ёмкость декодируемого сообщения в битах. `init_viterbi` сбрасывает состояние `vit`; `_mystery` — совместимый параметр интерфейса, его передают как 0. |

- [`code\channel\create_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L66)

  Сверточные method

  **Форма вызова [`create_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L66):**

  ```lm2
  code\channel\libcorrect\create_viterbi27(input_num_decoded_bits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-162)

  Источник: [fec_shim.c:161](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L161) · [fec_shim.h:39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_054767d4a3f7c150).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: create_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L40)

- [`code\channel\create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L72)

  Курс 1/2, k = 9

  **Форма вызова [`create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L72):**

  ```lm2
  code\channel\libcorrect\create_viterbi29(input_num_decoded_bits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-186)

  Источник: [fec_shim.c:185](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L185) · [fec_shim.h:46](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_5c6d0b1cc6364c3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: create_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)

- [`code\channel\create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L78)

  Курс 1/3, k = 9

  **Форма вызова [`create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L78):**

  ```lm2
  code\channel\libcorrect\create_viterbi39(input_num_decoded_bits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-210)

  Источник: [fec_shim.c:209](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L209) · [fec_shim.h:52](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_90329349fc535a03).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: create_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)

- [`code\channel\create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L84)

  Курс 1/6, k = 15

  **Форма вызова [`create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L84):**

  ```lm2
  code\channel\libcorrect\create_viterbi615(input_num_decoded_bits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-234)

  Источник: [fec_shim.c:233](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L233) · [fec_shim.h:58](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_5919f728de22d7df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: create_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)

- [`code\channel\init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L105)

  Рид-Соломон

  **Форма вызова [`init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L105):**

  ```lm2
  code\channel\libcorrect\init_rs_char(input_symbol_size input_primitive_polynomial input_first_consecutive_root input_root_gap input_number_roots input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-16)

  Источник: [fec_shim.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L8) · [fec_shim.h:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_2368c531b6f44f28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)

- [`code\channel\init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L130)

  **Форма вызова [`init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L130):**

  ```lm2
  code\channel\libcorrect\init_viterbi27(input_vit input__mystery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  Источник: [fec_shim.h:41](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_e62b8c064b548fa2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41)

- [`code\channel\init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L136)

  **Форма вызова [`init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L136):**

  ```lm2
  code\channel\libcorrect\init_viterbi29(input_vit input__mystery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192)

  Источник: [fec_shim.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_0923d6291774812a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47)

- [`code\channel\init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L142)

  **Форма вызова [`init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L142):**

  ```lm2
  code\channel\libcorrect\init_viterbi39(input_vit input__mystery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216)

  Источник: [fec_shim.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_8b8212a2a0056eef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53)

- [`code\channel\init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L148)

  **Форма вызова [`init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L148):**

  ```lm2
  code\channel\libcorrect\init_viterbi615(input_vit input__mystery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240)

  Источник: [fec_shim.h:59](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_2ea9799492b5ed67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59)

- [`code\channel\correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L446)

  correct_convolutional_create выделяет и инициализирует кодер/декодер для сверточного кода с заданными parameter. Эта function ожидает, что поли будет содержать элементы inv_rate. Например, чтобы создать конв. instance кода со скоростью 1/2, order 7 и полиномами 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

  **Форма вызова [`correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L446):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_create(input_inv_rate input_order input_poly)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [convolutional.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=ru#line-34)

  Источник: [correct.h:36](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L36) · [correct.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_474805c5f9d651f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)

- [`code\channel\correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L461)

  SSE версии сверточного кодера/декодера libcorrect. Эти instance не следует использовать с function, отличными от sse, а instance, отличные от sse, не следует использовать с function sse.

  **Форма вызова [`correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L461):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_create(input_rate input_order input_poly)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [correct-sse.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L8) · [correct-sse.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_3679d2f31b1c9741).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)

- [`code\channel\correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L479)

  correct_reed_solomon_create выделяет и инициализирует кодер/декодер для данного кода коррекции ошибок Рида-Соломона. Размер блока должен составлять 255 byte с 8-битовыми символами.

  **Форма вызова [`correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L479):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_create(input_primitive_polynomial input_first_consecutive_root input_generator_root_gap input_num_roots)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [reed-solomon.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=ru#line-14)

  Источник: [correct.h:183](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L183) · [correct.h:198](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_97379cf98839f8c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conv` или `rs` — объект, созданный соответствующей create/init-функцией. Destroy/free освобождает его; дальнейшие обращения используют новый объект.

- [`code\channel\free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L488)

  **Форма вызова [`free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L488):**

  ```lm2
  code\channel\libcorrect\free_rs_char(input_rs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fec_shim.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-37)

  Источник: [fec_shim.h:11](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_79473fa948ada8b0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: free_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)

- [`code\channel\correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L522)

  correct_convolutional_destroy освобождает все ресурсы, связанные с конв. Этот pointer не следует использовать для дальнейших вызовов после вызова уничтожения.

  **Форма вызова [`correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L522):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_destroy(input_conv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [convolutional.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=ru#line-56)

  Источник: [correct.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L47) · [correct.h:51](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_b1249244e2976ccc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)

- [`code\channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L531)

  **Форма вызова [`correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L531):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_destroy(input_conv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [correct-sse.h:16](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_055b0252dade3088).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)

- [`code\channel\correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L542)

  correct_reed_solomon_destroy освобождает ресурсы, связанные с rs. Этот pointer не следует использовать ни для каких function после этого вызова.

  **Форма вызова [`correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L542):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_destroy(input_rs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [reed-solomon.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=ru#line-37)

  Источник: [correct.h:270](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L270) · [correct.h:274](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_b72530ca8e8be5f3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)

[Все группы операторов](../operators.ru.md)
