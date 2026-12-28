# Кодирование и контроль ошибок

Кодирование и контроль ошибок — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

CRC добавляет проверку целостности, FEC — избыточность для исправления ошибок, а interleaving переставляет данные перед передачей. Размеры закодированного и исходного блоков определяются выбранной схемой.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio.dsp\count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L31218)

  полезные function

  **Форма вызова [`count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L31218):**

  ```lm2
  audio.dsp\liquid_dsp\count_bit_errors(input__s1 input__s2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  подсчитывает количество разных bit между двумя символами

  подсчитывает количество разных bit между двумя символами

  </details>

  **Реализация C:** [byte_utilities.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-128)

  Источник: [byte_utilities.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-127) · [liquid.h:8814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8814) · [LMX adapter: audio.lm2:31211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_acf312a785bf6c40).

  <a id="reading-method-capi_acf312a785bf6c40"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L21791)

  подсчитывает количество разных bit между двумя array символов

  **Форма вызова [`count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L21791):**

  ```lm2
  audio.dsp\liquid_dsp\count_bit_errors_array(input__msg0 input__msg1 input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  подсчитывает количество разных bit между двумя array символов

  </details>

  **Реализация C:** [byte_utilities.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-138)

  Источник: [byte_utilities.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-134) · [liquid.h:8819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8819) · [LMX adapter: audio.lm2:21782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21782)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c1af902dcf5c113).

  <a id="reading-method-capi_9c1af902dcf5c113"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L31345)

  преобразует символ, закодированный серым, в двоично-десятичный (BCD)

  **Форма вызова [`gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L31345):**

  ```lm2
  audio.dsp\liquid_dsp\gray_decode(input_symbol_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  расшифровка серого

  </details>

  **Реализация C:** [modem_utilities.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-252)

  Источник: [modem_utilities.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-251) · [liquid.h:8831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8831) · [LMX adapter: audio.lm2:31339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31339)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_375fed7186eb2e22).

  <a id="reading-method-capi_375fed7186eb2e22"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L31351)

  преобразует двоично-десятичный код (BCD) в серый, гарантируя, что последовательные значения отличаются ровно на один bit

  **Форма вызова [`gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L31351):**

  ```lm2
  audio.dsp\liquid_dsp\gray_encode(input_symbol_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  серое кодирование

  </details>

  **Реализация C:** [modem_utilities.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-246)

  Источник: [modem_utilities.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-245) · [liquid.h:8827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8827) · [LMX adapter: audio.lm2:31339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31339)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e19bfb890fdf4c9).

  <a id="reading-method-capi_0e19bfb890fdf4c9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L31260)

  Подсчет ведущих нулей в integer

  **Форма вызова [`liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L31260):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_leading_zeros(input__x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  подсчитывать ведущие нули в integer (например, leading_zeros[], но расширяется до integer)

  </details>

  **Реализация C:** [msb_index.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=ru#line-62)

  Источник: [msb_index.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=ru#line-60) · [liquid.h:10907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10907) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31254)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb2c955176b6a233).

  <a id="reading-method-capi_eb2c955176b6a233"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L31266)

  Подсчитайте количество единиц в integer (собственная длина)

  **Форма вызова [`liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L31266):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones(input__x)
  ```

  <a id="worked-capi_cbdf6e17c21cdbbc"></a>
  **Пример на LMX · `liquid_count_ones`**

  Посчитаем активные флаги в байте 0x35.

  ```lm2
  uint:
      mask := 0x35, active := audio.dsp\liquid_dsp\liquid_count_ones(mask)
  ```

  В двоичной записи 00110101 четыре единицы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  посчитать количество единиц в integer

  </details>

  **Реализация C:** [byte_utilities.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-52)

  Источник: [byte_utilities.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-51) · [liquid.h:10882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10882) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31254)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cbdf6e17c21cdbbc).

  <a id="reading-method-capi_cbdf6e17c21cdbbc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L31272)

  Подсчитать количество единиц в integer (собственная длина) по модулю 2

  **Форма вызова [`liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L31272):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_mod2(input__x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  подсчитать количество единиц в integer по модулю 2

  </details>

  **Реализация C:** [byte_utilities.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-83)

  Источник: [byte_utilities.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-82) · [liquid.h:10891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10891) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31254)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5a14f6d5c6ecc18).

  <a id="reading-method-capi_c5a14f6d5c6ecc18"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31373)

  Подсчитайте количество единиц в 16-битном integer по модулю 2.

  **Форма вызова [`liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31373):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_mod2_uint16(input__x)
  ```

  **Реализация C:** [byte_utilities.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-71)

  Источник: [byte_utilities.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-70) · [liquid.h:10885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10885) · [LMX adapter: audio.lm2:31367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31367)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_247482bf00fbdcff).

  <a id="reading-method-capi_247482bf00fbdcff"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31401)

  Подсчитайте количество единиц в 32-битном integer по модулю 2.

  **Форма вызова [`liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31401):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_mod2_uint32(input__x)
  ```

  **Реализация C:** [byte_utilities.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-77)

  Источник: [byte_utilities.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-76) · [liquid.h:10888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10888) · [LMX adapter: audio.lm2:31395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc81ece23ac317df).

  <a id="reading-method-capi_cc81ece23ac317df"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31379)

  Подсчитайте количество единиц в 16-битном integer.

  **Форма вызова [`liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31379):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_uint16(input__x)
  ```

  **Реализация C:** [byte_utilities.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-35)

  Источник: [byte_utilities.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-34) · [liquid.h:10876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10876) · [LMX adapter: audio.lm2:31367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31367)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9ba466169ba44de).

  <a id="reading-method-capi_a9ba466169ba44de"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31407)

  Подсчитайте количество единиц в 32-битном integer.

  **Форма вызова [`liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31407):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_uint32(input__x)
  ```

  **Реализация C:** [byte_utilities.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-42)

  Источник: [liquid.h:10879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10879) · [LMX adapter: audio.lm2:31395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31395) · [liquid.h:10880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10880) · [LMX adapter: audio.lm2:31395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_61e1e995d9bb3f61).

  <a id="reading-method-capi_61e1e995d9bb3f61"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L30603)

  Окно Хэмминга

  **Форма вызова [`liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L30603):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_hamming(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно Хэмминга [Nuttall:1981]

  </details>

  **Реализация C:** [windows.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-234)

  Источник: [windows.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-233) · [liquid.h:7913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7913) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_131c1e2a944c29c4).

  <a id="reading-method-capi_131c1e2a944c29c4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21933)

  array кругового сдвига влево на _b bit

  **Форма вызова [`liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21933):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lbcircshift(input__src input__n input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  array кругового сдвига влево на _b bit

  </details>

  **Реализация C:** [bshift_array.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=ru#line-78)

  Источник: [bshift_array.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=ru#line-74) · [liquid.h:10828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10828) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd7d8d6babd75657).

  <a id="reading-method-capi_fd7d8d6babd75657"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L21941)

  сдвиг array влево на _b bit, заполнение нулями

  **Форма вызова [`liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L21941):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lbshift(input__src input__n input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг array влево на _b bit, заполнение нулями

  </details>

  **Реализация C:** [bshift_array.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=ru#line-40)

  Источник: [bshift_array.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=ru#line-36) · [liquid.h:10812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10812) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3d4eb449e373bba).

  <a id="reading-method-capi_f3d4eb449e373bba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21949)

  array кругового сдвига влево на _b byte

  **Форма вызова [`liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21949):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lcircshift(input__src input__n input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  array кругового сдвига влево на _n byte

  </details>

  **Реализация C:** [shift_array.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=ru#line-85)

  Источник: [shift_array.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=ru#line-81) · [liquid.h:10860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10860) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc8c36f37148ee91).

  <a id="reading-method-capi_cc8c36f37148ee91"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L21957)

  сдвиг array влево на _b byte, заполнение нулями

  **Форма вызова [`liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L21957):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lshift(input__src input__n input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг array влево на _b byte, заполнение нулями

  </details>

  **Реализация C:** [shift_array.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=ru#line-40)

  Источник: [shift_array.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=ru#line-36) · [liquid.h:10844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10844) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b227c64c70905254).

  <a id="reading-method-capi_b227c64c70905254"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L31278)

  Самый старший битовый index

  **Форма вызова [`liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L31278):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_msb_index(input__x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет index самого старшего bit

  Примеры:
  0x00000000 : 0 0x00000001 : 1 0x00000002 : 2 ...
  0x00010000 : 17 0x00020000 : 17 0x00040000 : 17 ...
  0x80000000: 32

  0   0000 0000   :   0
  1   0000 0001   :   1
  2   0000 0010   :   2
  3   0000 0011   :   2
  4   0000 0100   :   3
  ...
  126 0111 1110   :   7
  127 0111 1111   :   7
  128 1000 0000   :   8
  129 1000 0001   :   8
  ...
  253 1111 1101   :   8
  254 1111 1110   :   8
  255 1111 1111   :   8

  </details>

  **Реализация C:** [msb_index.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=ru#line-95)

  Источник: [msb_index.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=ru#line-67) · [liquid.h:10978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10978) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31254)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71910f85d1cf960d).

  <a id="reading-method-capi_71910f85d1cf960d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L22097)

  упаковать двоичный array с символом(ами)

  **Форма вызова [`liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L22097):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_pack_array(input__src input__n input__k input__b input__sym_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  упаковать двоичный array с символом(ами)

  </details>

  **Реализация C:** [pack_bytes.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-40)

  Источник: [pack_bytes.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-34) · [liquid.h:10748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10748) · [LMX adapter: audio.lm2:22085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22085)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_598218bda6a3a9e7).

  <a id="reading-method-capi_598218bda6a3a9e7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L21877)

  упаковывать однобитовые символы в byte (8-битовые символы)

  **Форма вызова [`liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L21877):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_pack_bytes(input__sym_in input__sym_in_len input__sym_out input__sym_out_len input__num_written)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  упаковывать однобитовые символы в byte (8-битовые символы)

  </details>

  **Реализация C:** [pack_bytes.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-182)

  Источник: [pack_bytes.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-176) · [liquid.h:10772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10772) · [LMX adapter: audio.lm2:21863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_58c5e278feef5bfe).

  <a id="reading-method-capi_58c5e278feef5bfe"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L21902)

  упаковать мягкие bit в символ

  **Форма вызова [`liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L21902):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_pack_soft_bits(input__soft_bits input__bps input__sym_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  упаковать мягкие bit в символ

  </details>

  **Реализация C:** [modem_utilities.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-276)

  Источник: [modem_utilities.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-272) · [liquid.h:8834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8834) · [LMX adapter: audio.lm2:21892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21892)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cff90e855e6762b6).

  <a id="reading-method-capi_cff90e855e6762b6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21965)

  array кругового сдвига вправо на _b bit

  **Форма вызова [`liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21965):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rbcircshift(input__src input__n input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  array кругового сдвига вправо на _b bit

  </details>

  **Реализация C:** [bshift_array.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=ru#line-121)

  Источник: [bshift_array.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=ru#line-117) · [liquid.h:10836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10836) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86c851b999a0b9aa).

  <a id="reading-method-capi_86c851b999a0b9aa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L21973)

  сдвиг array вправо на _b bit, заполнение нулями

  **Форма вызова [`liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L21973):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rbshift(input__src input__n input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг array вправо на _b bit, заполнение нулями

  </details>

  **Реализация C:** [bshift_array.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=ru#line-59)

  Источник: [bshift_array.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=ru#line-55) · [liquid.h:10820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10820) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d740c3b9cdc46cc).

  <a id="reading-method-capi_3d740c3b9cdc46cc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21981)

  array кругового сдвига вправо на _b byte

  **Форма вызова [`liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21981):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rcircshift(input__src input__n input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  array кругового сдвига вправо на _n byte

  </details>

  **Реализация C:** [shift_array.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=ru#line-122)

  Источник: [shift_array.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=ru#line-118) · [liquid.h:10868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10868) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55f8a2cb478e6ed7).

  <a id="reading-method-capi_55f8a2cb478e6ed7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L22046)

  переупаковать byte с произвольными размерами символов

  **Форма вызова [`liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L22046):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_repack_bytes(input__sym_in input__sym_in_bps input__sym_in_len input__sym_out input__sym_out_bps input__sym_out_len input__num_written)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  переупаковать byte с произвольными размерами символов

  </details>

  **Реализация C:** [pack_bytes.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-264)

  Источник: [pack_bytes.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-256) · [liquid.h:10796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10796) · [LMX adapter: audio.lm2:22030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22030)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2bbc73403fa70fb4).

  <a id="reading-method-capi_2bbc73403fa70fb4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L30351)

  обратный byte, слово и т. д.

  **Форма вызова [`liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L30351):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_reverse_byte(input__x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  перестановка byte

  медленная реализация переворота byte

  </details>

  **Реализация C:** [byte_utilities.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-212)

  Источник: [byte_utilities.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-207) · [liquid.h:10987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10987) · [LMX adapter: audio.lm2:30345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30345)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_468b9110d9552277).

  <a id="reading-method-capi_468b9110d9552277"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31291)

  обратное integer с bit данных 16

  **Форма вызова [`liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31291):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_reverse_uint16(input__x)
  ```

  **Реализация C:** [byte_utilities.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-225)

  Источник: [byte_utilities.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-224) · [liquid.h:10989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10989) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31254)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ee976d2fe4cd452).

  <a id="reading-method-capi_9ee976d2fe4cd452"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L31297)

  обратное integer с bit данных 24

  **Форма вызова [`liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L31297):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_reverse_uint24(input__x)
  ```

  **Реализация C:** [byte_utilities.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-232)

  Источник: [byte_utilities.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-231) · [liquid.h:10990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10990) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31254)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9b0b323d18c661b7).

  <a id="reading-method-capi_9b0b323d18c661b7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31303)

  обратное integer с bit данных 32

  **Форма вызова [`liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31303):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_reverse_uint32(input__x)
  ```

  **Реализация C:** [byte_utilities.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-240)

  Источник: [byte_utilities.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-239) · [liquid.h:10991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10991) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31254)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eae270c3e4ba0e9b).

  <a id="reading-method-capi_eae270c3e4ba0e9b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L21989)

  сдвиг array вправо на _b byte, заполнение нулями

  **Форма вызова [`liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L21989):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rshift(input__src input__n input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг array вправо на _b byte, заполнение нулями

  </details>

  **Реализация C:** [shift_array.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=ru#line-62)

  Источник: [shift_array.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=ru#line-58) · [liquid.h:10852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10852) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_edd7604d97b33ef2).

  <a id="reading-method-capi_edd7604d97b33ef2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L18400)

  распечатать битовую строку в array char

  **Форма вызова [`liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L18400):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_sprintf_bitstring(input__str input__x input__n)
  ```

  **Реализация C:** [byte_utilities.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-161)

  Источник: [byte_utilities.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-160) · [liquid.h:10984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10984) · [LMX adapter: audio.lm2:18391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18391)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7842c2fa5502e3b6).

  <a id="reading-method-capi_7842c2fa5502e3b6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L22080)

  распаковать символы из двоичного array

  **Форма вызова [`liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L22080):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unpack_array(input__src input__n input__k input__b input__sym_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распаковать символы из двоичного array

  </details>

  **Реализация C:** [pack_bytes.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-114)

  Источник: [pack_bytes.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-108) · [liquid.h:10760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10760) · [LMX adapter: audio.lm2:22068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22068)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ccd34b72ba2cc0b).

  <a id="reading-method-capi_4ccd34b72ba2cc0b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L21887)

  распаковать 8-битовые символы (полные byte) в однобитовые символы

  **Форма вызова [`liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L21887):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unpack_bytes(input__sym_in input__sym_in_len input__sym_out input__sym_out_len input__num_written)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распаковать 8-битовые символы (полные byte) в однобитовые символы

  </details>

  **Реализация C:** [pack_bytes.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-224)

  Источник: [pack_bytes.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=ru#line-218) · [liquid.h:10784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10784) · [LMX adapter: audio.lm2:21863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_674d4b76bdc2e2c1).

  <a id="reading-method-capi_674d4b76bdc2e2c1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L26232)

  распаковать мягкие bit в символ

  **Форма вызова [`liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L26232):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unpack_soft_bits(input__sym_in input__bps input__soft_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распаковать мягкие bit в символ

  </details>

  **Реализация C:** [modem_utilities.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-298)

  Источник: [modem_utilities.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-294) · [liquid.h:8842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8842) · [LMX adapter: audio.lm2:26223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26223)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76b5a3c5c9d144d3).

  <a id="reading-method-capi_76b5a3c5c9d144d3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-crc"></a>
### Проверка CRC

| Аргументы | Назначение и использование |
| --- | --- |
| `_scheme` | Выбранный алгоритм проверки CRC. |
| `_msg`, `_n` | Буфер сообщения и длина полезной части в байтах. Для append буфер также вмещает CRC. |
| `_key` | Вычисленное значение CRC для отдельной проверки. |

- [`audio.dsp\crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L10835)

  сгенерировать ключ обнаружения ошибок и добавить в конец сообщения

  **Форма вызова [`crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L10835):**

  ```lm2
  audio.dsp\liquid_dsp\crc_append_key(input__scheme input__msg input__n)
  ```

  **Реализация C:** [crc.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-142)

  Источник: [crc.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-138) · [liquid.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1728) · [LMX adapter: audio.lm2:10825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10825)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0750687548246f94).

  <a id="reading-method-capi_0750687548246f94"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L10843)

  проверить сообщение с ключом, добавленным в конец array

  **Форма вызова [`crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L10843):**

  ```lm2
  audio.dsp\liquid_dsp\crc_check_key(input__scheme input__msg input__n)
  ```

  **Реализация C:** [crc.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-183)

  Источник: [crc.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-179) · [liquid.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1746) · [LMX adapter: audio.lm2:10825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10825)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40b85677ddebb36f).

  <a id="reading-method-capi_40b85677ddebb36f"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L10857)

  генерировать ключ обнаружения ошибок

  **Форма вызова [`crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L10857):**

  ```lm2
  audio.dsp\liquid_dsp\crc_generate_key(input__scheme input__msg input__n)
  ```

  **Реализация C:** [crc.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-117)

  Источник: [crc.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-113) · [liquid.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1720) · [LMX adapter: audio.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10847)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e5871078ddc9f9f9).

  <a id="reading-method-capi_e5871078ddc9f9f9"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6065)

  получить длину CRC (byte)

  **Форма вызова [`crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6065):**

  ```lm2
  audio.dsp\liquid_dsp\crc_get_length(input__scheme)
  ```

  <a id="worked-capi_54d00b8371389dc9"></a>
  **Пример на LMX · `crc_get_length`**

  Сравним результат `crc_get_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\crc_get_length(_scheme)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [crc.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-97)

  Источник: [crc.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-96) · [liquid.h:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1717) · [LMX adapter: audio.lm2:6059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6059)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54d00b8371389dc9).

  <a id="reading-method-capi_54d00b8371389dc9"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L6071)

  получить размер ключа (byte)

  **Форма вызова [`crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L6071):**

  ```lm2
  audio.dsp\liquid_dsp\crc_sizeof_key(input__scheme)
  ```

  **Реализация C:** [crc.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-203)

  Источник: [crc.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-202) · [liquid.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1754) · [LMX adapter: audio.lm2:6059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6059)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c4aa57718af719fc).

  <a id="reading-method-capi_c4aa57718af719fc"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L10873)

  проверить сообщение, используя ключ обнаружения ошибок

  **Форма вызова [`crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L10873):**

  ```lm2
  audio.dsp\liquid_dsp\crc_validate_message(input__scheme input__msg input__n input__key)
  ```

  **Реализация C:** [crc.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-164)

  Источник: [crc.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-159) · [liquid.h:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1736) · [LMX adapter: audio.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10862)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2bf1f6c1ee0eb3db).

  <a id="reading-method-capi_2bf1f6c1ee0eb3db"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

<a id="family-dsp-fec"></a>
### Исправление ошибок

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_scheme`, `_opts` | Схема FEC и её параметры. |
| `_msg_dec`, `_dec_msg_len`, `_msg_enc` | Исходные/декодированные байты, их длина и кодированный буфер. Размер кодированного буфера получают через `fec_get_enc_msg_length`. |
| `_msg_len` | Длина сообщения для расчёта параметров выбранной схемы. |

- [`audio.dsp\fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L6804)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L6804):**

  ```lm2
  audio.dsp\liquid_dsp\fec_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [fec.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-573)

  Источник: [fec.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-572) · [liquid.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1837) · [LMX adapter: audio.lm2:6798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6798)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d1b3701805afb1b).

  <a id="reading-method-capi_5d1b3701805afb1b"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_create`](../../docs/core_catalog/bindings/audio.lm2#L12107)

  Создать object fec определенной схемы

  **Форма вызова [`fec_create`](../../docs/core_catalog/bindings/audio.lm2#L12107):**

  ```lm2
  audio.dsp\liquid_dsp\fec_create(input__scheme input__opts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object fec определенной схемы

  </details>

  **Реализация C:** [fec.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-473)

  Источник: [fec.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-470) · [liquid.h:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1822) · [LMX adapter: audio.lm2:12099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12099)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bdf7c1d348bc25c).

  <a id="reading-method-capi_5bdf7c1d348bc25c"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L12151)

  Декодируйте блок данных, используя схему fec

  **Форма вызова [`fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L12151):**

  ```lm2
  audio.dsp\liquid_dsp\fec_decode(input__q input__dec_msg_len input__msg_enc input__msg_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  декодировать блок данных, используя схему fec

  </details>

  **Реализация C:** [fec.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-682)

  Источник: [fec.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-677) · [liquid.h:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1856) · [LMX adapter: audio.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12140)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f24e237d3c5ebe4d).

  <a id="reading-method-capi_f24e237d3c5ebe4d"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L12160)

  Декодирование блока данных с использованием схемы fec (мягкое решение)

  **Форма вызова [`fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L12160):**

  ```lm2
  audio.dsp\liquid_dsp\fec_decode_soft(input__q input__dec_msg_len input__msg_enc input__msg_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  декодировать блок данных, используя схему fec

  </details>

  **Реализация C:** [fec.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-696)

  Источник: [fec.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-691) · [liquid.h:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1866) · [LMX adapter: audio.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12140)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_84b62893cded642d).

  <a id="reading-method-capi_84b62893cded642d"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6814)

  Уничтожить object fec, освободив всю внутреннюю memory

  **Форма вызова [`fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6814):**

  ```lm2
  audio.dsp\liquid_dsp\fec_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object фек

  </details>

  **Реализация C:** [fec.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-584)

  Источник: [fec.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-583) · [liquid.h:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1840) · [LMX adapter: audio.lm2:6808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6808)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f059c2ab505b6e49).

  <a id="reading-method-capi_f059c2ab505b6e49"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L12136)

  Закодируйте блок данных, используя схему fec

  **Форма вызова [`fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L12136):**

  ```lm2
  audio.dsp\liquid_dsp\fec_encode(input__q input__dec_msg_len input__msg_dec input__msg_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  закодировать блок данных, используя схему fec

  </details>

  **Реализация C:** [fec.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-668)

  Источник: [fec.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-663) · [liquid.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1846) · [LMX adapter: audio.lm2:12125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d82a9a040d9b68b).

  <a id="reading-method-capi_0d82a9a040d9b68b"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L12120)

  Возвращает длину закодированного сообщения, используя определенную схему исправления ошибок (объектно-независимый method).

  **Форма вызова [`fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L12120):**

  ```lm2
  audio.dsp\liquid_dsp\fec_get_enc_msg_length(input__scheme input__msg_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть длину закодированного сообщения, используя определенную схему исправления ошибок (объектно-независимый method)

  </details>

  **Реализация C:** [fec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-208)

  Источник: [fec.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-204) · [liquid.h:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1811) · [LMX adapter: audio.lm2:12112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12112)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d38a9f72772277e9).

  <a id="reading-method-capi_d38a9f72772277e9"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L6831)

  Получить теоретическую скорость конкретной схемы прямого исправления ошибок (объектно-независимый method).

  **Форма вызова [`fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L6831):**

  ```lm2
  audio.dsp\liquid_dsp\fec_get_rate(input__scheme)
  ```

  <a id="worked-capi_2291a0af825c61a3"></a>
  **Пример на LMX · `fec_get_rate`**

  Измерим отклонение результата `fec_get_rate` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\fec_get_rate(_scheme)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить теоретическую скорость конкретной схемы прямого исправления ошибок (объектно-независимый method)

  </details>

  **Реализация C:** [fec.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-400)

  Источник: [fec.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-398) · [liquid.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1818) · [LMX adapter: audio.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6825)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2291a0af825c61a3).

  <a id="reading-method-capi_2291a0af825c61a3"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_print`](../../docs/core_catalog/bindings/audio.lm2#L6820)

  Распечатать внутренние данные object fec на стандартный вывод

  **Форма вызова [`fec_print`](../../docs/core_catalog/bindings/audio.lm2#L6820):**

  ```lm2
  audio.dsp\liquid_dsp\fec_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать основные внутренние компоненты object fec

  </details>

  **Реализация C:** [fec.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-655)

  Источник: [fec.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-654) · [liquid.h:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1843) · [LMX adapter: audio.lm2:6808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6808)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41ed420371f001bf).

  <a id="reading-method-capi_41ed420371f001bf"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12094)

  Воссоздать object fec с новой схемой, соответствующим образом обрабатывая распределение и перераспределение внутренней memory.

  **Форма вызова [`fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12094):**

  ```lm2
  audio.dsp\liquid_dsp\fec_recreate(input__q input__scheme input__opts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать object fec

  </details>

  **Реализация C:** [fec.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-558)

  Источник: [fec.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-554) · [liquid.h:1828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1828) · [LMX adapter: audio.lm2:12084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12084)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cfb25ab10c572b99).

  <a id="reading-method-capi_cfb25ab10c572b99"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\hamming`](../../docs/core_catalog/bindings/audio.lm2#L30569)

  **Форма вызова [`hamming`](../../docs/core_catalog/bindings/audio.lm2#L30569):**

  ```lm2
  audio.dsp\liquid_dsp\hamming(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-377)

  Источник: [liquid.h:7977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7977) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545) · [windows.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3add4e1d7047eb2c).

  <a id="reading-method-capi_3add4e1d7047eb2c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-interleaver"></a>
### Перестановка данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_n`, `_depth` | Длина сообщения в байтах и глубина interleaver. |
| `_msg_dec`, `_msg_enc` | Исходная и переставленная последовательности; decode восстанавливает исходный порядок. |

- [`audio.dsp\interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L9486)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L9486):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object перемежителя

  </details>

  **Реализация C:** [interleaver.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-96)

  Источник: [interleaver.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-95) · [liquid.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1985) · [LMX adapter: audio.lm2:9480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9480)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_610b6fed08524617).

  <a id="reading-method-capi_610b6fed08524617"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L30960)

  Создайте перемежитель для заданного количества входных byte.

  **Форма вызова [`interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L30960):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_create(input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать перемежитель длиной _n входных/выходных byte

  </details>

  **Реализация C:** [interleaver.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-78)

  Источник: [interleaver.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-77) · [liquid.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1981) · [LMX adapter: audio.lm2:30954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30954)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04228a491edace77).

  <a id="reading-method-capi_04228a491edace77"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L16287)

  Выполнить обратный перемежитель (декодер)

  **Форма вызова [`interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L16287):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_decode(input__q input__msg_enc input__msg_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполнить обратный перемежитель (декодер)

  </details>

  **Реализация C:** [interleaver.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-173)

  Источник: [interleaver.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-169) · [liquid.h:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2016) · [LMX adapter: audio.lm2:16278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16278)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e4ada4eb1c6971b8).

  <a id="reading-method-capi_e4ada4eb1c6971b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L16295)

  Выполнить обратный перемежитель (декодер) для мягких bit.

  **Форма вызова [`interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L16295):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_decode_soft(input__q input__msg_enc input__msg_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполнить обратный перемежитель (декодер) для мягких bit

  </details>

  **Реализация C:** [interleaver.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-192)

  Источник: [interleaver.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-188) · [liquid.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2024) · [LMX adapter: audio.lm2:16278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16278)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6af190fd7c540e34).

  <a id="reading-method-capi_6af190fd7c540e34"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9496)

  Уничтожить object перемежителя

  **Форма вызова [`interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9496):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object перемежителя

  </details>

  **Реализация C:** [interleaver.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-106)

  Источник: [interleaver.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-105) · [liquid.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1988) · [LMX adapter: audio.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9490)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7c9881ccac8ed91b).

  <a id="reading-method-capi_7c9881ccac8ed91b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L16266)

  Выполнить прямой перемежитель (кодер)

  **Форма вызова [`interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L16266):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_encode(input__q input__msg_dec input__msg_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполнить прямой перемежитель (кодер)

  </details>

  **Реализация C:** [interleaver.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-135)

  Источник: [interleaver.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-131) · [liquid.h:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2000) · [LMX adapter: audio.lm2:16257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16257)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa1a362b0e349aed).

  <a id="reading-method-capi_fa1a362b0e349aed"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L16274)

  Выполнить прямой перемежитель (кодер) для мягких bit.

  **Форма вызова [`interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L16274):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_encode_soft(input__q input__msg_dec input__msg_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполнить прямой перемежитель (кодер) для мягких bit

  </details>

  **Реализация C:** [interleaver.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-154)

  Источник: [interleaver.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-150) · [liquid.h:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2008) · [LMX adapter: audio.lm2:16257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16257)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a530d36796692a45).

  <a id="reading-method-capi_a530d36796692a45"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L9502)

  Распечатать внутренние данные object перемежителя

  **Форма вызова [`interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L9502):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  внутреннее устройство перемежителя печати

  </details>

  **Реализация C:** [interleaver.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-114)

  Источник: [interleaver.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-113) · [liquid.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1991) · [LMX adapter: audio.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9490)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9b4c86f1513c64ad).

  <a id="reading-method-capi_9b4c86f1513c64ad"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L16308)

  Установить глубину (количество внутренних итераций)

  **Форма вызова [`interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L16308):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_set_depth(input__q input__depth)
  ```

  <a id="worked-capi_cbd8aa831ae1f199"></a>
  **Пример на LMX · `interleaver_set_depth`**

  Сверим ответ `interleaver_set_depth` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\interleaver_set_depth(_q _depth)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить глубину (количество внутренних итераций)

  </details>

  **Реализация C:** [interleaver.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-124)

  Источник: [interleaver.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=ru#line-123) · [liquid.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1994) · [LMX adapter: audio.lm2:16300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16300)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cbd8aa831ae1f199).

  <a id="reading-method-capi_cbd8aa831ae1f199"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-scramble"></a>
### Скремблирование

**Аргументы:** `_x`, `_len` — Массив и его длина в байтах; scramble/unscramble меняют его на месте. Для soft-формы массив содержит по восемь мягких битов на байт.

- [`audio.dsp\scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L21815)

  Скремблер данных: отбеливание последовательности данных

  **Форма вызова [`scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L21815):**

  ```lm2
  audio.dsp\liquid_dsp\scramble_data(input__x input__len)
  ```

  <a id="worked-capi_f1e6a776d07fe440"></a>
  **Пример на LMX · `scramble_data`**

  Посчитаем вызовы `scramble_data` при обработке очередного элемента.

  ```lm2
  if: hasItem
      audio.dsp\liquid_dsp\scramble_data(_x _len)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  скремблер данных

  </details>

  **Реализация C:** [scramble.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=ru#line-31)

  Источник: [scramble.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=ru#line-23) · [liquid.h:10564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10564) · [LMX adapter: audio.lm2:21808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21808)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f1e6a776d07fe440).

  <a id="reading-method-capi_f1e6a776d07fe440"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L21821)

  **Форма вызова [`unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L21821):**

  ```lm2
  audio.dsp\liquid_dsp\unscramble_data(input__x input__len)
  ```

  **Реализация C:** [scramble.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=ru#line-53)

  Источник: [liquid.h:10566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10566) · [LMX adapter: audio.lm2:21808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21808)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20f314a80ae74dd1).

  <a id="reading-method-capi_20f314a80ae74dd1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L21828)

  расшифровать программные bit _n : исходная длина сообщения (в byte)

  **Форма вызова [`unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L21828):**

  ```lm2
  audio.dsp\liquid_dsp\unscramble_data_soft(input__x input__len)
  ```

  **Реализация C:** [scramble.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=ru#line-63)

  Источник: [scramble.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=ru#line-60) · [liquid.h:10567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10567) · [LMX adapter: audio.lm2:21808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21808)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a20330cccd200659).

  <a id="reading-method-capi_a20330cccd200659"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
