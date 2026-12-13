# Коды коррекции ошибок

Коды коррекции ошибок — библиотека libcorrect.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\channel`.

Кодирование добавляет к данным избыточность, по которой декодер обнаруживает и исправляет ошибки передачи. Сначала выбирают параметры кода и создают рабочее состояние, затем кодируют или декодируют блоки; функции размера помогают заранее выделить выходной массив.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcorrect | [Справка](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L7) | Свёрточные коды, коды Рида — Соломона и вспомогательные операции совместимости. |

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

- [`code\channel\correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L291)

  correct_convolutional_encode использует данный instance conv для кодирования блока данных и записи его в закодированный. Длина закодированного значения должна быть достаточно длинной, чтобы вместить результирующую закодированную длину, которую можно вычислить, вызвав correct_convolutional_encode_len. Однако эту длину сначала следует преобразовать в byte, поскольку эта function возвращает длину в bit.

  **Форма вызова [`correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L291):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_encode(input_conv input_msg input_msg_len input_encoded)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает количество bit, записанных в закодированные. Если это число не кратно 8, то оно занимает дополнительный byte.

  сдвиг старшего bit каждый раз, один byte за раз регистр сдвига занимает последний bit справа, сдвигает влево поли записывается в том же порядке, просто & сообщение mask с поли

  предположим, что закодированная длина достаточно велика?

  </details>

  **Реализация C:** [encode.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-14)

  Источник: [encode.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-9) · [correct.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-62) · [Адаптер LMX: code.lm2:276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-276)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_128e6e0a854da17b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:73 (libcorrect: correct_convolutional_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-73) · [Адаптер LMX: code.lm2:276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-276)

- [`code\channel\correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L329)

  correct_convolutional_encode_len возвращает количество *bit* в msg_len заданного размера в *byte*. Чтобы преобразовать полученную длину в byte, сохраните результат длины по модулю 8. Если оно не равно нулю, то длина в byte равна длине/8 + 1. . Если оно равно нулю, то длина равна просто длине/8.

  **Форма вызова [`correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L329):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_encode_len(input_conv input_msg_len)
  ```

  <a id="worked-capi_7417b0b7eb49a01f"></a>
  **Пример на LMX · `correct_convolutional_encode_len`**

  Сравним результат `correct_convolutional_encode_len` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := code\channel\libcorrect\correct_convolutional_encode_len(conv msg_len)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [encode.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-3)

  Источник: [correct.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-53) · [Адаптер LMX: code.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-318) · [correct.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-60) · [Адаптер LMX: code.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-318)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_7417b0b7eb49a01f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:60 (libcorrect: correct_convolutional_encode_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-60) · [Адаптер LMX: code.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-318)

- [`code\channel\correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L363)

  **Форма вызова [`correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L363):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_encode(input_conv input_msg input_msg_len input_encoded)
  ```

  Источник: [correct-sse.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-20) · [Адаптер LMX: code.lm2:351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-351)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_dac08bc78825b8dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:20 (libcorrect: correct_convolutional_sse_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-20) · [Адаптер LMX: code.lm2:351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-351)

- [`code\channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L395)

  **Форма вызова [`correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L395):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_encode_len(input_conv input_msg_len)
  ```

  Источник: [correct-sse.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-18) · [Адаптер LMX: code.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_35a518dcb32ca340).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:18 (libcorrect: correct_convolutional_sse_encode_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-18) · [Адаптер LMX: code.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-387)

- [`code\channel\correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L458)

  correct_reed_solomon_encode использует instance rs для кодирования информации о четности в блок данных. msg_length не должен превышать размер payload для одного блока, например не более 223 для (255, 223) code. Более короткие блоки будут закодированы с виртуальным заполнением, где дополнение не создается.

  **Форма вызова [`correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L458):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_encode(input_rs input_msg input_msg_length input_encoded)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  закодированная длина должна быть не менее msg_length + длина четности в byte

  Допустимо, чтобы сообщение и закодировано были одним и тем же pointer. В этом случае byte четности будут записаны после окончания byte сообщения.

  Эта function возвращает количество записанных в закодированные byte.

  </details>

  **Реализация C:** [encode.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fencode.c&lang=ru#line-3)

  Источник: [correct.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-203) · [Адаптер LMX: code.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-443) · [correct.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-217) · [Адаптер LMX: code.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-443)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_320400d09ffa620f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:217 (libcorrect: correct_reed_solomon_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-217) · [Адаптер LMX: code.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-443)

- [`code\channel\encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L119)

  **Форма вызова [`encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L119):**

  ```lm2
  code\channel\libcorrect\encode_rs_char(input_rs input_msg input_parity)
  ```

  **Реализация C:** [fec_shim.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-45)

  Источник: [fec_shim.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-12) · [Адаптер LMX: code.lm2:110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-110)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_8dc624226f7b146c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:12 (libcorrect: encode_rs_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-12) · [Адаптер LMX: code.lm2:110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-110)

- [`code\channel\parity`](../../docs/core_catalog/bindings/code.lm2#L588)

  Разное другое

  **Пример LMX:**

  ```lm2
  code\channel\libcorrect\parity(7)
  ```

  Ожидаемый результат — `1`.

  **Форма вызова [`parity`](../../docs/core_catalog/bindings/code.lm2#L588):**

  ```lm2
  code\channel\libcorrect\parity(input_x)
  ```

  **Реализация в заголовке:** [fec_shim.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-65) · [Адаптер LMX: code.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-582)

  Источник: [fec_shim.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-64) · [Адаптер LMX: code.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-582) · [fec_shim.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-65) · [Адаптер LMX: code.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-582)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_3a3fdd65c233230c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:65 (libcorrect: parity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-65) · [Адаптер LMX: code.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-582)

<a id="example-capi_3a3fdd65c233230c"></a>
### Пример на LMX · `parity`

У числа 7 двоичная запись `111`. Узнаем, нечётно ли количество единиц.

```lm2
OddBitCount:
    return: int
    run:
        uint: word := 7
        return: code\channel\libcorrect\parity(word)
```

Три единицы дают результат 1. Для числа 3 с двумя единицами результат равен 0.

[`parity`](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_3a3fdd65c233230c) · [Исходные данные](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L54)

**Практические примеры**

- [Восстановить сообщение с двумя повреждёнными байтами](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#scenario-more_systems_reed_solomon_repair)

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

- [`code\channel\correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L272)

  correct_convolutional_decode использует данный instance conv для декодирования блока, закодированного correct_convolutional_encode. Этот вызов может справиться с повреждением некоторых bit. Однако эта function не может обнаружить, если повреждено слишком много bit, и все равно запишет сообщение, даже если оно не будет восстановлено правильно. Пользователь должен выполнить контрольные суммы или CRC, чтобы гарантировать целостность декодированного сообщения.

  **Форма вызова [`correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L272):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_decode(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  num_encoded_bits должен содержать длину, закодированную в *bit*.
  Это значение не обязательно должно быть кратным 8. Однако оно должно быть кратно inv_rate, использованному для создания instance conv.

  Эта function записывает результат в файл msg, который должен быть достаточно большим, чтобы вместить декодированное сообщение. Хороший консервативный размер для этого buffer — это количество закодированных bit, умноженное на скорость кода, например для кода тарифа 1/2  разделите на 2. Затем это значение следует преобразовать в byte, чтобы найти правильную длину сообщения.

  Эта function возвращает количество byte, записанных в msg. В случае неудачи возвращается -1.

  выполнить декодирование Витерби с помощью жесткого декодера

  </details>

  **Реализация C:** [decode.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-294)

  Источник: [decode.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-292) · [correct.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-76) · [Адаптер LMX: code.lm2:255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_993620d9b9309b06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:99 (libcorrect: correct_convolutional_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-99) · [Адаптер LMX: code.lm2:255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-255)

- [`code\channel\correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L313)

  correct_convolutional_decode_soft использует данный instance conv для декодирования блока, закодированного correct_convolutional_encode, а затем модулированного/демодулированного в битовые символы 8. Эта function ожидает, что 1 сопоставлен с 255, а 0 — с 0. Стертый символ должен быть установлен на 128. Декодированное сообщение может содержать ошибки.

  **Форма вызова [`correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L313):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  num_encoded_bits должен содержать длину, закодированную в *bit*.
  Это значение не обязательно должно быть кратным 8. Однако оно должно быть кратно inv_rate, использованному для создания instance conv.

  Эта function записывает результат в файл msg, который должен быть достаточно большим, чтобы вместить декодированное сообщение. Хороший консервативный размер для этого buffer — это количество закодированных bit, умноженное на скорость кода, например для кода тарифа 1/2  разделите на 2. Затем это значение следует преобразовать в byte, чтобы найти правильную длину сообщения.

  Эта function возвращает количество byte, записанных в msg. В случае неудачи возвращается -1.

  </details>

  **Реализация C:** [decode.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-309)

  Источник: [correct.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-102) · [Адаптер LMX: code.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-296) · [correct.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-123) · [Адаптер LMX: code.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-296)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_0798ab870cb95668).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:123 (libcorrect: correct_convolutional_decode_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-123) · [Адаптер LMX: code.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-296)

- [`code\channel\correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L347)

  **Форма вызова [`correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L347):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_decode(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Источник: [correct-sse.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-23) · [Адаптер LMX: code.lm2:334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_62ba1c366a2693ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:23 (libcorrect: correct_convolutional_sse_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-23) · [Адаптер LMX: code.lm2:334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-334)

- [`code\channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L382)

  **Форма вызова [`correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L382):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Источник: [correct-sse.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-26) · [Адаптер LMX: code.lm2:368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-368)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_6c101c1e93ca8fc8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:26 (libcorrect: correct_convolutional_sse_decode_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-26) · [Адаптер LMX: code.lm2:368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-368)

- [`code\channel\correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L439)

  correct_reed_solomon_decode использует instance rs для декодирования payload из блока, содержащего byte payload и четности. Эта function может восстановиться, несмотря на повреждение некоторых byte.

  **Форма вызова [`correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L439):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_decode(input_rs input_encoded input_encoded_length input_msg)
  ```

  <a id="worked-capi_bb61b7190aef74af"></a>
  **Пример на LMX · `correct_reed_solomon_decode`**

  Соберём входные данные для `correct_reed_solomon_decode` в одном описании метода.

  ```lm2
  ReadCorrectReedSolomonDecode:
      @code\channel\libcorrect\correct_reed_solomon: rs
      const: @uint8_t: encoded
      size_t: encoded_length
      @uint8_t: msg
      return: native_ssize_t
      run:
          return: code\channel\libcorrect\correct_reed_solomon_decode(rs encoded encoded_length msg)
  ```

  При вызове `run` получим значение типа `native_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В большинстве случаев, если блок слишком поврежден, эта function вернет -1 и не выполнит декодирование. Возможно, но маловероятно, что payload, записанные в msg, будут содержать ошибки, когда эта function возвращает положительное значение.

  msg должно быть достаточно длинным, чтобы содержать декодированную payload для этого закодированного блока.

  Эта function возвращает положительное количество byte, записанных в msg, если оно декодировано, или -1, если произошла ошибка.

  </details>

  **Реализация C:** [decode.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=ru#line-299)

  Источник: [correct.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-220) · [Адаптер LMX: code.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-425) · [correct.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-235) · [Адаптер LMX: code.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-425)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_bb61b7190aef74af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:235 (libcorrect: correct_reed_solomon_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-235) · [Адаптер LMX: code.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-425)

- [`code\channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L420)

  correct_reed_solomon_decode_with_erasures использует instance rs для декодирования payload из блока, содержащего byte payload и четности. Кроме того, пользователь может предоставить index byte, которые предположительно повреждены. Эта информация об удалении обычно предоставляется демодулирующим или приемным устройством. Эта function может восстанавливаться с некоторыми дополнительными ошибками помимо стираний.

  **Форма вызова [`correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L420):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(input_rs input_encoded input_encoded_length input_erasure_locations input_erasure_length input_msg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для успешного декодирования количество (num_erasures + 2*num_errors)  должно быть меньше num_roots.

  erasure_locations ) должно содержать элементы erasure_length.
  erasure_length не должен превышать количество byte четности, закодированных в этом блоке.

  В большинстве случаев, если блок слишком поврежден, эта function вернет -1 и не выполнит декодирование. Возможно, но маловероятно, что payload, записанные в msg, будут содержать ошибки, когда эта function возвращает положительное значение.

  msg должно быть достаточно длинным, чтобы содержать декодированную payload для этого закодированного блока.

  Эта function возвращает положительное количество byte, записанных в msg, если оно декодировалось, или -1, если произошла ошибка.

  </details>

  **Реализация C:** [decode.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=ru#line-381)

  Источник: [correct.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-238) · [Адаптер LMX: code.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-400) · [correct.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-265) · [Адаптер LMX: code.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-400)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_4e1e5b57421ba93e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:265 (libcorrect: correct_reed_solomon_decode_with_erasures)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-265) · [Адаптер LMX: code.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-400)

- [`code\channel\decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L206)

  **Форма вызова [`decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L206):**

  ```lm2
  code\channel\libcorrect\decode_rs_char(input_rs input_block input_erasure_locations input_num_erasures)
  ```

  **Реализация C:** [fec_shim.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-51)

  Источник: [fec_shim.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-13) · [Адаптер LMX: code.lm2:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_5ca74bd1b5fba838).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:13 (libcorrect: decode_rs_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-13) · [Адаптер LMX: code.lm2:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-193)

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

- [`code\channel\chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L223)

  **Форма вызова [`chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L223):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi27(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  **Реализация C:** [fec_shim.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179)

  Источник: [fec_shim.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-43) · [Адаптер LMX: code.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_9c69bf27d8d6e854).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:43 (libcorrect: chainback_viterbi27)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-43) · [Адаптер LMX: code.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211)

- [`code\channel\chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L232)

  **Форма вызова [`chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L232):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi29(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  **Реализация C:** [fec_shim.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203)

  Источник: [fec_shim.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-49) · [Адаптер LMX: code.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_56e18e9879de279c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:49 (libcorrect: chainback_viterbi29)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-49) · [Адаптер LMX: code.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211)

- [`code\channel\chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L241)

  **Форма вызова [`chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L241):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi39(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  **Реализация C:** [fec_shim.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227)

  Источник: [fec_shim.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-55) · [Адаптер LMX: code.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_973feced513ef94f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:55 (libcorrect: chainback_viterbi39)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-55) · [Адаптер LMX: code.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211)

- [`code\channel\chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L250)

  **Форма вызова [`chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L250):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi615(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  **Реализация C:** [fec_shim.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

  Источник: [fec_shim.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-61) · [Адаптер LMX: code.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_33f36c148b5822b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:61 (libcorrect: chainback_viterbi615)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-61) · [Адаптер LMX: code.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211)

- [`code\channel\delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L528)

  **Форма вызова [`delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L528):**

  ```lm2
  code\channel\libcorrect\delete_viterbi27(input_vit)
  ```

  <a id="worked-capi_6f40a0da46ff3025"></a>
  **Пример на LMX · `delete_viterbi27`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      code\channel\libcorrect\delete_viterbi27(vit)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `delete_viterbi27`.

  **Реализация C:** [fec_shim.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-166)

  Источник: [fec_shim.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-44) · [Адаптер LMX: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_6f40a0da46ff3025).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:44 (libcorrect: delete_viterbi27)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-44) · [Адаптер LMX: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

- [`code\channel\delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L533)

  **Форма вызова [`delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L533):**

  ```lm2
  code\channel\libcorrect\delete_viterbi29(input_vit)
  ```

  **Реализация C:** [fec_shim.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-190)

  Источник: [fec_shim.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-50) · [Адаптер LMX: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_f0bd3dfb5c9cf168).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:50 (libcorrect: delete_viterbi29)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-50) · [Адаптер LMX: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

- [`code\channel\delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L538)

  **Форма вызова [`delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L538):**

  ```lm2
  code\channel\libcorrect\delete_viterbi39(input_vit)
  ```

  **Реализация C:** [fec_shim.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-214)

  Источник: [fec_shim.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-56) · [Адаптер LMX: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_ed6311cb1c6231d6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:56 (libcorrect: delete_viterbi39)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-56) · [Адаптер LMX: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

- [`code\channel\delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L543)

  **Форма вызова [`delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L543):**

  ```lm2
  code\channel\libcorrect\delete_viterbi615(input_vit)
  ```

  **Реализация C:** [fec_shim.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-238)

  Источник: [fec_shim.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-62) · [Адаптер LMX: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_825b0d1b5f0746b8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:62 (libcorrect: delete_viterbi615)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-62) · [Адаптер LMX: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

- [`code\channel\update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L164)

  **Форма вызова [`update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L164):**

  ```lm2
  code\channel\libcorrect\update_viterbi27_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  **Реализация C:** [fec_shim.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-173)

  Источник: [fec_shim.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-42) · [Адаптер LMX: code.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_06465746ed8393b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:42 (libcorrect: update_viterbi27_blk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-42) · [Адаптер LMX: code.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

- [`code\channel\update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L172)

  **Форма вызова [`update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L172):**

  ```lm2
  code\channel\libcorrect\update_viterbi29_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  **Реализация C:** [fec_shim.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-197)

  Источник: [fec_shim.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-48) · [Адаптер LMX: code.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_08298eab287c426a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:48 (libcorrect: update_viterbi29_blk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-48) · [Адаптер LMX: code.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

- [`code\channel\update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L180)

  **Форма вызова [`update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L180):**

  ```lm2
  code\channel\libcorrect\update_viterbi39_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  **Реализация C:** [fec_shim.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-221)

  Источник: [fec_shim.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-54) · [Адаптер LMX: code.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_bfc2c1072983a795).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:54 (libcorrect: update_viterbi39_blk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-54) · [Адаптер LMX: code.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

- [`code\channel\update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L188)

  **Форма вызова [`update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L188):**

  ```lm2
  code\channel\libcorrect\update_viterbi615_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  **Реализация C:** [fec_shim.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-245)

  Источник: [fec_shim.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-60) · [Адаптер LMX: code.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_6fa3f67d6947da85).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:60 (libcorrect: update_viterbi615_blk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-60) · [Адаптер LMX: code.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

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

  <a id="worked-capi_054767d4a3f7c150"></a>
  **Пример на LMX · `create_viterbi27`**

  Сохраним адрес, возвращённый `create_viterbi27`, и проверим его перед обращением к данным.

  ```lm2
  @: address := code\channel\libcorrect\create_viterbi27(num_decoded_bits)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Курс 1/2, k = 7

  </details>

  **Реализация C:** [fec_shim.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-162)

  Источник: [fec_shim.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-161) · [fec_shim.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-39) · [Адаптер LMX: code.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_054767d4a3f7c150).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:40 (libcorrect: create_viterbi27)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-40) · [Адаптер LMX: code.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

- [`code\channel\create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L72)

  Курс 1/2, k = 9

  **Форма вызова [`create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L72):**

  ```lm2
  code\channel\libcorrect\create_viterbi29(input_num_decoded_bits)
  ```

  **Реализация C:** [fec_shim.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-186)

  Источник: [fec_shim.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-185) · [fec_shim.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-46) · [Адаптер LMX: code.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_5c6d0b1cc6364c3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:46 (libcorrect: create_viterbi29)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-46) · [Адаптер LMX: code.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

- [`code\channel\create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L78)

  Курс 1/3, k = 9

  **Форма вызова [`create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L78):**

  ```lm2
  code\channel\libcorrect\create_viterbi39(input_num_decoded_bits)
  ```

  **Реализация C:** [fec_shim.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-210)

  Источник: [fec_shim.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-209) · [fec_shim.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-52) · [Адаптер LMX: code.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_90329349fc535a03).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:52 (libcorrect: create_viterbi39)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-52) · [Адаптер LMX: code.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

- [`code\channel\create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L84)

  Курс 1/6, k = 15

  **Форма вызова [`create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L84):**

  ```lm2
  code\channel\libcorrect\create_viterbi615(input_num_decoded_bits)
  ```

  **Реализация C:** [fec_shim.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-234)

  Источник: [fec_shim.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-233) · [fec_shim.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-58) · [Адаптер LMX: code.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_5919f728de22d7df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:58 (libcorrect: create_viterbi615)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-58) · [Адаптер LMX: code.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

- [`code\channel\init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L105)

  Рид-Соломон

  **Форма вызова [`init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L105):**

  ```lm2
  code\channel\libcorrect\init_rs_char(input_symbol_size input_primitive_polynomial input_first_consecutive_root input_root_gap input_number_roots input_pad)
  ```

  **Реализация C:** [fec_shim.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-16)

  Источник: [fec_shim.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-8) · [Адаптер LMX: code.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-89) · [fec_shim.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-9) · [Адаптер LMX: code.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_2368c531b6f44f28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:9 (libcorrect: init_rs_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-9) · [Адаптер LMX: code.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-89)

- [`code\channel\init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L131)

  **Форма вызова [`init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L131):**

  ```lm2
  code\channel\libcorrect\init_viterbi27(input_vit input__mystery)
  ```

  **Реализация C:** [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  Источник: [fec_shim.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-41) · [Адаптер LMX: code.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_e62b8c064b548fa2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:41 (libcorrect: init_viterbi27)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-41) · [Адаптер LMX: code.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124)

- [`code\channel\init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L137)

  **Форма вызова [`init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L137):**

  ```lm2
  code\channel\libcorrect\init_viterbi29(input_vit input__mystery)
  ```

  **Реализация C:** [fec_shim.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192)

  Источник: [fec_shim.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-47) · [Адаптер LMX: code.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_0923d6291774812a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:47 (libcorrect: init_viterbi29)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-47) · [Адаптер LMX: code.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124)

- [`code\channel\init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L143)

  **Форма вызова [`init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L143):**

  ```lm2
  code\channel\libcorrect\init_viterbi39(input_vit input__mystery)
  ```

  **Реализация C:** [fec_shim.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216)

  Источник: [fec_shim.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-53) · [Адаптер LMX: code.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_8b8212a2a0056eef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:53 (libcorrect: init_viterbi39)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-53) · [Адаптер LMX: code.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124)

- [`code\channel\init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L149)

  **Форма вызова [`init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L149):**

  ```lm2
  code\channel\libcorrect\init_viterbi615(input_vit input__mystery)
  ```

  **Реализация C:** [fec_shim.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240)

  Источник: [fec_shim.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-59) · [Адаптер LMX: code.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_2ea9799492b5ed67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:59 (libcorrect: init_viterbi615)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-59) · [Адаптер LMX: code.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124)

- [`code\channel\correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L476)

  correct_convolutional_create выделяет и инициализирует кодер/декодер для сверточного кода с заданными parameter. Эта function ожидает, что поли будет содержать элементы inv_rate. Например, чтобы создать конв. instance кода со скоростью 1/2, order 7 и полиномами 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

  **Форма вызова [`correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L476):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_create(input_inv_rate input_order input_poly)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если этот вызов успешен, он возвращает pointer, отличный от NULL.

  </details>

  **Реализация C:** [convolutional.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=ru#line-34)

  Источник: [correct.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-36) · [Адаптер LMX: code.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-463) · [correct.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-44) · [Адаптер LMX: code.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-463)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_474805c5f9d651f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:44 (libcorrect: correct_convolutional_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-44) · [Адаптер LMX: code.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-463)

- [`code\channel\correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L492)

  SSE версии сверточного кодера/декодера libcorrect. Эти instance не следует использовать с function, отличными от sse, а instance, отличные от sse, не следует использовать с function sse.

  **Форма вызова [`correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L492):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_create(input_rate input_order input_poly)
  ```

  Источник: [correct-sse.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-8) · [Адаптер LMX: code.lm2:480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-480) · [correct-sse.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-13) · [Адаптер LMX: code.lm2:480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-480)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_3679d2f31b1c9741).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:13 (libcorrect: correct_convolutional_sse_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-13) · [Адаптер LMX: code.lm2:480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-480)

- [`code\channel\correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L510)

  correct_reed_solomon_create выделяет и инициализирует кодер/декодер для данного кода коррекции ошибок Рида-Соломона. Размер блока должен составлять 255 byte с 8-битовыми символами.

  **Форма вызова [`correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L510):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_create(input_primitive_polynomial input_first_consecutive_root input_generator_root_gap input_num_roots)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот блок может восстанавливать поврежденные byte. Он может обрабатывать до num_roots/2 byte, поврежденных, и при этом восстанавливать закодированную payload. Однако использование большего количества num_roots добавляет больше накладных расходов на четность и существенно увеличивает время вычислений для декодирования.

  primitive_polynomial должно быть одним из заданных значений в этом файле. Разумные значения для first_consecutive_root и generator_root_gap — 1 и 1. Не все комбинации значений создают действительные коды.

  </details>

  **Реализация C:** [reed-solomon.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=ru#line-14)

  Источник: [correct.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-183) · [Адаптер LMX: code.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-497) · [correct.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-198) · [Адаптер LMX: code.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-497)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_97379cf98839f8c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:198 (libcorrect: correct_reed_solomon_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-198) · [Адаптер LMX: code.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-497)

  <a id="scenario-more_systems_reed_solomon_repair"></a>
  **Восстановить сообщение с двумя повреждёнными байтами**

  Добавим к 247 байтам сообщения восемь проверочных байтов Рида—Соломона. Такой код способен исправить до четырёх неизвестных повреждений байтов в блоке.

  ```lm3
  include: "../bindings/code.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/channel_codes_libcorrect.lm2"

  MoreSystemsReedSolomonRepair:
      return: int
      run:
          [247]uchar: message
          int: i := 0
          while: i < 247
              message[i] := i
              i += 1
          [255]uchar: encoded
          [247]uchar: restored
          @code\channel\libcorrect\correct_reed_solomon: codec := code\channel\libcorrect\correct_reed_solomon_create(CorrectNative\correct_rs_primitive_polynomial_8_4_3_2_0() 1 1 8)
          Standard\assert(codec != 0)
          Standard\assert(code\channel\libcorrect\correct_reed_solomon_encode(codec @message[0] 247 @encoded[0]) = 255)
          encoded[1] := encoded[1] ^ 0x55
          encoded[249] := encoded[249] ^ 0xa3
          Standard\assert(code\channel\libcorrect\correct_reed_solomon_decode(codec @encoded[0] 255 @restored[0]) = 247)
          Standard\assert(Standard\memcmp(@message[0] @restored[0] 247) = 0)
          code\channel\libcorrect\correct_reed_solomon_destroy(codec)
          Standard\puts("Reed-Solomon: 2 corrupted bytes repaired")
          return: 0
  ```

  Испортим два байта закодированного блока. Декодирование вернёт исходные 247 байтов сообщения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_reed_solomon_repair.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_reed_solomon_repair.lm3&lang=ru&ref=main#line-1)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conv` или `rs` — объект, созданный соответствующей create/init-функцией. Destroy/free освобождает его; дальнейшие обращения используют новый объект.

- [`code\channel\free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L520)

  **Форма вызова [`free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L520):**

  ```lm2
  code\channel\libcorrect\free_rs_char(input_rs)
  ```

  **Реализация C:** [fec_shim.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-37)

  Источник: [fec_shim.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-11) · [Адаптер LMX: code.lm2:515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-515)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_79473fa948ada8b0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:11 (libcorrect: free_rs_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-11) · [Адаптер LMX: code.lm2:515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-515)

- [`code\channel\correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L555)

  correct_convolutional_destroy освобождает все ресурсы, связанные с конв. Этот pointer не следует использовать для дальнейших вызовов после вызова уничтожения.

  **Форма вызова [`correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L555):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_destroy(input_conv)
  ```

  **Реализация C:** [convolutional.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=ru#line-56)

  Источник: [correct.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-47) · [Адаптер LMX: code.lm2:548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-548) · [correct.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-51) · [Адаптер LMX: code.lm2:548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_b1249244e2976ccc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:51 (libcorrect: correct_convolutional_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-51) · [Адаптер LMX: code.lm2:548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-548)

- [`code\channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L565)

  **Форма вызова [`correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L565):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_destroy(input_conv)
  ```

  Источник: [correct-sse.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-16) · [Адаптер LMX: code.lm2:560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-560)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_055b0252dade3088).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:16 (libcorrect: correct_convolutional_sse_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-16) · [Адаптер LMX: code.lm2:560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-560)

- [`code\channel\correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L577)

  correct_reed_solomon_destroy освобождает ресурсы, связанные с rs. Этот pointer не следует использовать ни для каких function после этого вызова.

  **Форма вызова [`correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L577):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_destroy(input_rs)
  ```

  <a id="worked-capi_b72530ca8e8be5f3"></a>
  **Пример на LMX · `correct_reed_solomon_destroy`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      code\channel\libcorrect\correct_reed_solomon_destroy(rs)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `correct_reed_solomon_destroy`.

  **Реализация C:** [reed-solomon.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=ru#line-37)

  Источник: [correct.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-270) · [Адаптер LMX: code.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-570) · [correct.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-274) · [Адаптер LMX: code.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-570)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#method-capi_b72530ca8e8be5f3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:274 (libcorrect: correct_reed_solomon_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-274) · [Адаптер LMX: code.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-570)

[Все группы операторов](../operators.ru.md)
