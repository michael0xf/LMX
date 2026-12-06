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

- [`code\channel\correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L244)

  correct_convolutional_encode uses the given conv instance to encode a block of data and write it to encoded. The length of encoded must be long enough to hold the resulting encoded length, which can be calculated by calling correct_convolutional_encode_len. However, this length should first be converted to bytes, as that function returns the length in bits.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_encode(conv := input_conv; msg := input_msg; msg_len := input_msg_len; encoded := input_encoded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.c:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/encode.c#L9) · [correct.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_128e6e0a854da17b).

- [`code\channel\correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L278)

  correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*. In order to convert this returned length to bytes, save the result of the length modulo 8. If it's nonzero, then the length in bytes is length/8 + 1. If it is zero, then the length is just length/8.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_encode_len(conv := input_conv; msg_len := input_msg_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L53) · [correct.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_7417b0b7eb49a01f).

- [`code\channel\correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L325)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_encode(conv := input_conv; msg := input_msg; msg_len := input_msg_len; encoded := input_encoded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct-sse.h:20](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_dac08bc78825b8dd).

- [`code\channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L337)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_encode_len(conv := input_conv; msg_len := input_msg_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct-sse.h:18](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_35a518dcb32ca340).

- [`code\channel\correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L373)

  correct_reed_solomon_encode uses the rs instance to encode parity information onto a block of data. msg_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code. Shorter blocks will be encoded with virtual padding where the padding is not emitted.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_encode(rs := input_rs; msg := input_msg; msg_length := input_msg_length; encoded := input_encoded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:203](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L203) · [correct.h:217](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_320400d09ffa620f).

- [`code\channel\encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L86)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\encode_rs_char(rs := input_rs; msg := input_msg; parity := input_parity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:12](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_8dc624226f7b146c).

- [`code\channel\parity`](../../docs/core_catalog/bindings/code.lm2#L503)

  Misc other

  **Пример LMX:**

  ```lm2
  code\channel\libcorrect\parity(7)
  ```

  Source-grounded example from the component help. Expected result: 1. Execution: NOT_RUN.

  Источник: [fec_shim.h:64](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L64) · [fec_shim.h:65](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_3a3fdd65c233230c).

<a id="example-capi_3a3fdd65c233230c"></a>
### Пример: `code\channel\parity`

Проверка нечётности числа единичных битов беззнакового значения 7.

```lm2
Examples:
    usage:
        unsigned: x 7
        return: int
        run:
            return: code\channel\parity(x := x)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_channel_codes_libcorrect\Examples\usage\run()
```

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `x := 7` | `1` |
| `x := 3` | `0` |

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

- [`code\channel\correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L226)

  correct_convolutional_decode uses the given conv instance to decode a block encoded by correct_convolutional_encode. This call can cope with some bits being corrupted. This function cannot detect if there are too many bits corrupted, however, and will still write a message even if it is not recovered correctly. It is up to the user to perform checksums or CRC in order to guarantee that the decoded message is intact.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_decode(conv := input_conv; encoded := input_encoded; num_encoded_bits := input_num_encoded_bits; msg := input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.c:292](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/decode.c#L292) · [correct.h:76](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_993620d9b9309b06).

- [`code\channel\correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L263)

  correct_convolutional_decode_soft uses the given conv instance to decode a block encoded by correct_convolutional_encode and then modulated/demodulated to 8-bit symbols. This function expects that 1 is mapped to 255 and 0 to 0. An erased symbol should be set to 128. The decoded message may contain errors.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_decode_soft(conv := input_conv; encoded := input_encoded; num_encoded_bits := input_num_encoded_bits; msg := input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:102](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L102) · [correct.h:123](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_0798ab870cb95668).

- [`code\channel\correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L310)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_decode(conv := input_conv; encoded := input_encoded; num_encoded_bits := input_num_encoded_bits; msg := input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct-sse.h:23](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_62ba1c366a2693ac).

- [`code\channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L294)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_decode_soft(conv := input_conv; encoded := input_encoded; num_encoded_bits := input_num_encoded_bits; msg := input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct-sse.h:26](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6c101c1e93ca8fc8).

- [`code\channel\correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L355)

  correct_reed_solomon_decode uses the rs instance to decode a payload from a block containing payload and parity bytes. This function can recover in spite of some bytes being corrupted.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_decode(rs := input_rs; encoded := input_encoded; encoded_length := input_encoded_length; msg := input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:220](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L220) · [correct.h:235](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_bb61b7190aef74af).

- [`code\channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L397)

  correct_reed_solomon_decode_with_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes. Additionally, the user can provide the indices of bytes which have been suspected to be corrupted. This erasure information is typically provided by a demodulating or receiving device. This function can recover with some additional errors on top of the erasures.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(rs := input_rs; encoded := input_encoded; encoded_length := input_encoded_length; erasure_locations := input_erasure_locations; erasure_length := input_erasure_length; msg := input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:238](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L238) · [correct.h:265](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_4e1e5b57421ba93e).

- [`code\channel\decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L136)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\decode_rs_char(rs := input_rs; block := input_block; erasure_locations := input_erasure_locations; num_erasures := input_num_erasures)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5ca74bd1b5fba838).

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

- [`code\channel\chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L152)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\chainback_viterbi27(vit := input_vit; decoded := input_decoded; n_decoded_bits := input_n_decoded_bits; _mystery := input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:43](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_9c69bf27d8d6e854).

- [`code\channel\chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L160)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\chainback_viterbi29(vit := input_vit; decoded := input_decoded; n_decoded_bits := input_n_decoded_bits; _mystery := input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:49](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_56e18e9879de279c).

- [`code\channel\chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L168)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\chainback_viterbi39(vit := input_vit; decoded := input_decoded; n_decoded_bits := input_n_decoded_bits; _mystery := input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:55](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_973feced513ef94f).

- [`code\channel\chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L176)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\chainback_viterbi615(vit := input_vit; decoded := input_decoded; n_decoded_bits := input_n_decoded_bits; _mystery := input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:61](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_33f36c148b5822b4).

- [`code\channel\delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L446)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\delete_viterbi27(vit := input_vit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6f40a0da46ff3025).

- [`code\channel\delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L451)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\delete_viterbi29(vit := input_vit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:50](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_f0bd3dfb5c9cf168).

- [`code\channel\delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L456)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\delete_viterbi39(vit := input_vit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:56](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_ed6311cb1c6231d6).

- [`code\channel\delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L461)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\delete_viterbi615(vit := input_vit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_825b0d1b5f0746b8).

- [`code\channel\update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L100)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\update_viterbi27_blk(vit := input_vit; encoded_soft := input_encoded_soft; n_encoded_groups := input_n_encoded_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:42](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_06465746ed8393b4).

- [`code\channel\update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L107)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\update_viterbi29_blk(vit := input_vit; encoded_soft := input_encoded_soft; n_encoded_groups := input_n_encoded_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:48](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_08298eab287c426a).

- [`code\channel\update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L114)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\update_viterbi39_blk(vit := input_vit; encoded_soft := input_encoded_soft; n_encoded_groups := input_n_encoded_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:54](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_bfc2c1072983a795).

- [`code\channel\update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L121)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\update_viterbi615_blk(vit := input_vit; encoded_soft := input_encoded_soft; n_encoded_groups := input_n_encoded_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6fa3f67d6947da85).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `inv_rate`, `rate`, `order`, `poly` | Параметры свёрточного кода: обратная скорость, `order` и массив полиномов. `poly` содержит `inv_rate` элементов; например, скорость 1/2 задаётся `inv_rate` = 2. |
| `primitive_polynomial`, `first_consecutive_root`, `generator_root_gap`, `root_gap`, `num_roots`, `number_roots` | Параметры Reed–Solomon согласуют между кодером и декодером. Число корней задаёт число проверочных байтов; типичный `first_consecutive_root`/`root_gap` равен 1. |
| `symbol_size`, `pad` | `init_rs_char` получает `symbol_size` = 8; `pad` сокращает блок с 255 до 255 − `pad` байтов. |
| `num_decoded_bits`, `vit`, `_mystery` | `create_viterbi` получает ёмкость декодируемого сообщения в битах. `init_viterbi` сбрасывает состояние `vit`; `_mystery` — совместимый параметр интерфейса, его передают как 0. |

- [`code\channel\create_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L16)

  Convolutional Methods

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\create_viterbi27(num_decoded_bits := input_num_decoded_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.c:161](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L161) · [fec_shim.h:39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_054767d4a3f7c150).

- [`code\channel\create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L22)

  Rate 1/2, k = 9

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\create_viterbi29(num_decoded_bits := input_num_decoded_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.c:185](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L185) · [fec_shim.h:46](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5c6d0b1cc6364c3d).

- [`code\channel\create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L28)

  Rate 1/3, k = 9

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\create_viterbi39(num_decoded_bits := input_num_decoded_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.c:209](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L209) · [fec_shim.h:52](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_90329349fc535a03).

- [`code\channel\create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L34)

  Rate 1/6, k = 15

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\create_viterbi615(num_decoded_bits := input_num_decoded_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.c:233](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L233) · [fec_shim.h:58](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5919f728de22d7df).

- [`code\channel\init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L73)

  Reed-Solomon

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\init_rs_char(symbol_size := input_symbol_size; primitive_polynomial := input_primitive_polynomial; first_consecutive_root := input_first_consecutive_root; root_gap := input_root_gap; number_roots := input_number_roots; pad := input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L8) · [fec_shim.h:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_2368c531b6f44f28).

- [`code\channel\init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L188)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\init_viterbi27(vit := input_vit; _mystery := input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:41](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_e62b8c064b548fa2).

- [`code\channel\init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L194)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\init_viterbi29(vit := input_vit; _mystery := input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_0923d6291774812a).

- [`code\channel\init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L200)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\init_viterbi39(vit := input_vit; _mystery := input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_8b8212a2a0056eef).

- [`code\channel\init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L206)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\init_viterbi615(vit := input_vit; _mystery := input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:59](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_2ea9799492b5ed67).

- [`code\channel\correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L414)

  correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters. This function expects that poly will contain inv_rate elements. E.g., to create a conv. code instance with rate 1/2, order 7 and polynomials 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_create(inv_rate := input_inv_rate; order := input_order; poly := input_poly)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:36](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L36) · [correct.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_474805c5f9d651f6).

- [`code\channel\correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L429)

  SSE versions of libcorrect's convolutional encoder/decoder. These instances should not be used with the non-sse functions, and non-sse instances should not be used with the sse functions.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_create(rate := input_rate; order := input_order; poly := input_poly)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct-sse.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L8) · [correct-sse.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_3679d2f31b1c9741).

- [`code\channel\correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L52)

  correct_reed_solomon_create allocates and initializes an encoder/decoder for a given reed solomon error correction code. The block size must be 255 bytes with 8-bit symbols.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_create(primitive_polynomial := input_primitive_polynomial; first_consecutive_root := input_first_consecutive_root; generator_root_gap := input_generator_root_gap; num_roots := input_num_roots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:183](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L183) · [correct.h:198](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_97379cf98839f8c8).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conv` или `rs` — объект, созданный соответствующей create/init-функцией. Destroy/free освобождает его; дальнейшие обращения используют новый объект.

- [`code\channel\free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L438)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\free_rs_char(rs := input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec_shim.h:11](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_79473fa948ada8b0).

- [`code\channel\correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L472)

  correct_convolutional_destroy releases all resources associated with conv. This pointer should not be used for further calls after calling destroy.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_destroy(conv := input_conv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L47) · [correct.h:51](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_b1249244e2976ccc).

- [`code\channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L481)

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_destroy(conv := input_conv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct-sse.h:16](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_055b0252dade3088).

- [`code\channel\correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L492)

  correct_reed_solomon_destroy releases the resources associated with rs. This pointer should not be used for any functions after this call.

  **Форма вызова:**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_destroy(rs := input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [correct.h:270](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L270) · [correct.h:274](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_b72530ca8e8be5f3).

[Все группы операторов](../operators.ru.md)
