# Усиление и автоматическая регулировка

Усиление и автоматическая регулировка — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

AGC оценивает уровень входного сигнала и изменяет усиление. Сначала задайте параметры реакции, затем передавайте отсчёты или блоки. Оценки уровня, состояние squelch и текущее усиление можно читать из того же объекта.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-gain"></a>
## Усиление и автоматическая регулировка


<a id="family-dsp-agc"></a>
### Автоматическая регулировка усиления

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_bt` | Постоянная bandwidth–time контура регулирования. |
| `_gain`, `_scale`, `_x2` | Линейное усиление, масштаб выхода и оценка уровня входа. |
| `_rssi`, `_thresh` | RSSI и порог squelch в dB. |
| `_timeout` | Число отсчётов до срабатывания timeout squelch. |

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L3844)

  Copy object including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:689](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L689) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ca5f54760385aab).

- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29489)

  Create automatic gain control object.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_create()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [liquid.h:686](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L686) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b8c998b630a923).

- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L3895)

  Destroy object, freeing all internally-allocated memory.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:692](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L692) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11e6ab65d53b29ff).

- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12016)

  Execute automatic gain control on an single input sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute(_q := input__q; _x := input__x; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L707) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85e6fd8b2f54beaf).

- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12125)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute_block(_q := input__q; _x := input__x; _n := input__n; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:715](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L715) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a05cad31cc69bc2).

- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L3854)

  Get the agc object's loop filter bandwidth.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_bandwidth(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L745) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1fb95fb188e1e6).

- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L3860)

  Get the gain value currently being applied to the input signal (linear).

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_gain(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:773](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L773) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f768fc4ff0ebaec).

- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L3867)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_rssi(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:761](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L761) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8997eba977e187f).

- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L3873)

  Get the output scaling applied to each sample (linear).

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_scale(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:784](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L784) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1f9906791e0610c).

- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L3879)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_signal_level(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:748](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L748) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27f309d936d2560d).

- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L12107)

  Estimate signal level and initialize internal gain on an input array.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_init(_q := input__q; _x := input__x; _n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:794](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L794) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c15cd95a849daef).

- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L3901)

  Get lock state of agc object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_is_locked(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:737](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L737) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb1c2ddb97c57bc3).

- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L3909)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_lock(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:726](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L726) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5f2124a74db8a01).

- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L3916)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L695) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86bdfebf23e2c25c).

- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L3924)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L700) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ec3c20db2188275).

- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L12029)

  Set loop filter bandwidth: attack/release time.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_bandwidth(_q := input__q; _bt := input__bt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L740) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01ebd02dde14d98b).

- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L12041)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_gain(_q := input__q; _gain := input__gain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:777](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L777) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e3603bfc0069e58).

- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L12054)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_rssi(_q := input__q; _rssi := input__rssi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:767](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L767) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20f7f6ede1f05376).

- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12067)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_scale(_q := input__q; _scale := input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:787](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L787) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5adbf072f03bc616).

- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L12092)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_signal_level(_q := input__q; _x2 := input__x2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:752](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L752) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c43d94fced8c2486).

- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L3930)

  Disable squelch mode.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_disable(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:806](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L806) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_063c2255aa873812).

- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L3936)

  Enable squelch mode.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_enable(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:803](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L803) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e0ef05e99043dfe).

- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L3942)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_status(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L830) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_96a39eb96a164f91).

- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L3885)

  Get squelch threshold (value in dB)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_threshold(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:818](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L818) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3b9d64fe31821b9).

- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L3964)

  Get squelch timeout (number of samples)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_timeout(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:827](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L827) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef1fd705c3d6ff35).

- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L3948)

  Return flag indicating if squelch is enabled or not.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_is_enabled(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:809](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L809) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee2544981259552e).

- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L12079)

  Set threshold for enabling/disabling squelch.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_threshold(_q := input__q; _thresh := input__thresh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:812](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L812) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e5ba5ce25e252e0).

- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L12138)

  Set timeout before enabling squelch.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_timeout(_q := input__q; _timeout := input__timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:821](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L821) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20bd48464f866837).

- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L3954)

  Unlock agc object, and allow amplitude correction to resume.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_unlock(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L734) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac92c8c2b6c8b15a).

- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L3975)

  Copy object including all internal objects and state

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_copy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:689](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L689) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_392c44362f3118b2).

- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29498)

  Create automatic gain control object.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_create()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [liquid.h:686](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L686) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67b76d002ef4dc5b).

- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4026)

  Destroy object, freeing all internally-allocated memory.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_destroy(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:692](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L692) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bd657efed8f0b6b).

- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12229)

  Execute automatic gain control on an single input sample

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute(_q := input__q; _x := input__x; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L707) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_777e1a4b14159a51).

- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12262)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute_block(_q := input__q; _x := input__x; _n := input__n; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:715](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L715) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fa00595c4b82095).

- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L3985)

  Get the agc object's loop filter bandwidth.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_bandwidth(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L745) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9973611e945840e).

- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L3991)

  Get the gain value currently being applied to the input signal (linear).

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_gain(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:773](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L773) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8b2a7b291e4d852).

- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L3998)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_rssi(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:761](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L761) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e0e9f57da12e033).

- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4004)

  Get the output scaling applied to each sample (linear).

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_scale(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:784](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L784) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d45d3234ec90860).

- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4010)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_signal_level(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:748](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L748) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a423c9fdfcdffed8).

- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L12244)

  Estimate signal level and initialize internal gain on an input array.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_init(_q := input__q; _x := input__x; _n := input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:794](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L794) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9af7e08852c96a5a).

- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4032)

  Get lock state of agc object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_is_locked(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:737](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L737) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14695f2f068ee4ad).

- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4040)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_lock(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:726](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L726) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc10dcd24e93941d).

- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L4047)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_print(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L695) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3dd8ec60d301727).

- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4055)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_reset(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L700) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ccf1e930300b6bb8).

- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L12151)

  Set loop filter bandwidth: attack/release time.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_bandwidth(_q := input__q; _bt := input__bt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L740) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0fe37082d49eda7f).

- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L12163)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_gain(_q := input__q; _gain := input__gain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:777](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L777) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b484c644064579ab).

- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L12176)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_rssi(_q := input__q; _rssi := input__rssi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:767](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L767) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32ba7fe768e33f7c).

- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12189)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_scale(_q := input__q; _scale := input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:787](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L787) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1e84fd68142d9a0).

- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L12214)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_signal_level(_q := input__q; _x2 := input__x2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:752](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L752) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e997616d6cbb8a4f).

- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4061)

  Disable squelch mode.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_disable(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:806](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L806) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74970463b67504b9).

- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4067)

  Enable squelch mode.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_enable(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:803](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L803) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2e18ec32ee035df).

- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4073)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_status(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L830) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad0d7a66bf21d06a).

- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4016)

  Get squelch threshold (value in dB)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_threshold(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:818](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L818) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11bac9c61c2d598e).

- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L4095)

  Get squelch timeout (number of samples)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_timeout(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:827](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L827) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a6bc5958137d657).

- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4079)

  Return flag indicating if squelch is enabled or not.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_is_enabled(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:809](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L809) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c14ddc5668e61563).

- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L12201)

  Set threshold for enabling/disabling squelch.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_threshold(_q := input__q; _thresh := input__thresh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:812](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L812) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50ad8a0705f6f857).

- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L12275)

  Set timeout before enabling squelch.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_timeout(_q := input__q; _timeout := input__timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:821](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L821) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1634f84769b59f14).

- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L4085)

  Unlock agc object, and allow amplitude correction to resume.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_unlock(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L734) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0daa6ddfafebe3e0).

<a id="family-dsp-compand"></a>
### Компрессия и экспандирование μ-law

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y` | Входное значение и место для комплексного результата; вещественные формы возвращают результат значением. |
| `_mu` | Параметр μ compander: определяет нелинейность компрессии/экспандирования. |

- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17983)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\compress_cf_mulaw(_x := input__x; _mu := input__mu; _y := input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:10408](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10408)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2410bc30ed192fc0).

- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L11917)

  MODULE : quantization

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\compress_mulaw(_x := input__x; _mu := input__mu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:10401](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10401) · [liquid.h:10405](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10405)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf76420926511032).

- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17996)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\expand_cf_mulaw(_y := input__y; _mu := input__mu; _x := input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:10409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6142dbba148af47c).

- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L11923)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\expand_mulaw(_x := input__x; _mu := input__mu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:10406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5067ee5f67e17c2d).

<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_m`, `_k` | Число множителей при построении полинома. Для `(1+x)^_m(1−x)^_k` степень равна `_m+_k`. |
| `_r`, `_a`, `_b` | Корни либо коэффициенты множителей `x×_b[i]−_a[i]`. |
| `_p` | Выходные коэффициенты по возрастанию степени; их на один больше степени полинома. |

- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L28267)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial(_n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8065) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65c9d73b858c37f4).

- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L29132)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial_pm(_m := input__m; _k := input__k; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8075](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8075) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf31fcc409ae8deb).

- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L25599)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots(_r := input__r; _n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8087) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2912f5c7a38aea1d).

- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L25489)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots2(_a := input__a; _b := input__b; _n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8100) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9aeb8e442ba028e8).

- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L28053)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial(_n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8065) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c49fca7860a932c).

- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L29100)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial_pm(_m := input__m; _k := input__k; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8075](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8075) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b74d266d1865e67).

- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L23913)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots(_r := input__r; _n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8087) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3202440e92879b4c).

- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L23737)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots2(_a := input__a; _b := input__b; _n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8100) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46f522c4d41695c9).

- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L28067)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial(_n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8065) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3833e64c650c9ba2).

- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L29116)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial_pm(_m := input__m; _k := input__k; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8075](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8075) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9cf475e4b6015cb).

- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L24867)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots(_r := input__r; _n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8087) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0d20a0fecb7d73b).

- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L24427)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots2(_a := input__a; _b := input__b; _n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8100) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59d942ac2f4f6003).

- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L28281)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial(_n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8065) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1d5b5ac77b5e85c).

- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L29148)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial_pm(_m := input__m; _k := input__k; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8075](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8075) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b889dc0fa3eae69a).

- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L26574)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots(_r := input__r; _n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8087) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5dd83397f7fa8c02).

- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L26181)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots2(_a := input__a; _b := input__b; _n := input__n; _p := input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8100) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc05b6d59a6e1fde).

<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

**Аргументы:** `_q` — Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние.

- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L10168)

  Print sparse matrix in expanded form to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_print_expanded(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8617](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8617) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6196b710f0dd35ce).

- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L10224)

  Print sparse matrix in expanded form to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print_expanded(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8617](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8617) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd854f18266a9ebf).

- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L10280)

  Print sparse matrix in expanded form to stdout

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print_expanded(_q := input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [liquid.h:8617](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8617) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0c1be50d5c8e567).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
