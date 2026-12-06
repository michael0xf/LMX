# Кодирование и контроль ошибок

Кодирование и контроль ошибок — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

CRC добавляет проверку целостности, FEC — избыточность для исправления ошибок, а interleaving переставляет данные перед передачей. Размеры закодированного и исходного блоков определяются выбранной схемой.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-coding"></a>
## Кодирование и контроль ошибок

Кодирование битовых последовательностей, контроль ошибок и их исправление.


<a id="family-dsp-bitops"></a>
### Биты, упаковка и код Gray

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_n`, `_src`, `_b` | Битовое слово либо массив байтов; в сдвигах `_n` задаёт длину массива, `_b` — число битов сдвига. |
| `_sym_in`, `_sym_out`, `_sym_in_len`, `_sym_out_len` | Исходные и результирующие символы и вместимость массивов при перепаковке. |
| `_sym_in_bps`, `_sym_out_bps`, `_bps`, `_num_written` | Разрядность символов до/после преобразования и место для фактически записанного числа символов. |
| `_soft_bits`, `_k` | Мягкие решения по отдельным битам и их количество. |

- [`audio\dsp\count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L30692)

  useful functions

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\count_bit_errors(_s1 := input__s1; _s2 := input__s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:127](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L127) · [liquid.h:8814](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_acf312a785bf6c40).

- [`audio\dsp\count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L18341)

  counts the number of different bits between two arrays of symbols

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\count_bit_errors_array(_msg0 := input__msg0; _msg1 := input__msg1; _n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L134) · [liquid.h:8819](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8819)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c1af902dcf5c113).

- [`audio\dsp\gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L30823)

  converts a gray-encoded symbol to binary-coded decimal (BCD)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gray_decode(symbol_in := input_symbol_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [modem_utilities.c:251](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L251) · [liquid.h:8831](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8831)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_375fed7186eb2e22).

- [`audio\dsp\gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L30829)

  converts binary-coded decimal (BCD) to gray, ensuring successive values differ by exactly one bit

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gray_encode(symbol_in := input_symbol_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [modem_utilities.c:245](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L245) · [liquid.h:8827](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8827)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e19bfb890fdf4c9).

- [`audio\dsp\liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L30737)

  Count leading zeros in an integer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_leading_zeros(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [msb_index.c:60](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/msb_index.c#L60) · [liquid.h:10907](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10907)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb2c955176b6a233).

- [`audio\dsp\liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L30743)

  Count the number of ones in an integer (native length)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L51) · [liquid.h:10882](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10882)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cbdf6e17c21cdbbc).

- [`audio\dsp\liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L30749)

  Count number of ones in an integer (native length), modulo 2

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_mod2(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:82](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L82) · [liquid.h:10891](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10891)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5a14f6d5c6ecc18).

- [`audio\dsp\liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L11227)

  Count the number of ones in a 16-bit integer, modulo 2

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_mod2_uint16(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:70](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L70) · [liquid.h:10885](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10885)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_247482bf00fbdcff).

- [`audio\dsp\liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L11256)

  Count the number of ones in a 32-bit integer, modulo 2

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_mod2_uint32(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:76](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L76) · [liquid.h:10888](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10888)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc81ece23ac317df).

- [`audio\dsp\liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L11233)

  Count the number of ones in a 16-bit integer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_uint16(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L34) · [liquid.h:10876](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10876)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9ba466169ba44de).

- [`audio\dsp\liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L11262)

  Count the number of ones in a 32-bit integer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_uint32(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:10879](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10879) · [liquid.h:10880](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10880)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61e1e995d9bb3f61).

- [`audio\dsp\liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L30052)

  Hamming window

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_hamming(_i := input__i; _wlen := input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [windows.c:233](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L233) · [liquid.h:7913](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7913)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_131c1e2a944c29c4).

- [`audio\dsp\liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L18592)

  circular shift array to the left _b bits

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lbcircshift(_src := input__src; _n := input__n; _b := input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bshift_array.c:74](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/bshift_array.c#L74) · [liquid.h:10828](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10828)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd7d8d6babd75657).

- [`audio\dsp\liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L18600)

  shift array to the left _b bits, filling in zeros

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lbshift(_src := input__src; _n := input__n; _b := input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bshift_array.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/bshift_array.c#L36) · [liquid.h:10812](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10812)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3d4eb449e373bba).

- [`audio\dsp\liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L18608)

  circular shift array to the left _b bytes

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lcircshift(_src := input__src; _n := input__n; _b := input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [shift_array.c:81](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/shift_array.c#L81) · [liquid.h:10860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10860)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc8c36f37148ee91).

- [`audio\dsp\liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L18616)

  shift array to the left _b bytes, filling in zeros

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lshift(_src := input__src; _n := input__n; _b := input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [shift_array.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/shift_array.c#L36) · [liquid.h:10844](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10844)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b227c64c70905254).

- [`audio\dsp\liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L30755)

  Most-significant bit index

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_msb_index(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [msb_index.c:67](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/msb_index.c#L67) · [liquid.h:10978](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10978)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71910f85d1cf960d).

- [`audio\dsp\liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L18552)

  pack binary array with symbol(s)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_pack_array(_src := input__src; _n := input__n; _k := input__k; _b := input__b; _sym_in := input__sym_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pack_bytes.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L34) · [liquid.h:10748](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10748)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_598218bda6a3a9e7).

- [`audio\dsp\liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L18416)

  pack one-bit symbols into bytes (8-bit symbols)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_pack_bytes(_sym_in := input__sym_in; _sym_in_len := input__sym_in_len; _sym_out := input__sym_out; _sym_out_len := input__sym_out_len; _num_written := input__num_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pack_bytes.c:176](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L176) · [liquid.h:10772](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10772)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58c5e278feef5bfe).

- [`audio\dsp\liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L18441)

  pack soft bits into symbol

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_pack_soft_bits(_soft_bits := input__soft_bits; _bps := input__bps; _sym_out := input__sym_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [modem_utilities.c:272](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L272) · [liquid.h:8834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cff90e855e6762b6).

- [`audio\dsp\liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L18624)

  circular shift array to the right _b bits

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rbcircshift(_src := input__src; _n := input__n; _b := input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bshift_array.c:117](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/bshift_array.c#L117) · [liquid.h:10836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10836)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86c851b999a0b9aa).

- [`audio\dsp\liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L18632)

  shift array to the right _b bits, filling in zeros

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rbshift(_src := input__src; _n := input__n; _b := input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bshift_array.c:55](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/bshift_array.c#L55) · [liquid.h:10820](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10820)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d740c3b9cdc46cc).

- [`audio\dsp\liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L18640)

  circular shift array to the right _b bytes

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rcircshift(_src := input__src; _n := input__n; _b := input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [shift_array.c:118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/shift_array.c#L118) · [liquid.h:10868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55f8a2cb478e6ed7).

- [`audio\dsp\liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L18533)

  repack bytes with arbitrary symbol sizes

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_repack_bytes(_sym_in := input__sym_in; _sym_in_bps := input__sym_in_bps; _sym_in_len := input__sym_in_len; _sym_out := input__sym_out; _sym_out_bps := input__sym_out_bps; _sym_out_len := input__sym_out_len; _num_written := input__num_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pack_bytes.c:256](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L256) · [liquid.h:10796](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10796)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bbc73403fa70fb4).

- [`audio\dsp\liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L8007)

  reverse byte, word, etc.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_reverse_byte(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:207](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L207) · [liquid.h:10987](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_468b9110d9552277).

- [`audio\dsp\liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L30767)

  reverse integer with 16 bits of data

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_reverse_uint16(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:224](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L224) · [liquid.h:10989](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10989)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ee976d2fe4cd452).

- [`audio\dsp\liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L30773)

  reverse integer with 24 bits of data

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_reverse_uint24(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:231](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L231) · [liquid.h:10990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10990)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b0b323d18c661b7).

- [`audio\dsp\liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L30779)

  reverse integer with 32 bits of data

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_reverse_uint32(_x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:239](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L239) · [liquid.h:10991](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10991)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eae270c3e4ba0e9b).

- [`audio\dsp\liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L18648)

  shift array to the right _b bytes, filling in zeros

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rshift(_src := input__src; _n := input__n; _b := input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [shift_array.c:58](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/shift_array.c#L58) · [liquid.h:10852](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10852)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edd7604d97b33ef2).

- [`audio\dsp\liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L25361)

  print bitstring to char array

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sprintf_bitstring(_str := input__str; _x := input__x; _n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [byte_utilities.c:160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L160) · [liquid.h:10984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7842c2fa5502e3b6).

- [`audio\dsp\liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L18491)

  unpack symbols from binary array

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unpack_array(_src := input__src; _n := input__n; _k := input__k; _b := input__b; _sym_out := input__sym_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pack_bytes.c:108](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L108) · [liquid.h:10760](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10760)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ccd34b72ba2cc0b).

- [`audio\dsp\liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L18426)

  unpack 8-bit symbols (full bytes) into one-bit symbols

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unpack_bytes(_sym_in := input__sym_in; _sym_in_len := input__sym_in_len; _sym_out := input__sym_out; _sym_out_len := input__sym_out_len; _num_written := input__num_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pack_bytes.c:218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L218) · [liquid.h:10784](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10784)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_674d4b76bdc2e2c1).

- [`audio\dsp\liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L28549)

  unpack soft bits into symbol

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unpack_soft_bits(_sym_in := input__sym_in; _bps := input__bps; _soft_bits := input__soft_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [modem_utilities.c:294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L294) · [liquid.h:8842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8842)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76b5a3c5c9d144d3).

<a id="family-dsp-crc"></a>
### Проверка CRC

| Аргументы | Назначение и использование |
| --- | --- |
| `_scheme` | Выбранный алгоритм проверки CRC. |
| `_msg`, `_n` | Буфер сообщения и длина полезной части в байтах. Для append буфер также вмещает CRC. |
| `_key` | Вычисленное значение CRC для отдельной проверки. |

- [`audio\dsp\crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L13175)

  generate error-detection key and append to end of message

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\crc_append_key(_scheme := input__scheme; _msg := input__msg; _n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crc.c:138](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L138) · [liquid.h:1728](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1728)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0750687548246f94).

- [`audio\dsp\crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L13183)

  check message with key appended to end of array

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\crc_check_key(_scheme := input__scheme; _msg := input__msg; _n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crc.c:179](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L179) · [liquid.h:1746](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1746)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b85677ddebb36f).

- [`audio\dsp\crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L13197)

  generate error-detection key

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\crc_generate_key(_scheme := input__scheme; _msg := input__msg; _n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crc.c:113](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L113) · [liquid.h:1720](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1720)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5871078ddc9f9f9).

- [`audio\dsp\crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L4909)

  get length of CRC (bytes)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\crc_get_length(_scheme := input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crc.c:96](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L96) · [liquid.h:1717](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1717)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54d00b8371389dc9).

- [`audio\dsp\crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L4915)

  get size of key (bytes)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\crc_sizeof_key(_scheme := input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crc.c:202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L202) · [liquid.h:1754](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1754)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4aa57718af719fc).

- [`audio\dsp\crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L13214)

  validate message using error-detection key

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\crc_validate_message(_scheme := input__scheme; _msg := input__msg; _n := input__n; _key := input__key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crc.c:159](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L159) · [liquid.h:1736](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1736)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf1f6c1ee0eb3db).

<a id="family-dsp-fec"></a>
### Исправление ошибок

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_scheme`, `_opts` | Схема FEC и её параметры. |
| `_msg_dec`, `_dec_msg_len`, `_msg_enc` | Исходные/декодированные байты, их длина и кодированный буфер. Размер кодированного буфера получают через `fec_get_enc_msg_length`. |
| `_msg_len` | Длина сообщения для расчёта параметров выбранной схемы. |

- [`audio\dsp\fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L5632)

  Copy object including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:572](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L572) · [liquid.h:1837](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1837)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d1b3701805afb1b).

- [`audio\dsp\fec_create`](../../docs/core_catalog/bindings/audio.lm2#L14465)

  Create a fec object of a particular scheme

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_create(_scheme := input__scheme; _opts := input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:470](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L470) · [liquid.h:1822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bdf7c1d348bc25c).

- [`audio\dsp\fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L14511)

  Decode a block of data using a fec scheme

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_decode(_q := input__q; _dec_msg_len := input__dec_msg_len; _msg_enc := input__msg_enc; _msg_dec := input__msg_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L677) · [liquid.h:1856](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1856)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f24e237d3c5ebe4d).

- [`audio\dsp\fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L14520)

  Decode a block of data using a fec scheme (soft decision)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_decode_soft(_q := input__q; _dec_msg_len := input__dec_msg_len; _msg_enc := input__msg_enc; _msg_dec := input__msg_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L691) · [liquid.h:1866](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84b62893cded642d).

- [`audio\dsp\fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5642)

  Destroy fec object, freeing all internal memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:583](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L583) · [liquid.h:1840](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1840)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f059c2ab505b6e49).

- [`audio\dsp\fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L14495)

  Encode a block of data using a fec scheme

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_encode(_q := input__q; _dec_msg_len := input__dec_msg_len; _msg_dec := input__msg_dec; _msg_enc := input__msg_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:663](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L663) · [liquid.h:1846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d82a9a040d9b68b).

- [`audio\dsp\fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L14478)

  Return the encoded message length using a particular error- correction scheme (object-independent method)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_get_enc_msg_length(_scheme := input__scheme; _msg_len := input__msg_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:204](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L204) · [liquid.h:1811](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1811)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d38a9f72772277e9).

- [`audio\dsp\fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L5659)

  Get the theoretical rate of a particular forward error- correction scheme (object-independent method)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_get_rate(_scheme := input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:398](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L398) · [liquid.h:1818](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1818)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2291a0af825c61a3).

- [`audio\dsp\fec_print`](../../docs/core_catalog/bindings/audio.lm2#L5648)

  Print fec object internals to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L654) · [liquid.h:1843](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1843)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41ed420371f001bf).

- [`audio\dsp\fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L14452)

  Recreate fec object with new scheme, handling internal memory allocation and re-allocation appropriately

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fec_recreate(_q := input__q; _scheme := input__scheme; _opts := input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fec.c:554](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L554) · [liquid.h:1828](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1828)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfb25ab10c572b99).

- [`audio\dsp\hamming`](../../docs/core_catalog/bindings/audio.lm2#L30018)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\hamming(_i := input__i; _wlen := input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:7977](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7977)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3add4e1d7047eb2c).

<a id="family-dsp-interleaver"></a>
### Перестановка данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_n`, `_depth` | Длина сообщения в байтах и глубина interleaver. |
| `_msg_dec`, `_msg_enc` | Исходная и переставленная последовательности; decode восстанавливает исходный порядок. |

- [`audio\dsp\interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L7721)

  Copy object including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:95](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L95) · [liquid.h:1985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1985)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_610b6fed08524617).

- [`audio\dsp\interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L30403)

  Create interleaver for a specified number of input bytes

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_create(_n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:77](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L77) · [liquid.h:1981](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1981)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04228a491edace77).

- [`audio\dsp\interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L17898)

  Execute reverse interleaver (decoder)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_decode(_q := input__q; _msg_enc := input__msg_enc; _msg_dec := input__msg_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:169](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L169) · [liquid.h:2016](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2016)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e4ada4eb1c6971b8).

- [`audio\dsp\interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L17906)

  Execute reverse interleaver (decoder) on soft bits

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_decode_soft(_q := input__q; _msg_enc := input__msg_enc; _msg_dec := input__msg_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:188](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L188) · [liquid.h:2024](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2024)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6af190fd7c540e34).

- [`audio\dsp\interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7731)

  Destroy interleaver object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:105](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L105) · [liquid.h:1988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1988)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7c9881ccac8ed91b).

- [`audio\dsp\interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L17876)

  Execute forward interleaver (encoder)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_encode(_q := input__q; _msg_dec := input__msg_dec; _msg_enc := input__msg_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L131) · [liquid.h:2000](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2000)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa1a362b0e349aed).

- [`audio\dsp\interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L17884)

  Execute forward interleaver (encoder) on soft bits

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_encode_soft(_q := input__q; _msg_dec := input__msg_dec; _msg_enc := input__msg_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:150](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L150) · [liquid.h:2008](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2008)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a530d36796692a45).

- [`audio\dsp\interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L7737)

  Print interleaver object internals

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:113](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L113) · [liquid.h:1991](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1991)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b4c86f1513c64ad).

- [`audio\dsp\interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L17919)

  Set depth (number of internal iterations)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_set_depth(_q := input__q; _depth := input__depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [interleaver.c:123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L123) · [liquid.h:1994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1994)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cbd8aa831ae1f199).

<a id="family-dsp-scramble"></a>
### Скремблирование

**Аргументы:** `_x`, `_len` — Массив и его длина в байтах; scramble/unscramble меняют его на месте. Для soft-формы массив содержит по восемь мягких битов на байт.

- [`audio\dsp\scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L18365)

  Data scrambler : whiten data sequence

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\scramble_data(_x := input__x; _len := input__len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [scramble.c:23](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/random/src/scramble.c#L23) · [liquid.h:10564](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10564)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1e6a776d07fe440).

- [`audio\dsp\unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L18371)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\unscramble_data(_x := input__x; _len := input__len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:10566](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10566)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20f314a80ae74dd1).

- [`audio\dsp\unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L18378)

  unscramble soft bits _n : original message length (bytes)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\unscramble_data_soft(_x := input__x; _len := input__len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [scramble.c:60](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/random/src/scramble.c#L60) · [liquid.h:10567](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a20330cccd200659).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
