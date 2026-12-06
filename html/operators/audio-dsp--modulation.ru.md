# Модуляция и демодуляция

Модуляция и демодуляция — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Модулятор переводит символы в отсчёты сигнала, демодулятор оценивает символы по принятым отсчётам. Выберите схему и её параметры при создании объекта; отдельные методы возвращают жёсткое решение или мягкую информацию для декодера.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-modulation"></a>
## Модуляция и демодуляция

Преобразование символов в сигнал и восстановление символов из принятого сигнала.


<a id="family-dsp-amp"></a>
### Амплитудная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_mod_index`, `_type`, `_suppressed_carrier` | Глубина и вид AM, признак подавленной несущей. |
| `_x`, `_y`, `_m`, `_r`, `_s`, `_n` | Вещественное сообщение и комплексный радиосигнал; modulate преобразует сообщение в сигнал, demodulate — обратно. Блочная форма обрабатывает `_n` отсчётов. |

- [`audio\dsp\ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L22716)

  create ampmodem object _m : modulation index

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_create(_mod_index := input__mod_index; _type := input__type; _suppressed_carrier := input__suppressed_carrier)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ampmodem.c:62](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/ampmodem.c#L62) · [liquid.h:9398](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_139486954512c78d).

- [`audio\dsp\ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L12290)

  demodulate a single sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_demodulate(_q := input__q; _y := input__y; _x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9430) · [liquid.h:9440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9440)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c13b5ccedf90001).

- [`audio\dsp\ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L12322)

  demodulate a block of samples

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_demodulate_block(_q := input__q; _r := input__r; _n := input__n; _m := input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9433) · [liquid.h:9440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9440)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_09ca18d94be0d631).

- [`audio\dsp\ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4106)

  destroy ampmodem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9406) · [liquid.h:9440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9440)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_281e4a0ccf8fd766).

- [`audio\dsp\ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L4128)

  get delay from demodulation operation

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_get_delay_demod(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9418](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9418) · [liquid.h:9440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9440)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b37a6f396596c8e9).

- [`audio\dsp\ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L4134)

  get delay from modulation operation

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_get_delay_mod(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ampmodem.c:163](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/ampmodem.c#L163) · [liquid.h:9415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abf1ece6d24e7bbf).

- [`audio\dsp\ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L12305)

  modulate a single sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_modulate(_q := input__q; _x := input__x; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9421](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9421) · [liquid.h:9440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9440)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b6ff0e259a0e182).

- [`audio\dsp\ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L12339)

  modulate block of samples

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_modulate_block(_q := input__q; _m := input__m; _n := input__n; _s := input__s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9424](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9424) · [liquid.h:9440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9440)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80a5fd5507f6e4c2).

- [`audio\dsp\ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L4112)

  print ampmodem object internals

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9409) · [liquid.h:9440](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9440)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe0f4a891fe3bcbd).

- [`audio\dsp\ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L4118)

  reset ampmodem object state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ampmodem.c:152](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/ampmodem.c#L152) · [liquid.h:9412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9412)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bd391248d4c8e63).

<a id="family-dsp-cpfsk"></a>
### Частотная модуляция с непрерывной фазой

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_bps`, `_h`, `_k`, `_m`, `_beta`, `_type`, `_BT` | Битов на символ, индекс CPFSK, отсчётов на символ, задержка фильтра в символах, roll-off/форма импульса; `_BT` — bandwidth–time для MSK. |
| `_s`, `_y` | Номер символа и буфер из `_k` отсчётов: модулятор записывает буфер, демодулятор читает его. |

- [`audio\dsp\cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L4755)

  Copy object including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9163](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9163) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f4902a0d0dc6b41).

- [`audio\dsp\cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L27900)

  create demodulator object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_create(_bps := input__bps; _h := input__h; _k := input__k; _m := input__m; _beta := input__beta; _type := input__type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9137](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9137) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27c9c80170c06d99).

- [`audio\dsp\cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L28691)

  create demodulator object for Gauss minimum-shift keying

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_create_gmsk(_k := input__k; _m := input__m; _BT := input__BT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9155) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c935f9cfcfe21f53).

- [`audio\dsp\cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30180)

  create demodulator object for minimum-shift keying

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_create_msk(_k := input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9151](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9151) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d33be1a9f9b12491).

- [`audio\dsp\cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L13144)

  demodulate array of samples, assuming perfect timing

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_demodulate(_q := input__q; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9193) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f3e3a499f10e5b9).

- [`audio\dsp\cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4781)

  Destroy demodulator object, freeing all internal memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9166](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9166) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38e41cd66df0446c).

- [`audio\dsp\cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L4765)

  Get demodulator's bandwidth parameter

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_beta(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9187](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9187) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d9b4ceed7cbc221).

- [`audio\dsp\cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L4809)

  Get demodulator's number of bits per symbol

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_bits_per_symbol(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9175](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9175) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e668fef98039cb73).

- [`audio\dsp\cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L4815)

  Get demodulator's transmit delay [symbols]

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_delay(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9184](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9184) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67782624d714f2ed).

- [`audio\dsp\cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L4771)

  Get demodulator's modulation index

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_modulation_index(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9178](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9178) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_969ae99e8f8c75fd).

- [`audio\dsp\cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L4821)

  Get demodulator's number of samples per symbol

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_samples_per_symbol(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9181](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9181) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7784b651f64e4b30).

- [`audio\dsp\cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L4787)

  Get demodulator's filter type

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_type(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9190](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9190) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd2d8ec9df8a8d54).

- [`audio\dsp\cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L4793)

  Print demodulator object internals

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9169](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9169) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b768c5e332278db0).

- [`audio\dsp\cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L4799)

  Reset object's internal state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9172](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9172) · [liquid.h:9202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6958935199a92321).

- [`audio\dsp\cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L4832)

  Copy object including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9085](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9085) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58fd78e19f5716fc).

- [`audio\dsp\cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L27920)

  create cpfskmod object (frequency modulator)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_create(_bps := input__bps; _h := input__h; _k := input__k; _m := input__m; _beta := input__beta; _type := input__type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9059](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9059) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dae47f687923641e).

- [`audio\dsp\cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L28705)

  create modulator object for Gauss minimum-shift keying

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_create_gmsk(_k := input__k; _m := input__m; _BT := input__BT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9077) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87cb9075ffeac966).

- [`audio\dsp\cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30190)

  create modulator object for minimum-shift keying

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_create_msk(_k := input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9073](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9073) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_05f47a21751bba6d).

- [`audio\dsp\cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4858)

  Destroy modulator object, freeing all allocate memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9088](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9088) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e76e97f54fafde2).

- [`audio\dsp\cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L4842)

  Get modulator's bandwidth parameter

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_beta(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9109](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9109) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e70dc2693cbdbb81).

- [`audio\dsp\cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L4886)

  Get modulator's number of bits per symbol

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_bits_per_symbol(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9097](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9097) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4bf516c31305359).

- [`audio\dsp\cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L4892)

  Get modulator's filter delay [symbols]

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_delay(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9106](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9106) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d178a413be2620e2).

- [`audio\dsp\cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L4848)

  Get modulator's modulation index

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_modulation_index(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9100) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9011bd0452021895).

- [`audio\dsp\cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L4898)

  Get modulator's number of samples per symbol

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_samples_per_symbol(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9103](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9103) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5b4fdbf0442c6af).

- [`audio\dsp\cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L4864)

  Get modulator's filter type

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_type(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9112) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c2f8d9054ee36e6).

- [`audio\dsp\cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L13160)

  Modulate an input symbol into a series of output samples, taking into account the current state of the modulator's internal filter

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_modulate(_q := input__q; _s := input__s; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9115](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9115) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f73ec413fdfb17cc).

- [`audio\dsp\cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L4870)

  Print modulator status to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9091](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9091) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40c82a3188734eea).

- [`audio\dsp\cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L4876)

  Reset internal state of modulator object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9094](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9094) · [liquid.h:9125](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d30d828925a7b5e).

<a id="family-dsp-freq"></a>
### Частотная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_kf` | Коэффициент частотной девиации FM. |
| `_m`, `_s`, `_r`, `_n` | Вещественное сообщение и комплексный сигнал; направление зависит от modulate/demodulate, блок содержит `_n` отсчётов. |

- [`audio\dsp\freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L11546)

  Create freqdem object (frequency demodulator)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_create(_kf := input__kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9340](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9340) · [liquid.h:9372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0dffa157386e035c).

- [`audio\dsp\freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16595)

  Demodulate complex input sample and resulting real-valued

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_demodulate(_q := input__q; _r := input__r; _m := input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9353) · [liquid.h:9372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5d9f7726bb978e4).

- [`audio\dsp\freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L16612)

  Demodulate block of samples

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_demodulate_block(_q := input__q; _r := input__r; _n := input__n; _m := input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9361) · [liquid.h:9372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bac74f668d6cd215).

- [`audio\dsp\freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6859)

  Destroy freqdem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9344](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9344) · [liquid.h:9372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1eaf7090f3e0cf7a).

- [`audio\dsp\freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L6865)

  Print freqdem object internals

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9347](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9347) · [liquid.h:9372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e4d6576c3f7fbd8).

- [`audio\dsp\freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L6871)

  Reset object's internal state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9350](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9350) · [liquid.h:9372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c74bdcb6b15d7c08).

- [`audio\dsp\freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L11556)

  Create freqmod object with a particular modulation factor

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_create(_kf := input__kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9290](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9290) · [liquid.h:9323](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_00122604a0e08ced).

- [`audio\dsp\freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6882)

  Destroy freqmod object, freeing all internal memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9294) · [liquid.h:9323](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c24d46afce472de).

- [`audio\dsp\freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16627)

  Modulate single sample, producing single output sample at complex baseband.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_modulate(_q := input__q; _m := input__m; _s := input__s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9303](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9303) · [liquid.h:9323](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b5a012c76de1576).

- [`audio\dsp\freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L16644)

  Modulate block of samples

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_modulate_block(_q := input__q; _m := input__m; _n := input__n; _s := input__s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9312](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9312) · [liquid.h:9323](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf09c1ed929e972e).

- [`audio\dsp\freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L6888)

  Print freqmod object internals to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9297](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9297) · [liquid.h:9323](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80620b9cf57ebf31).

- [`audio\dsp\freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L6894)

  Reset object's internal state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9300](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9300) · [liquid.h:9323](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce65cfc9cc43ca5c).

<a id="family-dsp-fsk"></a>
### Частотная манипуляция FSK

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_k`, `_bandwidth` | Битов на FSK-символ, отсчётов на символ и полоса относительно частоты дискретизации. |
| `_s`, `_buf`, `_buf_len` | Номер символа, буфер отсчётов и его длина; модуляция записывает сигнал, демодуляция читает его. |
| `_header`, `_payload`, `_payload_len` | Байты заголовка, полезные данные и их длина в байтах для кадра. |
| `_callback`, `_userdata` | Callback приёма кадра и пользовательские данные. |

- [`audio\dsp\fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L6905)

  Copy object recursively including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskdem.c:138](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskdem.c#L138) · [liquid.h:9249](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9249)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_622cd088c85a8e05).

- [`audio\dsp\fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L28761)

  create fskdem object (frequency demodulator)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_create(_m := input__m; _k := input__k; _bandwidth := input__bandwidth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskdem.c:52](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskdem.c#L52) · [liquid.h:9241](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9241)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7925969c9f48e6d5).

- [`audio\dsp\fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16657)

  demodulate symbol, assuming perfect symbol timing

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_demodulate(_q := input__q; _buf := input__buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9261) · [liquid.h:9264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_706f63ffdd3943c5).

- [`audio\dsp\fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6925)

  destroy fskdem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskdem.c:165](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskdem.c#L165) · [liquid.h:9252](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9252)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3dde1a1e7eea2bfd).

- [`audio\dsp\fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L6915)

  get demodulator frequency error

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_get_frequency_error(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskdem.c:237](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskdem.c#L237) · [liquid.h:9267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d0d80242dbb1349).

- [`audio\dsp\fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L16672)

  get energy for a particular symbol within a certain range

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_get_symbol_energy(_q := input__q; _s := input__s; _range := input__range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskdem.c:258](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskdem.c#L258) · [liquid.h:9270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9270)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a96ed6c912db063).

- [`audio\dsp\fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L6931)

  print fskdem object internals

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskdem.c:179](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskdem.c#L179) · [liquid.h:9255](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9255)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3591d130bdef4276).

- [`audio\dsp\fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L6937)

  Reset object's internal state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskdem.c:190](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskdem.c#L190) · [liquid.h:9258](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9258)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9df9fc4ae2551df3).

- [`audio\dsp\fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L16689)

  Assemble payload for FSK frame

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_assemble(_q := input__q; _header := input__header; _payload := input__payload; _payload_len := input__payload_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframegen.c:213](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframegen.c#L213) · [liquid.h:6426](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6426)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b5f72b2bd2b80fb).

- [`audio\dsp\fskframegen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59ff1994caa455be)

  Create M-FSK frame generator

  **Форма вызова:** C99 f() does not establish the argument contract

  Источник: [liquid.h:6414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6414) · [liquid.h:6415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59ff1994caa455be).

- [`audio\dsp\fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6948)

  Destroy FSK frame generator, freeing all internal memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframegen.c:148](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframegen.c#L148) · [liquid.h:6417](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6417)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_750b09b06ca5fc38).

- [`audio\dsp\fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L6970)

  Get length of assembled frame (number of samples)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_getframelen(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframegen.c:269](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframegen.c#L269) · [liquid.h:6436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6436)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0401516ed6cbcebc).

- [`audio\dsp\fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L6954)

  Print FSK frame generator internals to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframegen.c:189](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframegen.c#L189) · [liquid.h:6420](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1aacaaf67c9c1ae7).

- [`audio\dsp\fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L6960)

  Reset FSK frame generator

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframegen.c:173](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframegen.c#L173) · [liquid.h:6423](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6423)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61940779ed1d3e6e).

- [`audio\dsp\fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L16704)

  Write a block of samples to an output buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_write_samples(_q := input__q; _buf := input__buf; _buf_len := input__buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6439](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6439) · [liquid.h:6443](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38c78fbfe551f158).

- [`audio\dsp\fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L16568)

  Create M-FSK frame synchronizer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_create(_callback := input__callback; _userdata := input__userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframesync.c:109](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframesync.c#L109) · [liquid.h:6451](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6451)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1058dee517dd5ef2).

- [`audio\dsp\fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L6981)

  Disable debugging for frame synchronizer object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_debug_disable(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6481](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6481) · [liquid.h:6482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6482)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e3118e2e03fd62b).

- [`audio\dsp\fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L6987)

  Enable debugging for frame synchronizer object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_debug_enable(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6478](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6478) · [liquid.h:6479](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6479)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41ccb125be18de6b).

- [`audio\dsp\fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L16730)

  Export debugging info for frame synchronizer object to file

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_debug_export(_q := input__q; _filename := input__filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6484) · [liquid.h:6485](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6485)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76b2cca2f678b4c2).

- [`audio\dsp\fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6993)

  Destroy frame synchronizer object, freeing all internal memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframesync.c:203](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframesync.c#L203) · [liquid.h:6457](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6457)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33e1b24d9239cfd6).

- [`audio\dsp\fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L16717)

  Run frame synchronizer on single input sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_execute(_q := input__q; _x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6466](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6466) · [liquid.h:6467](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6467)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7712dd272a683a2f).

- [`audio\dsp\fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16745)

  Run frame synchronizer on a block of samples

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_execute_block(_q := input__q; _buf := input__buf; _buf_len := input__buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6470](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6470) · [liquid.h:6474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6474)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bec6104d83ef0b41).

- [`audio\dsp\fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L6999)

  Print frame synchronizer to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframesync.c:246](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframesync.c#L246) · [liquid.h:6460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_43f323c882eaf471).

- [`audio\dsp\fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L7005)

  Reset FSK frame synchronizer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskframesync.c:270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/fskframesync.c#L270) · [liquid.h:6463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_886c5149d9c1038b).

- [`audio\dsp\fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L7016)

  Copy object recursively including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskmod.c:81](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskmod.c#L81) · [liquid.h:9216](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9216)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5eda874121e240a).

- [`audio\dsp\fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L28775)

  Create fskmod object (frequency modulator)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_create(_m := input__m; _k := input__k; _bandwidth := input__bandwidth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskmod.c:44](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskmod.c#L44) · [liquid.h:9208](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9208)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5e58f017237de78).

- [`audio\dsp\fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7026)

  Destroy fskmod object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskmod.c:99](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskmod.c#L99) · [liquid.h:9219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9219)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58821b269629ce29).

- [`audio\dsp\fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16760)

  Modulate a single input sample to an output buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_modulate(_q := input__q; _s := input__s; _buf := input__buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9228](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9228) · [liquid.h:9232](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9232)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fc3d8b72a9fe1f08).

- [`audio\dsp\fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L7032)

  Print fskmod object internals to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskmod.c:110](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskmod.c#L110) · [liquid.h:9222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9222)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff2a5c1cdb0eb7a0).

- [`audio\dsp\fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L7038)

  Reset object's internal state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [fskmod.c:121](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/fskmod.c#L121) · [liquid.h:9225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9225)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1253dfe7552cafbb).

<a id="family-dsp-gmsk"></a>
### Модуляция GMSK

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_k`, `_m`, `_BT` | Отсчётов на символ, задержка фильтра в символах и bandwidth–time Gaussian-фильтра. |
| `_sym`, `_y`, `_buf`, `_len`, `_buf_len`, `_x` | Символ/отсчёты и длина обрабатываемого блока; передающая сторона записывает сигнал, принимающая читает его. |
| `_header`, `_payload`, `_payload_len`, `_check`, `_fec0`, `_fec1` | Заголовок, полезные байты, их длина, проверка целостности и два уровня FEC. |
| `_callback`, `_userdata` | Callback принятого кадра и пользовательские данные. |

- [`audio\dsp\gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L7072)

  Copy object recursively including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskdem.c:120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/gmskdem.c#L120) · [liquid.h:9015](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9015)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eea7e3f1e55aa7c3).

- [`audio\dsp\gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L28719)

  create gmskdem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_create(_k := input__k; _m := input__m; _BT := input__BT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskdem.c:65](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/gmskdem.c#L65) · [liquid.h:9008](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9008)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d846fb764d2ed775).

- [`audio\dsp\gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16885)

  demodulate symbol, assuming perfect symbol timing _buf : input sample buffer, [size: _k x 1]

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_demodulate(_q := input__q; _y := input__y; _sym := input__sym)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9030](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9030) · [liquid.h:9034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_012e177dcf62245e).

- [`audio\dsp\gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7082)

  Destroy demodulator, freeing all internal memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9018](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9018) · [liquid.h:9019](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9019)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_065cde7b6308709d).

- [`audio\dsp\gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L7088)

  Print demodulator object to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9021](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9021) · [liquid.h:9022](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9022)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1c836cf972355ed).

- [`audio\dsp\gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L7094)

  Reset demodulator object's internal state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:9024](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9024) · [liquid.h:9025](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9025)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_526a8f895980b13b).

- [`audio\dsp\gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L16870)

  Set demodulator equalization bandwidth

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_set_eq_bw(_q := input__q; _bw := input__bw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskdem.c:203](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/gmskdem.c#L203) · [liquid.h:9027](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9027)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db4ae6cb40212a90).

- [`audio\dsp\gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L16908)

  assemble frame

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_assemble(_q := input__q; _header := input__header; _payload := input__payload; _payload_len := input__payload_len; _check := input__check; _fec0 := input__fec0; _fec1 := input__fec1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframegen.c:254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframegen.c#L254) · [liquid.h:6508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6508)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0799bb3715d2fca).

- [`audio\dsp\gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L16960)

  assemble default frame with a particular size payload

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_assemble_default(_q := input__q; _payload_len := input__payload_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframegen.c:312](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframegen.c#L312) · [liquid.h:6515](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6515)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76ceaa09311055a4).

- [`audio\dsp\gmskframegen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f3abeb49679e027)

  create default GMSK frame generator (k=2, m=3, BT=0.5)

  **Форма вызова:** C99 f() does not establish the argument contract

  Источник: [liquid.h:6501](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6501) · [liquid.h:6502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6502)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f3abeb49679e027).

- [`audio\dsp\gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L28733)

  create GMSK frame generator with specific parameters

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_create_set(_k := input__k; _m := input__m; _BT := input__BT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframegen.c:92](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframegen.c#L92) · [liquid.h:6494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6494)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac0aaa6ba580a1d7).

- [`audio\dsp\gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7105)

  destroy gmskframegen object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframegen.c:156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframegen.c#L156) · [liquid.h:6503](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6503)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70fb6f93e7dc9835).

- [`audio\dsp\gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L7133)

  get frame length (number of samples)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_getframelen(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframegen.c:320](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframegen.c#L320) · [liquid.h:6518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6518)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f204da8518f14a33).

- [`audio\dsp\gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L7111)

  is frame assembled?

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_is_assembled(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframegen.c:198](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframegen.c#L198) · [liquid.h:6504](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6504)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c2562a74acaf294).

- [`audio\dsp\gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L7117)

  print gmskframegen object internals

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframegen.c:204](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframegen.c#L204) · [liquid.h:6505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6505)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33f7985eda517d61).

- [`audio\dsp\gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L7123)

  reset frame generator object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframegen.c:182](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframegen.c#L182) · [liquid.h:6507](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1b2148ec1f6818c).

- [`audio\dsp\gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L16948)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_set_header_len(_q := input__q; _len := input__len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6506](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6506)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81512ca5844a9ef6).

- [`audio\dsp\gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L16936)

  write samples of assembled frame

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_write(_q := input__q; _buf := input__buf; _buf_len := input__buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6520](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6520) · [liquid.h:6524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3399d03ad817588e).

- [`audio\dsp\gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L16921)

  write samples of assembled frame

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_write_samples(_q := input__q; _buf := input__buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6528](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6528) · [liquid.h:6531](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6531)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5106bbbb897c457c).

- [`audio\dsp\gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L16580)

  create GMSK frame synchronizer with default parameters (k=2, m=3, BT=0.5)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_create(_callback := input__callback; _userdata := input__userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:239](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L239) · [liquid.h:6554](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6554)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7aedd216866501e8).

- [`audio\dsp\gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L28794)

  create GMSK frame synchronizer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_create_set(_k := input__k; _m := input__m; _BT := input__BT; _callback := input__callback; _userdata := input__userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:141](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L141) · [liquid.h:6543](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6543)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21cb6a1f4e79938e).

- [`audio\dsp\gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L7154)

  DEPRECATED

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_debug_disable(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L403) · [liquid.h:6574](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6574)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da135845217696d8).

- [`audio\dsp\gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L7160)

  debug methods

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_debug_enable(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:397](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L397) · [liquid.h:6571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b6729ad14dc86ca).

- [`audio\dsp\gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L16973)

  DEPRECATED

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_debug_print(_q := input__q; _filename := input__filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L409) · [liquid.h:6576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f6a51d5e1e13d27).

- [`audio\dsp\gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7166)

  destroy frame synchronizer object, freeing all internal memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:248](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L248) · [liquid.h:6559](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6559)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c0f1489aba3a570).

- [`audio\dsp\gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L16987)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_execute(_q := input__q; _x := input__x; _n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6564](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6564)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c956ac51f023f89).

- [`audio\dsp\gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L7144)

  retrieve frame data statistics

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_get_framedatastats(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:391](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L391) · [liquid.h:6569](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6569)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5eca6a9372a7e2c1).

- [`audio\dsp\gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L7171)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_is_frame_open(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97647a3b7ebbd1fa).

- [`audio\dsp\gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L7177)

  print frame synchronizer object internals

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L281) · [liquid.h:6560](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6560)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6716143921496b60).

- [`audio\dsp\gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L7183)

  reset frame synchronizer object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:313](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L313) · [liquid.h:6562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6562)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_68b1f952f3d55744).

- [`audio\dsp\gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L7189)

  frame data statistics

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_reset_framedatastats(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskframesync.c:385](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/gmskframesync.c#L385) · [liquid.h:6567](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_588880cf1ee096f6).

- [`audio\dsp\gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L16999)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_set_header_len(_q := input__q; _len := input__len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:6561](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6561)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01bcb10392cc6ea9).

- [`audio\dsp\gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L7200)

  Copy object recursively including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskmod.c:88](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/gmskmod.c#L88) · [liquid.h:8984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e431f1d2414b08ed).

- [`audio\dsp\gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L28747)

  Create gmskmod object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_create(_k := input__k; _m := input__m; _BT := input__BT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gmskmod.c:46](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/gmskmod.c#L46) · [liquid.h:8976](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8976)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60a9a9951fd2476c).

- [`audio\dsp\gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7210)

  Destroy modulator, freeing all internal memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8987](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8987) · [liquid.h:8988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8988)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8fc51da3a7ce5616).

- [`audio\dsp\gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L17014)

  Modulate a single sample to an output buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_modulate(_q := input__q; _sym := input__sym; _buf := input__buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8996](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8996) · [liquid.h:9000](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L9000)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63f0a797e52cf8a2).

- [`audio\dsp\gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L7216)

  Print modulator object to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8990) · [liquid.h:8991](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8991)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e7897ee0e70e9e0).

- [`audio\dsp\gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L7222)

  Reset modulator object's internal state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8993](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8993) · [liquid.h:8994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8994)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_beaa10a5497d5322).

<a id="family-dsp-modem"></a>
### Символьная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ms`, `_scheme`, `_table`, `_M` | Схема модуляции либо таблица из `_M` комплексных точек созвездия. |
| `_s`, `_x`, `_y` | Целочисленный номер символа и комплексный отсчёт: modulate создаёт отсчёт, demodulate восстанавливает номер. |
| `_soft_bits`, `_x_hat` | Мягкие решения по битам и оценка ближайшей точки созвездия. |

- [`audio\dsp\liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L8159)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_apsk(_ms := input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8812](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8812)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d24aafb8d3c6848d).

- [`audio\dsp\liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L8164)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_ask(_ms := input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8810](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8810)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_342a8e661d3c74ff).

- [`audio\dsp\liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L8169)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_dpsk(_ms := input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8809](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8809)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7cf18222d4440b7e).

- [`audio\dsp\liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L8175)

  query basic modulation types

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_psk(_ms := input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [modem_utilities.c:145](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L145) · [liquid.h:8807](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8807)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d52bd1f818c3b6eb).

- [`audio\dsp\liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L8180)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_qam(_ms := input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8811](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8811)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce1f15d7a7e72d1a).

- [`audio\dsp\modem_copy`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77bf02802b8b9abe)

  Copy object including all internal objects and state

  **Форма вызова:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Источник: [liquid.h:8891](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8891) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77bf02802b8b9abe).

- [`audio\dsp\modem_create`](../../docs/core_catalog/bindings/audio.lm2#L8191)

  Linear modulator/demodulator (modem) object FIXME: need to point both modem and modemcf pointers to same struct typedef struct MODEM(_s) * MODEM(); Create digital modem object with a particular scheme

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_create(_scheme := input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [modem.shim.c:23](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem.shim.c#L23) · [liquid.h:8869](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8869)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_501f80ed3116228c).

- [`audio\dsp\modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L24594)

  Create linear digital modem object with arbitrary constellation points defined by an external table of symbols. Sample points are provided as complex float pairs and converted internally if needed.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_create_arbitrary(_table := input__table; _M := input__M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8877](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8877) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90869a3fbfbde8db).

- [`audio\dsp\modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L18711)

  Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it. The output is a hard decision value on the input sample. This is performed efficiently by taking advantage of symmetry on most modulation types. For example, square and rectangular quadrature amplitude modulation with gray coding can use a bisection search independently on its in-phase and quadrature channels. Arbitrary modulation schemes are relatively slow, however, for large modulation types as the demodulator must compute the distance between the received sample and all possible symbols to derive the optimal symbol.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_demodulate(_q := input__q; _x := input__x; _s := input__s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8922) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_467b1f29062f8975).

- [`audio\dsp\modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L18693)

  Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output. Similarly to the hard-decision demodulation method, this is computed efficiently for most modulation types.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_demodulate_soft(_q := input__q; _x := input__x; _s := input__s; _soft_bits := input__soft_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8941](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8941) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21b7cd0b374f6266).

- [`audio\dsp\modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8044)

  Destroy modem object, freeing all allocated memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8894](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8894) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_465f79a034fa581a).

- [`audio\dsp\modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L8073)

  Get number of bits per symbol (bps) of modem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_bps(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8908](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8908) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a821eb9b41dec5bd).

- [`audio\dsp\modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L8028)

  Get demodulator error vector magnitude

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_demodulator_evm(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8961](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8961) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5090fc03d6a72edd).

- [`audio\dsp\modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L8034)

  Get demodulator phase error

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_demodulator_phase_error(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8958](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8958) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7aa78a2832133a0d).

- [`audio\dsp\modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L18737)

  Get demodulator's estimated transmit sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_demodulator_sample(_q := input__q; _x_hat := input__x_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8954) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4688b16d6707063).

- [`audio\dsp\modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L8018)

  Get modulation scheme of modem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_scheme(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8911](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8911) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49f5783098ffafa6).

- [`audio\dsp\modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L18752)

  Modulate input symbol (bits) and generate output complex sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_modulate(_q := input__q; _s := input__s; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8914) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aff1eeada5c50392).

- [`audio\dsp\modem_print`](../../docs/core_catalog/bindings/audio.lm2#L8050)

  Print modem status to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8897](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8897) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c82f05011a439d2).

- [`audio\dsp\modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18724)

  Recreate modulation scheme, re-allocating memory as necessary

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_recreate(_q := input__q; _scheme := input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8885](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8885) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_641a4190453d0cf3).

- [`audio\dsp\modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8057)

  Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modem_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8900](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8900) · [liquid.h:8966](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d01ab6582b620db).

- [`audio\dsp\modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8084)

  Copy object including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8891](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8891) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_092d0f6edb0b93b9).

- [`audio\dsp\modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8202)

  Linear modulator/demodulator (modem) object FIXME: need to point both modem and modemcf pointers to same struct typedef struct MODEM(_s) * MODEM(); Create digital modem object with a particular scheme

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_create(_scheme := input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8869](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8869) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8081a0747d7f5a56).

- [`audio\dsp\modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L24607)

  Create linear digital modem object with arbitrary constellation points defined by an external table of symbols. Sample points are provided as complex float pairs and converted internally if needed.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_create_arbitrary(_table := input__table; _M := input__M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8877](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8877) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11f98708d6cac3e8).

- [`audio\dsp\modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L18788)

  Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it. The output is a hard decision value on the input sample. This is performed efficiently by taking advantage of symmetry on most modulation types. For example, square and rectangular quadrature amplitude modulation with gray coding can use a bisection search independently on its in-phase and quadrature channels. Arbitrary modulation schemes are relatively slow, however, for large modulation types as the demodulator must compute the distance between the received sample and all possible symbols to derive the optimal symbol.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_demodulate(_q := input__q; _x := input__x; _s := input__s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8922) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97703d564adb2b09).

- [`audio\dsp\modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L18770)

  Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output. Similarly to the hard-decision demodulation method, this is computed efficiently for most modulation types.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_demodulate_soft(_q := input__q; _x := input__x; _s := input__s; _soft_bits := input__soft_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8941](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8941) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_233bfe7316b08a7f).

- [`audio\dsp\modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8120)

  Destroy modem object, freeing all allocated memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8894](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8894) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_960e8ad2d18e71e3).

- [`audio\dsp\modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L8149)

  Get number of bits per symbol (bps) of modem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_bps(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8908](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8908) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e19bca473a17a08a).

- [`audio\dsp\modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L8104)

  Get demodulator error vector magnitude

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_demodulator_evm(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8961](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8961) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_871b86e05993e54a).

- [`audio\dsp\modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L8110)

  Get demodulator phase error

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_demodulator_phase_error(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8958](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8958) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8690fc66cd27d71e).

- [`audio\dsp\modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L18814)

  Get demodulator's estimated transmit sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_demodulator_sample(_q := input__q; _x_hat := input__x_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8954) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eab5b8ad7cecb171).

- [`audio\dsp\modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L8094)

  Get modulation scheme of modem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_scheme(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8911](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8911) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d88c436978ad40d3).

- [`audio\dsp\modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L18829)

  Modulate input symbol (bits) and generate output complex sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_modulate(_q := input__q; _s := input__s; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8914) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b422854f6e04eff).

- [`audio\dsp\modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8126)

  Print modem status to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8897](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8897) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f714d38b2542c17).

- [`audio\dsp\modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18801)

  Recreate modulation scheme, re-allocating memory as necessary

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_recreate(_q := input__q; _scheme := input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8885](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8885) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3aa22456b1302e5).

- [`audio\dsp\modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8133)

  Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8900](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8900) · [liquid.h:8965](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1be1760d240694ce).

<a id="family-dsp-detector"></a>
### Обнаружение и синхронизация последовательности

| Аргументы | Назначение и использование |
| --- | --- |
| `_sequence`, `_sequence_len`, `_seq`, `_seq_len` | Известная последовательность символов/отсчётов и её длина. |
| `_k`, `_m`, `_beta`, `_bps`, `_h`, `_type`, `_ftype`, `_cpfsk_type` | Параметры формирования эталона: отсчёты на символ, задержка, roll-off, разрядность и тип модуляции. |
| `_callback`, `_context` | Callback обнаружения и пользовательские данные. |

- [`audio\dsp\qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L18577)

  create detector from sequence of CP-FSK symbols (assuming one bit/symbol)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_create_cpfsk(_sequence := input__sequence; _sequence_len := input__sequence_len; _bps := input__bps; _h := input__h; _k := input__k; _m := input__m; _beta := input__beta; _type := input__type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:7046](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7046) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4883924e8ef4a03).

- [`audio\dsp\qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L18510)

  create detector from sequence of GMSK symbols

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_create_gmsk(_sequence := input__sequence; _sequence_len := input__sequence_len; _k := input__k; _m := input__m; _beta := input__beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:7034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7034) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dca768f913b14233).

- [`audio\dsp\qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L18472)

  create detector with sequence of CP-FSK symbols

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_create_cpfsk(_seq := input__seq; _seq_len := input__seq_len; _ftype := input__ftype; _bps := input__bps; _h := input__h; _k := input__k; _m := input__m; _beta := input__beta; _cpfsk_type := input__cpfsk_type; _callback := input__callback; _context := input__context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:7177](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7177) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40167cdf59b63cd4).

<a id="family-dsp-packet"></a>
### Пакеты и кодирование полезных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload`, `_payload_len` | Полезные данные и размер в байтах; encode читает их, decode восстанавливает. |
| `_frame`, `_syms`, `_bits`, `_symbol` | Кодированный кадр, массив символов или биты для выбранного этапа обработки. |
| `_check`, `_fec0`, `_fec1`, `_ms` | Проверка целостности, внутреннее/внешнее FEC и схема модуляции. |

- [`audio\dsp\qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L20149)

  Configure object with particular parameters LIQUID_FEC_GOLAY2412

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_configure(_q := input__q; _payload_len := input__payload_len; _check := input__check; _fec0 := input__fec0; _fec1 := input__fec1; _ms := input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5844](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5844) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59a99334ae7e0444).

- [`audio\dsp\qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L9304)

  Copy object including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5832](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5832) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2421f8edd7f1d401).

- [`audio\dsp\qpacketmodem_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e419a2780e328a3)

  **Форма вызова:** C99 f() does not establish the argument contract

  Источник: [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e419a2780e328a3).

- [`audio\dsp\qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L20119)

  decode packet from modulated frame samples, returning flag if CRC passed using hard-decision decoding _return : flag indicating if data integrity check passed

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode(_q := input__q; _frame := input__frame; _payload := input__payload)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5918](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5918) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_064824e0a5f84d5b).

- [`audio\dsp\qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L20074)

  decode packet from demodulated frame bits (soft-decision decoding)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_bits(_q := input__q; _bits := input__bits; _payload := input__payload)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5902](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5902) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_185ca446fc739c06).

- [`audio\dsp\qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L20128)

  decode packet from modulated frame samples, returning flag if CRC passed using soft-decision decoding _return : flag indicating if data integrity check passed

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_soft(_q := input__q; _frame := input__frame; _payload := input__payload)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5928](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5928) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93729b02c5543e32).

- [`audio\dsp\qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L20103)

  Decode entire packet, assuming that entire frame has been received. _return : flag indicating if data integrity check passed

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_soft_payload(_q := input__q; _payload := input__payload)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5946](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5946) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_149980805048cc4a).

- [`audio\dsp\qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L20029)

  decode symbol from modulated frame samples, returning flag if all symbols received _return : flag indicating if all symbols were received

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_soft_sym(_q := input__q; _symbol := input__symbol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5938](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5938) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_330d51cd3e94a8ef).

- [`audio\dsp\qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L20089)

  decode packet from demodulated frame symbol indices (hard-decision decoding) [size: frame_len x 1] _return : flag indicating if data integrity check passed

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_syms(_q := input__q; _syms := input__syms; _payload := input__payload)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5891](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5891) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1913b8cd7841c474).

- [`audio\dsp\qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9330)

  Destroy object, freeing all allocated memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5835) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b9f2d008344dac5).

- [`audio\dsp\qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L20059)

  encode and modulate packet into modulated frame samples

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_encode(_q := input__q; _payload := input__payload; _frame := input__frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5910](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5910) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e44fc4a4e79a2198).

- [`audio\dsp\qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L20044)

  encode packet into un-modulated frame symbol indices

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_encode_syms(_q := input__q; _payload := input__payload; _syms := input__syms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5883](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5883) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7110eca7463e597d).

- [`audio\dsp\qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L9352)

  Get data integrity check, e.g. LIQUID_CRC_32

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_crc(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5865](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5865) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_936f57fd3d850f42).

- [`audio\dsp\qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L9314)

  Get demodulator error-vector magnitude after frame was received

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_demodulator_evm(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5880](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5880) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29dd4a71316ef4bd).

- [`audio\dsp\qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L9320)

  Get demodulator phase error (instantaneous) [radians]

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_demodulator_phase_error(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5877](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5877) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a3fe1ce398d90f0).

- [`audio\dsp\qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L9358)

  Get inner forward error-correction scheme, e.g. LIQUID_GOLAY_2412

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_fec0(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5868) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ddd3148624240e2).

- [`audio\dsp\qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L9364)

  Get outer forward error-correction scheme, e.g. LIQUID_GOLAY_2412

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_fec1(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5871](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5871) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc04259f49d73ab8).

- [`audio\dsp\qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L9370)

  Get length of encoded frame in symbols

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_frame_len(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5859](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5859) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3c8337971b91aafc).

- [`audio\dsp\qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L9376)

  Get modulation scheme, e.g. LIQUID_MODEM_QPSK

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_modscheme(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5874](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5874) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f6d27ca2f226ec2).

- [`audio\dsp\qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L9382)

  Get unencoded/decoded payload length (bytes)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_payload_len(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5862](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5862) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ba17ea0dd795b89).

- [`audio\dsp\qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L9336)

  Print modem status to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5838](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5838) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a4e00fe735d5f5c2).

- [`audio\dsp\qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L9342)

  Reset internal state of modem object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:5841](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5841) · [liquid.h:5953](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8097f497f3583324).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
