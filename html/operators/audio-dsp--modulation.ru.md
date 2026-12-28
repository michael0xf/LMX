# Модуляция и демодуляция

Модуляция и демодуляция — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

Модулятор переводит символы в отсчёты сигнала, демодулятор оценивает символы по принятым отсчётам. Выберите схему и её параметры при создании объекта; отдельные методы возвращают жёсткое решение или мягкую информацию для декодера.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio.dsp\ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L14082)

  создать object ampmodem _m: index модуляции

  **Форма вызова [`ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L14082):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_create(input__mod_index input__type input__suppressed_carrier)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object ampmodem

  </details>

  **Реализация C:** [ampmodem.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-66)

  Источник: [ampmodem.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-62) · [liquid.h:9398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9398) · [LMX adapter: audio.lm2:14072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14072)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_139486954512c78d).

  <a id="reading-method-capi_139486954512c78d"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9974)

  демодулировать один образец

  **Форма вызова [`ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9974):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_demodulate(input__q input__y input__x)
  ```

  **Реализация C:** [ampmodem.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-233)

  Источник: [liquid.h:9430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9430) · [LMX adapter: audio.lm2:9964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9964) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [LMX adapter: audio.lm2:9964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9964)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c13b5ccedf90001).

  <a id="reading-method-capi_4c13b5ccedf90001"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L10008)

  демодулировать блок семплов

  **Форма вызова [`ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L10008):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_demodulate_block(input__q input__r input__n input__m)
  ```

  **Реализация C:** [ampmodem.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-246)

  Источник: [liquid.h:9433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9433) · [LMX adapter: audio.lm2:9996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9996) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [LMX adapter: audio.lm2:9996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9996)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_09ca18d94be0d631).

  <a id="reading-method-capi_09ca18d94be0d631"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5177)

  уничтожить object ampmodem

  **Форма вызова [`ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5177):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_destroy(input__q)
  ```

  **Реализация C:** [ampmodem.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-123)

  Источник: [liquid.h:9406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9406) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5171) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5171)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_281e4a0ccf8fd766).

  <a id="reading-method-capi_281e4a0ccf8fd766"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L5199)

  получить задержку от операции демодуляции

  **Форма вызова [`ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L5199):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_get_delay_demod(input__q)
  ```

  **Реализация C:** [ampmodem.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-178)

  Источник: [liquid.h:9418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9418) · [LMX adapter: audio.lm2:5193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5193) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [LMX adapter: audio.lm2:5193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5193)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b37a6f396596c8e9).

  <a id="reading-method-capi_b37a6f396596c8e9"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L5205)

  получить задержку от операции модуляции

  **Форма вызова [`ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L5205):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_get_delay_mod(input__q)
  ```

  <a id="worked-capi_abf1ece6d24e7bbf"></a>
  **Пример на LMX · `ampmodem_get_delay_mod`**

  Сверим ответ `ampmodem_get_delay_mod` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint audio.dsp\liquid_dsp\ampmodem_get_delay_mod(_q)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  method доступа

  </details>

  **Реализация C:** [ampmodem.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-164)

  Источник: [ampmodem.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-163) · [liquid.h:9415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9415) · [LMX adapter: audio.lm2:5193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5193)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_abf1ece6d24e7bbf).

  <a id="reading-method-capi_abf1ece6d24e7bbf"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L9959)

  модулировать один сэмпл

  **Форма вызова [`ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L9959):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_modulate(input__q input__x input__y)
  ```

  **Реализация C:** [ampmodem.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-192)

  Источник: [liquid.h:9421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9421) · [LMX adapter: audio.lm2:9949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9949) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [LMX adapter: audio.lm2:9949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9949)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b6ff0e259a0e182).

  <a id="reading-method-capi_1b6ff0e259a0e182"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L9991)

  модулировать блок сэмплов

  **Форма вызова [`ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L9991):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_modulate_block(input__q input__m input__n input__s)
  ```

  **Реализация C:** [ampmodem.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-220)

  Источник: [liquid.h:9424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9424) · [LMX adapter: audio.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9979) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [LMX adapter: audio.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9979)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_80a5fd5507f6e4c2).

  <a id="reading-method-capi_80a5fd5507f6e4c2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L5183)

  Распечатать внутренности object ampmodem

  **Форма вызова [`ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L5183):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_print(input__q)
  ```

  **Реализация C:** [ampmodem.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-137)

  Источник: [liquid.h:9409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9409) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5171) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5171)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe0f4a891fe3bcbd).

  <a id="reading-method-capi_fe0f4a891fe3bcbd"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5189)

  сбросить состояние object ampmodem

  **Форма вызова [`ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5189):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить все внутренние object

  </details>

  **Реализация C:** [ampmodem.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-153)

  Источник: [ampmodem.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-152) · [liquid.h:9412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9412) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5171)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2bd391248d4c8e63).

  <a id="reading-method-capi_2bd391248d4c8e63"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

<a id="family-dsp-cpfsk"></a>
### Частотная модуляция с непрерывной фазой

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_bps`, `_h`, `_k`, `_m`, `_beta`, `_type`, `_BT` | Битов на символ, индекс CPFSK, отсчётов на символ, задержка фильтра в символах, roll-off/форма импульса; `_BT` — bandwidth–time для MSK. |
| `_s`, `_y` | Номер символа и буфер из `_k` отсчётов: модулятор записывает буфер, демодулятор читает его. |

- [`audio.dsp\cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L5911)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L5911):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_copy(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-161)

  Источник: [liquid.h:9163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9163) · [LMX adapter: audio.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5905) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5905)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f4902a0d0dc6b41).

  <a id="reading-method-capi_4f4902a0d0dc6b41"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L24778)

  создать object демодулятора

  **Форма вызова [`cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L24778):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_create(input__bps input__h input__k input__m input__beta input__type)
  ```

  **Реализация C:** [cpfskdem.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-103)

  Источник: [liquid.h:9137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9137) · [LMX adapter: audio.lm2:24763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24763) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:24763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24763)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_27c9c80170c06d99).

  <a id="reading-method-capi_27c9c80170c06d99"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L25697)

  создать object демодулятора для гауссовой манипуляции с минимальным сдвигом

  **Форма вызова [`cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L25697):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_create_gmsk(input__k input__m input__BT)
  ```

  **Реализация C:** [cpfskdem.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-195)

  Источник: [liquid.h:9155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9155) · [LMX adapter: audio.lm2:25688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25688) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:25688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25688)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c935f9cfcfe21f53).

  <a id="reading-method-capi_c935f9cfcfe21f53"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30725)

  создать object демодулятора для манипуляции с минимальным сдвигом

  **Форма вызова [`cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30725):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_create_msk(input__k)
  ```

  **Реализация C:** [cpfskdem.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-186)

  Источник: [liquid.h:9151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9151) · [LMX adapter: audio.lm2:30719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30719) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:30719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30719)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d33be1a9f9b12491).

  <a id="reading-method-capi_d33be1a9f9b12491"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L10804)

  демодулировать array выборок, предполагая идеальное время

  **Форма вызова [`cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L10804):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_demodulate(input__q input__y)
  ```

  **Реализация C:** [cpfskdem.proto.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-459)

  Источник: [liquid.h:9193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9193) · [LMX adapter: audio.lm2:10796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10796) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:10796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10796)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f3e3a499f10e5b9).

  <a id="reading-method-capi_9f3e3a499f10e5b9"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5937)

  Уничтожить object демодулятора, освободив всю внутреннюю memory

  **Форма вызова [`cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5937):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_destroy(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-267)

  Источник: [liquid.h:9166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9166) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5931) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38e41cd66df0446c).

  <a id="reading-method-capi_38e41cd66df0446c"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L5921)

  Получить parameter полосы пропускания демодулятора

  **Форма вызова [`cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L5921):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_beta(input__q)
  ```

  <a id="worked-capi_2d9b4ceed7cbc221"></a>
  **Пример на LMX · `cpfskdem_get_beta`**

  Измерим отклонение результата `cpfskdem_get_beta` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\cpfskdem_get_beta(_q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [cpfskdem.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-349)

  Источник: [liquid.h:9187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9187) · [LMX adapter: audio.lm2:5915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5915) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5915)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d9b4ceed7cbc221).

  <a id="reading-method-capi_2d9b4ceed7cbc221"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L5965)

  Получить количество bit демодулятора на символ

  **Форма вызова [`cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L5965):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_bits_per_symbol(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-325)

  Источник: [liquid.h:9175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9175) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5959) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e668fef98039cb73).

  <a id="reading-method-capi_e668fef98039cb73"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5971)

  Получить задержку передачи демодулятора [символы]

  **Форма вызова [`cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5971):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_delay(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-343)

  Источник: [liquid.h:9184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9184) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5959) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67782624d714f2ed).

  <a id="reading-method-capi_67782624d714f2ed"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L5927)

  Получить index модуляции демодулятора

  **Форма вызова [`cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L5927):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_modulation_index(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-331)

  Источник: [liquid.h:9178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9178) · [LMX adapter: audio.lm2:5915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5915) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5915)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_969ae99e8f8c75fd).

  <a id="reading-method-capi_969ae99e8f8c75fd"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L5977)

  Получить количество выборок демодулятора на символ

  **Форма вызова [`cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L5977):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_samples_per_symbol(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-337)

  Источник: [liquid.h:9181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9181) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5959) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7784b651f64e4b30).

  <a id="reading-method-capi_7784b651f64e4b30"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L5943)

  Получить type фильтра демодулятора

  **Форма вызова [`cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L5943):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_type(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-355)

  Источник: [liquid.h:9190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9190) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5931) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd2d8ec9df8a8d54).

  <a id="reading-method-capi_fd2d8ec9df8a8d54"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L5949)

  Распечатать внутренние данные object демодулятора

  **Форма вызова [`cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L5949):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_print(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-289)

  Источник: [liquid.h:9169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9169) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5931) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b768c5e332278db0).

  <a id="reading-method-capi_b768c5e332278db0"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5955)

  Сбросить внутреннее состояние object

  **Форма вызова [`cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5955):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_reset(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-305)

  Источник: [liquid.h:9172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9172) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5931) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6958935199a92321).

  <a id="reading-method-capi_6958935199a92321"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L5988)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L5988):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_copy(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-178)

  Источник: [liquid.h:9085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9085) · [LMX adapter: audio.lm2:5982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5982) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:5982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5982)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_58fd78e19f5716fc).

  <a id="reading-method-capi_58fd78e19f5716fc"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L24797)

  создать object cpfskmod (частотный модулятор)

  **Форма вызова [`cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L24797):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_create(input__bps input__h input__k input__m input__beta input__type)
  ```

  **Реализация C:** [cpfskmod.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-68)

  Источник: [liquid.h:9059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9059) · [LMX adapter: audio.lm2:24782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24782) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:24782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24782)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dae47f687923641e).

  <a id="reading-method-capi_dae47f687923641e"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L25710)

  создать object модулятора для манипуляции с минимальным сдвигом Гаусса

  **Форма вызова [`cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L25710):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_create_gmsk(input__k input__m input__BT)
  ```

  **Реализация C:** [cpfskmod.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-170)

  Источник: [liquid.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9077) · [LMX adapter: audio.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25701) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87cb9075ffeac966).

  <a id="reading-method-capi_87cb9075ffeac966"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30735)

  создать object модулятора для манипуляции с минимальным сдвигом

  **Форма вызова [`cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30735):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_create_msk(input__k)
  ```

  **Реализация C:** [cpfskmod.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-161)

  Источник: [liquid.h:9073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9073) · [LMX adapter: audio.lm2:30729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30729) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:30729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30729)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_05f47a21751bba6d).

  <a id="reading-method-capi_05f47a21751bba6d"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6014)

  Уничтожить object модулятора, освободив всю выделенную memory.

  **Форма вызова [`cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6014):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_destroy(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-198)

  Источник: [liquid.h:9088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9088) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6008) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6008)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e76e97f54fafde2).

  <a id="reading-method-capi_8e76e97f54fafde2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L5998)

  Получить parameter полосы пропускания модулятора

  **Форма вызова [`cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L5998):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_beta(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-263)

  Источник: [liquid.h:9109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9109) · [LMX adapter: audio.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5992) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5992)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e70dc2693cbdbb81).

  <a id="reading-method-capi_e70dc2693cbdbb81"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6042)

  Получить количество bit модулятора на символ

  **Форма вызова [`cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6042):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_bits_per_symbol(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-239)

  Источник: [liquid.h:9097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9097) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4bf516c31305359).

  <a id="reading-method-capi_f4bf516c31305359"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6048)

  Получить задержку фильтра модулятора [символы]

  **Форма вызова [`cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6048):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_delay(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-257)

  Источник: [liquid.h:9106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9106) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d178a413be2620e2).

  <a id="reading-method-capi_d178a413be2620e2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L6004)

  Получить index модуляции модулятора

  **Форма вызова [`cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L6004):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_modulation_index(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-245)

  Источник: [liquid.h:9100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9100) · [LMX adapter: audio.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5992) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5992)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9011bd0452021895).

  <a id="reading-method-capi_9011bd0452021895"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6054)

  Получить количество выборок модулятора на символ

  **Форма вызова [`cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6054):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_samples_per_symbol(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-251)

  Источник: [liquid.h:9103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9103) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e5b4fdbf0442c6af).

  <a id="reading-method-capi_e5b4fdbf0442c6af"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6020)

  Получить type фильтра модулятора

  **Форма вызова [`cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6020):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_type(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-269)

  Источник: [liquid.h:9112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9112) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6008) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6008)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c2f8d9054ee36e6).

  <a id="reading-method-capi_5c2f8d9054ee36e6"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10820)

  Модулируйте входной символ в серию выходных выборок, принимая во внимание текущее состояние внутреннего фильтра модулятора.

  **Форма вызова [`cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10820):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_modulate(input__q input__s input__y)
  ```

  **Реализация C:** [cpfskmod.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-279)

  Источник: [liquid.h:9115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9115) · [LMX adapter: audio.lm2:10809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10809) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:10809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10809)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f73ec413fdfb17cc).

  <a id="reading-method-capi_f73ec413fdfb17cc"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L6026)

  Распечатать статус модулятора на стандартный вывод

  **Форма вызова [`cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L6026):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_print(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-211)

  Источник: [liquid.h:9091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9091) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6008) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6008)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40c82a3188734eea).

  <a id="reading-method-capi_40c82a3188734eea"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L6032)

  Сброс внутреннего состояния object модулятора

  **Форма вызова [`cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L6032):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_reset(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-227)

  Источник: [liquid.h:9094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9094) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6008) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6008)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d30d828925a7b5e).

  <a id="reading-method-capi_4d30d828925a7b5e"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

<a id="family-dsp-freq"></a>
### Частотная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_kf` | Коэффициент частотной девиации FM. |
| `_m`, `_s`, `_r`, `_n` | Вещественное сообщение и комплексный сигнал; направление зависит от modulate/demodulate, блок содержит `_n` отсчётов. |

- [`audio.dsp\freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L8035)

  Создайте object freqdem (демодулятор частоты)

  **Форма вызова [`freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L8035):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_create(input__kf)
  ```

  **Реализация C:** [freqdem.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-44)

  Источник: [liquid.h:9340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9340) · [LMX adapter: audio.lm2:8029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8029) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [LMX adapter: audio.lm2:8029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8029)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0dffa157386e035c).

  <a id="reading-method-capi_0dffa157386e035c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14382)

  Демодулируйте сложную входную выборку и получайте в результате действительное значение

  **Форма вызова [`freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14382):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_demodulate(input__q input__r input__m)
  ```

  **Реализация C:** [freqdem.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-93)

  Источник: [liquid.h:9353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9353) · [LMX adapter: audio.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14372) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [LMX adapter: audio.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5d9f7726bb978e4).

  <a id="reading-method-capi_a5d9f7726bb978e4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L14399)

  Демодулировать блок сэмплов

  **Форма вызова [`freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L14399):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_demodulate_block(input__q input__r input__n input__m)
  ```

  **Реализация C:** [freqdem.proto.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-110)

  Источник: [liquid.h:9361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9361) · [LMX adapter: audio.lm2:14387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14387) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [LMX adapter: audio.lm2:14387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14387)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bac74f668d6cd215).

  <a id="reading-method-capi_bac74f668d6cd215"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8592)

  Уничтожить частотный object

  **Форма вызова [`freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8592):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_destroy(input__q)
  ```

  **Реализация C:** [freqdem.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-67)

  Источник: [liquid.h:9344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9344) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8585) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8585)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1eaf7090f3e0cf7a).

  <a id="reading-method-capi_1eaf7090f3e0cf7a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8599)

  Распечатать внутренние данные object freqdem

  **Форма вызова [`freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8599):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_print(input__q)
  ```

  <a id="worked-capi_8e4d6576c3f7fbd8"></a>
  **Пример на LMX · `freqdem_print`**

  Сверим ответ `freqdem_print` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\freqdem_print(_q), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [freqdem.proto.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-75)

  Источник: [liquid.h:9347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9347) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8585) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8585)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e4d6576c3f7fbd8).

  <a id="reading-method-capi_8e4d6576c3f7fbd8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8606)

  Сбросить внутреннее состояние object

  **Форма вызова [`freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8606):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_reset(input__q)
  ```

  **Реализация C:** [freqdem.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-82)

  Источник: [liquid.h:9350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9350) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8585) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8585)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c74bdcb6b15d7c08).

  <a id="reading-method-capi_c74bdcb6b15d7c08"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L8045)

  Создайте object freqmod с определенным коэффициентом модуляции.

  **Форма вызова [`freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L8045):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_create(input__kf)
  ```

  **Реализация C:** [freqmod.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-47)

  Источник: [liquid.h:9290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9290) · [LMX adapter: audio.lm2:8039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8039) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [LMX adapter: audio.lm2:8039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_00122604a0e08ced).

  <a id="reading-method-capi_00122604a0e08ced"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8618)

  Уничтожить object freqmod, освободив всю внутреннюю memory.

  **Форма вызова [`freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8618):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_destroy(input__q)
  ```

  **Реализация C:** [freqmod.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-76)

  Источник: [liquid.h:9294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9294) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8611) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8611)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c24d46afce472de).

  <a id="reading-method-capi_0c24d46afce472de"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14414)

  Модулируйте одиночную выборку, создавая одну выходную выборку в сложной основной полосе частот.

  **Форма вызова [`freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14414):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_modulate(input__q input__m input__s)
  ```

  **Реализация C:** [freqmod.proto.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-108)

  Источник: [liquid.h:9303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9303) · [LMX adapter: audio.lm2:14404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14404) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [LMX adapter: audio.lm2:14404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b5a012c76de1576).

  <a id="reading-method-capi_3b5a012c76de1576"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L14431)

  Модулировать блок семплов

  **Форма вызова [`freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L14431):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_modulate_block(input__q input__m input__n input__s)
  ```

  **Реализация C:** [freqmod.proto.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-132)

  Источник: [liquid.h:9312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9312) · [LMX adapter: audio.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14419) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [LMX adapter: audio.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14419)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf09c1ed929e972e).

  <a id="reading-method-capi_bf09c1ed929e972e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8625)

  Распечатать внутренние данные object freqmod на стандартный вывод

  **Форма вызова [`freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8625):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_print(input__q)
  ```

  **Реализация C:** [freqmod.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-87)

  Источник: [liquid.h:9297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9297) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8611) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8611)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_80620b9cf57ebf31).

  <a id="reading-method-capi_80620b9cf57ebf31"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8632)

  Сбросить внутреннее состояние object

  **Форма вызова [`freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8632):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_reset(input__q)
  ```

  **Реализация C:** [freqmod.proto.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-97)

  Источник: [liquid.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9300) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8611) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8611)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce65cfc9cc43ca5c).

  <a id="reading-method-capi_ce65cfc9cc43ca5c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-fsk"></a>
### Частотная манипуляция FSK

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_k`, `_bandwidth` | Битов на FSK-символ, отсчётов на символ и полоса относительно частоты дискретизации. |
| `_s`, `_buf`, `_buf_len` | Номер символа, буфер отсчётов и его длина; модуляция записывает сигнал, демодуляция читает его. |
| `_header`, `_payload`, `_payload_len` | Байты заголовка, полезные данные и их длина в байтах для кадра. |
| `_callback`, `_userdata` | Callback приёма кадра и пользовательские данные. |

- [`audio.dsp\fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L8643)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L8643):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [fskdem.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-139)

  Источник: [fskdem.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-138) · [liquid.h:9249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9249) · [LMX adapter: audio.lm2:8637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8637)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_622cd088c85a8e05).

  <a id="reading-method-capi_622cd088c85a8e05"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L25762)

  создать object fskdem (демодулятор частоты)

  **Форма вызова [`fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L25762):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_create(input__m input__k input__bandwidth)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object fskdem (демодулятор частоты)

  </details>

  **Реализация C:** [fskdem.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-56)

  Источник: [fskdem.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-52) · [liquid.h:9241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9241) · [LMX adapter: audio.lm2:25753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7925969c9f48e6d5).

  <a id="reading-method-capi_7925969c9f48e6d5"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14444)

  демодулировать символ, предполагая идеальную синхронизацию символа

  **Форма вызова [`fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14444):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_demodulate(input__q input__buf)
  ```

  **Реализация C:** [fskdem.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-208)

  Источник: [liquid.h:9261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9261) · [LMX adapter: audio.lm2:14436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14436) · [liquid.h:9264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9264) · [LMX adapter: audio.lm2:14436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14436)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_706f63ffdd3943c5).

  <a id="reading-method-capi_706f63ffdd3943c5"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8663)

  уничтожить object fskdem

  **Форма вызова [`fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8663):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_destroy(input__q)
  ```

  **Реализация C:** [fskdem.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-166)

  Источник: [fskdem.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-165) · [liquid.h:9252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9252) · [LMX adapter: audio.lm2:8657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8657)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3dde1a1e7eea2bfd).

  <a id="reading-method-capi_3dde1a1e7eea2bfd"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L8653)

  получить ошибку частоты демодулятора

  **Форма вызова [`fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L8653):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_get_frequency_error(input__q)
  ```

  **Реализация C:** [fskdem.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-238)

  Источник: [fskdem.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-237) · [liquid.h:9267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9267) · [LMX adapter: audio.lm2:8647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8647)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d0d80242dbb1349).

  <a id="reading-method-capi_3d0d80242dbb1349"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L14459)

  получить энергию для определенного символа в определенном диапазоне

  **Форма вызова [`fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L14459):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_get_symbol_energy(input__q input__s input__range)
  ```

  **Реализация C:** [fskdem.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-259)

  Источник: [fskdem.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-258) · [liquid.h:9270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9270) · [LMX adapter: audio.lm2:14449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14449)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7a96ed6c912db063).

  <a id="reading-method-capi_7a96ed6c912db063"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8669)

  распечатать внутренние данные object fskdem

  **Форма вызова [`fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8669):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_print(input__q)
  ```

  **Реализация C:** [fskdem.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-180)

  Источник: [fskdem.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-179) · [liquid.h:9255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9255) · [LMX adapter: audio.lm2:8657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8657)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3591d130bdef4276).

  <a id="reading-method-capi_3591d130bdef4276"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8675)

  Сбросить внутреннее состояние object

  **Форма вызова [`fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8675):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  состояние сброса

  </details>

  **Реализация C:** [fskdem.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-191)

  Источник: [fskdem.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-190) · [liquid.h:9258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9258) · [LMX adapter: audio.lm2:8657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8657)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9df9fc4ae2551df3).

  <a id="reading-method-capi_9df9fc4ae2551df3"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L14490)

  Сборка payload для рамы FSK

  **Форма вызова [`fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L14490):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  frame сборки _check: проверка достоверности данных _fec0: внутренняя прямая коррекция ошибок _fec1: внешняя прямая коррекция ошибок

  </details>

  **Реализация C:** [fskframegen.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-221)

  Источник: [fskframegen.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-213) · [liquid.h:6426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6426) · [LMX adapter: audio.lm2:14479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14479)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b5f72b2bd2b80fb).

  <a id="reading-method-capi_0b5f72b2bd2b80fb"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframegen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59ff1994caa455be)

  Создать генератор frame M-FSK

  **Форма вызова `fskframegen_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [fskframegen.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-87)

  Источник: [liquid.h:6414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6414) · [Описание LMX: acoustic_liquid_dsp.lmx:1339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1339) · [liquid.h:6415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6415) · [Описание LMX: acoustic_liquid_dsp.lmx:1339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1339)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59ff1994caa455be).

  <a id="reading-method-capi_59ff1994caa455be"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8686)

  Уничтожить генератор frame FSK, освободив всю внутреннюю memory.

  **Форма вызова [`fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8686):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object fskframegen

  </details>

  **Реализация C:** [fskframegen.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-149)

  Источник: [fskframegen.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-148) · [liquid.h:6417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6417) · [LMX adapter: audio.lm2:8680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8680)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_750b09b06ca5fc38).

  <a id="reading-method-capi_750b09b06ca5fc38"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8708)

  Получить длину собранной рамы (количество образцов)

  **Форма вызова [`fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8708):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_getframelen(input__q)
  ```

  <a id="worked-capi_0401516ed6cbcebc"></a>
  **Пример на LMX · `fskframegen_getframelen`**

  Сравним результат `fskframegen_getframelen` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\fskframegen_getframelen(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину frame (количество выборок)

  </details>

  **Реализация C:** [fskframegen.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-270)

  Источник: [fskframegen.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-269) · [liquid.h:6436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6436) · [LMX adapter: audio.lm2:8702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8702)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0401516ed6cbcebc).

  <a id="reading-method-capi_0401516ed6cbcebc"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8692)

  Распечатайте внутренние данные генератора frame FSK на стандартный вывод

  **Форма вызова [`fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8692):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Распечатать внутренние данные object fskframegen

  </details>

  **Реализация C:** [fskframegen.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-190)

  Источник: [fskframegen.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-189) · [liquid.h:6420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6420) · [LMX adapter: audio.lm2:8680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8680)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1aacaaf67c9c1ae7).

  <a id="reading-method-capi_1aacaaf67c9c1ae7"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8698)

  Сброс генератора frame FSK

  **Форма вызова [`fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8698):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить object генератора frame

  </details>

  **Реализация C:** [fskframegen.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-174)

  Источник: [fskframegen.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-173) · [liquid.h:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6423) · [LMX adapter: audio.lm2:8680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8680)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_61940779ed1d3e6e).

  <a id="reading-method-capi_61940779ed1d3e6e"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L14474)

  Записать блок выборок в output buffer

  **Форма вызова [`fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L14474):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_write_samples(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [fskframegen.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-286)

  Источник: [liquid.h:6439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6439) · [LMX adapter: audio.lm2:14464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14464) · [liquid.h:6443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6443) · [LMX adapter: audio.lm2:14464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14464)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38c78fbfe551f158).

  <a id="reading-method-capi_38c78fbfe551f158"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14355)

  Создать синхронизатор frame M-FSK.

  **Форма вызова [`fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14355):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_create(input__callback input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать синхронизатор frame GMSK

  </details>

  **Реализация C:** [fskframesync.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-112)

  Источник: [fskframesync.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-109) · [liquid.h:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6451) · [LMX adapter: audio.lm2:14347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14347)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1058dee517dd5ef2).

  <a id="reading-method-capi_1058dee517dd5ef2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8719)

  Отключить отладку для object синхронизатора frame.

  **Форма вызова [`fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8719):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_debug_disable(input__q)
  ```

  **Реализация C:** [fskframesync.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-650)

  Источник: [liquid.h:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6481) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8713) · [liquid.h:6482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6482) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8713)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e3118e2e03fd62b).

  <a id="reading-method-capi_9e3118e2e03fd62b"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8725)

  Включить отладку для object синхронизатора frame

  **Форма вызова [`fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8725):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_debug_enable(input__q)
  ```

  **Реализация C:** [fskframesync.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-633)

  Источник: [liquid.h:6478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6478) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8713) · [liquid.h:6479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6479) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8713)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41ccb125be18de6b).

  <a id="reading-method-capi_41ccb125be18de6b"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L14503)

  Экспортировать отладочную информацию для object синхронизатора frame в файл.

  **Форма вызова [`fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L14503):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_debug_export(input__q input__filename)
  ```

  **Реализация C:** [fskframesync.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-660)

  Источник: [liquid.h:6484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6484) · [LMX adapter: audio.lm2:14495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14495) · [liquid.h:6485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6485) · [LMX adapter: audio.lm2:14495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14495)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76b2cca2f678b4c2).

  <a id="reading-method-capi_76b2cca2f678b4c2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8731)

  Уничтожить object синхронизатора frame, освободив всю внутреннюю memory.

  **Форма вызова [`fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8731):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object синхронизатора frame, освободив всю внутреннюю memory

  </details>

  **Реализация C:** [fskframesync.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-204)

  Источник: [fskframesync.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-203) · [liquid.h:6457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6457) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8713)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33e1b24d9239cfd6).

  <a id="reading-method-capi_33e1b24d9239cfd6"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14516)

  Запустите синхронизатор frame на одной входной выборке

  **Форма вызова [`fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14516):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_execute(input__q input__x)
  ```

  **Реализация C:** [fskframesync.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-298)

  Источник: [liquid.h:6466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6466) · [LMX adapter: audio.lm2:14508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14508) · [liquid.h:6467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6467) · [LMX adapter: audio.lm2:14508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14508)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7712dd272a683a2f).

  <a id="reading-method-capi_7712dd272a683a2f"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14531)

  Запустите синхронизатор frame на блоке выборок

  **Форма вызова [`fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14531):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_execute_block(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [fskframesync.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-320)

  Источник: [liquid.h:6470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6470) · [LMX adapter: audio.lm2:14521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14521) · [liquid.h:6474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6474) · [LMX adapter: audio.lm2:14521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14521)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bec6104d83ef0b41).

  <a id="reading-method-capi_bec6104d83ef0b41"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8737)

  Распечатать синхронизатор frame на стандартный вывод

  **Форма вызова [`fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8737):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренности object синхронизатора frame

  </details>

  **Реализация C:** [fskframesync.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-247)

  Источник: [fskframesync.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-246) · [liquid.h:6460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6460) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8713)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_43f323c882eaf471).

  <a id="reading-method-capi_43f323c882eaf471"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8743)

  Сброс кадрового синхронизатора FSK

  **Форма вызова [`fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8743):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить object синхронизатора frame

  </details>

  **Реализация C:** [fskframesync.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-271)

  Источник: [fskframesync.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-270) · [liquid.h:6463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6463) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8713)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_886c5149d9c1038b).

  <a id="reading-method-capi_886c5149d9c1038b"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L8754)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L8754):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [fskmod.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-82)

  Источник: [fskmod.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-81) · [liquid.h:9216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9216) · [LMX adapter: audio.lm2:8748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8748)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5eda874121e240a).

  <a id="reading-method-capi_a5eda874121e240a"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L25775)

  Создать object fskmod (частотный модулятор)

  **Форма вызова [`fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L25775):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_create(input__m input__k input__bandwidth)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object fskmod (частотный модулятор)

  </details>

  **Реализация C:** [fskmod.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-48)

  Источник: [fskmod.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-44) · [liquid.h:9208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9208) · [LMX adapter: audio.lm2:25766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25766)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5e58f017237de78).

  <a id="reading-method-capi_f5e58f017237de78"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8764)

  Уничтожить object fskmod

  **Форма вызова [`fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8764):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object fskmod

  </details>

  **Реализация C:** [fskmod.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-100)

  Источник: [fskmod.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-99) · [liquid.h:9219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9219) · [LMX adapter: audio.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_58821b269629ce29).

  <a id="reading-method-capi_58821b269629ce29"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14546)

  Модулируйте один входной образец в output buffer

  **Форма вызова [`fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14546):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_modulate(input__q input__s input__buf)
  ```

  **Реализация C:** [fskmod.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-133)

  Источник: [liquid.h:9228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9228) · [LMX adapter: audio.lm2:14536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14536) · [liquid.h:9232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9232) · [LMX adapter: audio.lm2:14536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14536)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fc3d8b72a9fe1f08).

  <a id="reading-method-capi_fc3d8b72a9fe1f08"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8770)

  Распечатать внутренние данные object fskmod на стандартный вывод

  **Форма вызова [`fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8770):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренние данные object fskmod

  </details>

  **Реализация C:** [fskmod.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-111)

  Источник: [fskmod.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-110) · [liquid.h:9222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9222) · [LMX adapter: audio.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff2a5c1cdb0eb7a0).

  <a id="reading-method-capi_ff2a5c1cdb0eb7a0"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8776)

  Сбросить внутреннее состояние object

  **Форма вызова [`fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8776):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  состояние сброса

  </details>

  **Реализация C:** [fskmod.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-122)

  Источник: [fskmod.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-121) · [liquid.h:9225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9225) · [LMX adapter: audio.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1253dfe7552cafbb).

  <a id="reading-method-capi_1253dfe7552cafbb"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

<a id="family-dsp-gmsk"></a>
### Модуляция GMSK

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_k`, `_m`, `_BT` | Отсчётов на символ, задержка фильтра в символах и bandwidth–time Gaussian-фильтра. |
| `_sym`, `_y`, `_buf`, `_len`, `_buf_len`, `_x` | Символ/отсчёты и длина обрабатываемого блока; передающая сторона записывает сигнал, принимающая читает его. |
| `_header`, `_payload`, `_payload_len`, `_check`, `_fec0`, `_fec1` | Заголовок, полезные байты, их длина, проверка целостности и два уровня FEC. |
| `_callback`, `_userdata` | Callback принятого кадра и пользовательские данные. |

- [`audio.dsp\gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L8810)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L8810):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [gmskdem.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-121)

  Источник: [gmskdem.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-120) · [liquid.h:9015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9015) · [LMX adapter: audio.lm2:8804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8804)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eea7e3f1e55aa7c3).

  <a id="reading-method-capi_eea7e3f1e55aa7c3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L25723)

  создать object gmskdem

  **Форма вызова [`gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L25723):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_create(input__k input__m input__BT)
  ```

  **Реализация C:** [gmskdem.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-69)

  Источник: [gmskdem.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-65) · [liquid.h:9008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9008) · [LMX adapter: audio.lm2:25714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d846fb764d2ed775).

  <a id="reading-method-capi_d846fb764d2ed775"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14670)

  демодулировать символ, предполагая идеальную синхронизацию символа. _buf : buffer входной выборки, [размер: _k x 1]

  **Форма вызова [`gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14670):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_demodulate(input__q input__y input__sym)
  ```

  **Реализация C:** [gmskdem.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-220)

  Источник: [liquid.h:9030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9030) · [LMX adapter: audio.lm2:14660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14660) · [liquid.h:9034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9034) · [LMX adapter: audio.lm2:14660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_012e177dcf62245e).

  <a id="reading-method-capi_012e177dcf62245e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8820)

  Уничтожить демодулятор, освободив всю внутреннюю memory.

  **Форма вызова [`gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8820):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_destroy(input__q)
  ```

  **Реализация C:** [gmskdem.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-148)

  Источник: [liquid.h:9018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9018) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8814) · [liquid.h:9019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9019) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_065cde7b6308709d).

  <a id="reading-method-capi_065cde7b6308709d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8826)

  Распечатать object демодулятора на стандартный вывод

  **Форма вызова [`gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8826):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_print(input__q)
  ```

  **Реализация C:** [gmskdem.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-173)

  Источник: [liquid.h:9021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9021) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8814) · [liquid.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9022) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1c836cf972355ed).

  <a id="reading-method-capi_e1c836cf972355ed"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8832)

  Сброс внутреннего состояния object демодулятора

  **Форма вызова [`gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8832):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_reset(input__q)
  ```

  **Реализация C:** [gmskdem.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-186)

  Источник: [liquid.h:9024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9024) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8814) · [liquid.h:9025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9025) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_526a8f895980b13b).

  <a id="reading-method-capi_526a8f895980b13b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L14655)

  Установите полосу частот выравнивания демодулятора

  **Форма вызова [`gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L14655):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_set_eq_bw(input__q input__bw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить полосу пропускания эквалайзера

  </details>

  **Реализация C:** [gmskdem.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-204)

  Источник: [gmskdem.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-203) · [liquid.h:9027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9027) · [LMX adapter: audio.lm2:14647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14647)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db4ae6cb40212a90).

  <a id="reading-method-capi_db4ae6cb40212a90"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L14691)

  собрать раму

  **Форма вызова [`gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L14691):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_assemble(input__q input__header input__payload input__payload_len input__check input__fec0 input__fec1)
  ```

  **Реализация C:** [gmskframegen.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-262)

  Источник: [gmskframegen.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-254) · [liquid.h:6508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6508) · [LMX adapter: audio.lm2:14675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14675)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0799bb3715d2fca).

  <a id="reading-method-capi_f0799bb3715d2fca"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L14743)

  собрать frame по умолчанию с payload определенного размера

  **Форма вызова [`gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L14743):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_assemble_default(input__q input__payload_len)
  ```

  **Реализация C:** [gmskframegen.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-313)

  Источник: [gmskframegen.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-312) · [liquid.h:6515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6515) · [LMX adapter: audio.lm2:14735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14735)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76ceaa09311055a4).

  <a id="reading-method-capi_76ceaa09311055a4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f3abeb49679e027)

  создать генератор frame GMSK по умолчанию (k=2, m=3, BT=0.5)

  **Форма вызова `gmskframegen_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [gmskframegen.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-151)

  Источник: [liquid.h:6501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6501) · [Описание LMX: acoustic_liquid_dsp.lmx:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1379) · [liquid.h:6502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6502) · [Описание LMX: acoustic_liquid_dsp.lmx:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f3abeb49679e027).

  <a id="reading-method-capi_0f3abeb49679e027"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L25736)

  создать генератор frame GMSK с определенными parameter

  **Форма вызова [`gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L25736):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_create_set(input__k input__m input__BT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object gmskframegen

  </details>

  **Реализация C:** [gmskframegen.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-96)

  Источник: [gmskframegen.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-92) · [liquid.h:6494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6494) · [LMX adapter: audio.lm2:25727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac0aaa6ba580a1d7).

  <a id="reading-method-capi_ac0aaa6ba580a1d7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8843)

  уничтожить object gmskframegen

  **Форма вызова [`gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8843):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_destroy(input__q)
  ```

  **Реализация C:** [gmskframegen.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-157)

  Источник: [gmskframegen.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-156) · [liquid.h:6503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6503) · [LMX adapter: audio.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8837)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70fb6f93e7dc9835).

  <a id="reading-method-capi_70fb6f93e7dc9835"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8871)

  получить длину frame (количество выборок)

  **Форма вызова [`gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8871):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_getframelen(input__q)
  ```

  <a id="worked-capi_f204da8518f14a33"></a>
  **Пример на LMX · `gmskframegen_getframelen`**

  Сравним результат `gmskframegen_getframelen` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\gmskframegen_getframelen(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [gmskframegen.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-321)

  Источник: [gmskframegen.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-320) · [liquid.h:6518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6518) · [LMX adapter: audio.lm2:8865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8865)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f204da8518f14a33).

  <a id="reading-method-capi_f204da8518f14a33"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L8849)

  рама собрана?

  **Форма вызова [`gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L8849):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_is_assembled(input__q)
  ```

  **Реализация C:** [gmskframegen.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-199)

  Источник: [gmskframegen.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-198) · [liquid.h:6504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6504) · [LMX adapter: audio.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8837)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c2562a74acaf294).

  <a id="reading-method-capi_0c2562a74acaf294"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8855)

  Распечатать внутренние данные object gmskframegen

  **Форма вызова [`gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8855):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_print(input__q)
  ```

  **Реализация C:** [gmskframegen.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-205)

  Источник: [gmskframegen.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-204) · [liquid.h:6505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6505) · [LMX adapter: audio.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8837)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33f7985eda517d61).

  <a id="reading-method-capi_33f7985eda517d61"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8861)

  сбросить object генератора frame

  **Форма вызова [`gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8861):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_reset(input__q)
  ```

  **Реализация C:** [gmskframegen.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-183)

  Источник: [gmskframegen.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-182) · [liquid.h:6507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6507) · [LMX adapter: audio.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8837)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1b2148ec1f6818c).

  <a id="reading-method-capi_e1b2148ec1f6818c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14731)

  **Форма вызова [`gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14731):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_set_header_len(input__q input__len)
  ```

  **Реализация C:** [gmskframegen.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-229)

  Источник: [liquid.h:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6506) · [LMX adapter: audio.lm2:14724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14724)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_81512ca5844a9ef6).

  <a id="reading-method-capi_81512ca5844a9ef6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L14719)

  напишите образцы собранного каркаса

  **Форма вызова [`gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L14719):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_write(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [gmskframegen.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-365)

  Источник: [liquid.h:6520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6520) · [LMX adapter: audio.lm2:14709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14709) · [liquid.h:6524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6524) · [LMX adapter: audio.lm2:14709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14709)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3399d03ad817588e).

  <a id="reading-method-capi_3399d03ad817588e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L14704)

  напишите образцы собранного каркаса

  **Форма вызова [`gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L14704):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_write_samples(input__q input__buf)
  ```

  **Реализация C:** [gmskframegen.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-384)

  Источник: [liquid.h:6528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6528) · [LMX adapter: audio.lm2:14696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14696) · [liquid.h:6531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6531) · [LMX adapter: audio.lm2:14696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14696)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5106bbbb897c457c).

  <a id="reading-method-capi_5106bbbb897c457c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14367)

  создать синхронизатор frame GMSK с parameter по умолчанию (k=2, m=3, BT=0.5)

  **Форма вызова [`gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14367):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_create(input__callback input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать синхронизатор frame GMSK с parameter по умолчанию (k=2, m=3, bt=0.5)

  </details>

  **Реализация C:** [gmskframesync.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-242)

  Источник: [gmskframesync.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-239) · [liquid.h:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6554) · [LMX adapter: audio.lm2:14359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14359)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7aedd216866501e8).

  <a id="reading-method-capi_7aedd216866501e8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L26016)

  создать синхронизатор frame GMSK

  **Форма вызова [`gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L26016):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_create_set(input__k input__m input__BT input__callback input__userdata)
  ```

  **Реализация C:** [gmskframesync.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-147)

  Источник: [gmskframesync.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-141) · [liquid.h:6543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6543) · [LMX adapter: audio.lm2:26003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26003)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21cb6a1f4e79938e).

  <a id="reading-method-capi_21cb6a1f4e79938e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8892)

  устарел

  **Форма вызова [`gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8892):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_debug_disable(input__q)
  ```

  **Реализация C:** [gmskframesync.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-404)

  Источник: [gmskframesync.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-403) · [liquid.h:6574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6574) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8886)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da135845217696d8).

  <a id="reading-method-capi_da135845217696d8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8898)

  method отладки

  **Форма вызова [`gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8898):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел

  </details>

  **Реализация C:** [gmskframesync.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-398)

  Источник: [gmskframesync.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-397) · [liquid.h:6571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6571) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8886)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b6729ad14dc86ca).

  <a id="reading-method-capi_6b6729ad14dc86ca"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L14756)

  устарел

  **Форма вызова [`gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L14756):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_debug_print(input__q input__filename)
  ```

  **Реализация C:** [gmskframesync.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-410)

  Источник: [gmskframesync.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-409) · [liquid.h:6576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6576) · [LMX adapter: audio.lm2:14748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14748)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f6a51d5e1e13d27).

  <a id="reading-method-capi_0f6a51d5e1e13d27"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8904)

  уничтожить object синхронизатора frame, освободив всю внутреннюю memory

  **Форма вызова [`gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8904):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_destroy(input__q)
  ```

  **Реализация C:** [gmskframesync.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-249)

  Источник: [gmskframesync.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-248) · [liquid.h:6559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6559) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8886)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c0f1489aba3a570).

  <a id="reading-method-capi_6c0f1489aba3a570"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14770)

  **Форма вызова [`gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14770):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_execute(input__q input__x input__n)
  ```

  **Реализация C:** [gmskframesync.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-365)

  Источник: [liquid.h:6564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6564) · [LMX adapter: audio.lm2:14761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14761)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c956ac51f023f89).

  <a id="reading-method-capi_0c956ac51f023f89"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8882)

  получить статистику данных frame

  **Форма вызова [`gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8882):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_get_framedatastats(input__q)
  ```

  **Реализация C:** [gmskframesync.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-392)

  Источник: [gmskframesync.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-391) · [liquid.h:6569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6569) · [LMX adapter: audio.lm2:8876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8876)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5eca6a9372a7e2c1).

  <a id="reading-method-capi_5eca6a9372a7e2c1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L8909)

  **Форма вызова [`gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L8909):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_is_frame_open(input__q)
  ```

  **Реализация C:** [gmskframesync.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-342)

  Источник: [liquid.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6563) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8886)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97647a3b7ebbd1fa).

  <a id="reading-method-capi_97647a3b7ebbd1fa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8915)

  распечатать внутренности object синхронизатора frame

  **Форма вызова [`gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8915):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_print(input__q)
  ```

  **Реализация C:** [gmskframesync.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-282)

  Источник: [gmskframesync.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-281) · [liquid.h:6560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6560) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8886)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6716143921496b60).

  <a id="reading-method-capi_6716143921496b60"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8921)

  сбросить object синхронизатора frame

  **Форма вызова [`gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8921):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_reset(input__q)
  ```

  **Реализация C:** [gmskframesync.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-314)

  Источник: [gmskframesync.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-313) · [liquid.h:6562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6562) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8886)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_68b1f952f3d55744).

  <a id="reading-method-capi_68b1f952f3d55744"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8927)

  статистика данных frame

  **Форма вызова [`gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8927):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить статистику данных frame

  </details>

  **Реализация C:** [gmskframesync.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-386)

  Источник: [gmskframesync.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-385) · [liquid.h:6567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6567) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8886)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_588880cf1ee096f6).

  <a id="reading-method-capi_588880cf1ee096f6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14782)

  **Форма вызова [`gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14782):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_set_header_len(input__q input__len)
  ```

  **Реализация C:** [gmskframesync.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-288)

  Источник: [liquid.h:6561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6561) · [LMX adapter: audio.lm2:14775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14775)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01bcb10392cc6ea9).

  <a id="reading-method-capi_01bcb10392cc6ea9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L8938)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L8938):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [gmskmod.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-89)

  Источник: [gmskmod.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-88) · [liquid.h:8984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8984) · [LMX adapter: audio.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8932)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e431f1d2414b08ed).

  <a id="reading-method-capi_e431f1d2414b08ed"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L25749)

  Создать object gmskmod

  **Форма вызова [`gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L25749):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_create(input__k input__m input__BT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object gmskmod

  </details>

  **Реализация C:** [gmskmod.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-50)

  Источник: [gmskmod.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-46) · [liquid.h:8976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8976) · [LMX adapter: audio.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_60a9a9951fd2476c).

  <a id="reading-method-capi_60a9a9951fd2476c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8948)

  Уничтожить модулятор, освободив всю внутреннюю memory.

  **Форма вызова [`gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8948):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_destroy(input__q)
  ```

  **Реализация C:** [gmskmod.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-109)

  Источник: [liquid.h:8987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8987) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8942) · [liquid.h:8988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8988) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8942)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8fc51da3a7ce5616).

  <a id="reading-method-capi_8fc51da3a7ce5616"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14797)

  Модулируйте один семпл в output buffer

  **Форма вызова [`gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14797):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_modulate(input__q input__sym input__buf)
  ```

  **Реализация C:** [gmskmod.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-143)

  Источник: [liquid.h:8996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8996) · [LMX adapter: audio.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14787) · [liquid.h:9000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9000) · [LMX adapter: audio.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14787)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63f0a797e52cf8a2).

  <a id="reading-method-capi_63f0a797e52cf8a2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8954)

  Распечатать object модулятора на стандартный вывод

  **Форма вызова [`gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8954):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_print(input__q)
  ```

  **Реализация C:** [gmskmod.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-122)

  Источник: [liquid.h:8990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8990) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8942) · [liquid.h:8991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8991) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8942)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e7897ee0e70e9e0).

  <a id="reading-method-capi_0e7897ee0e70e9e0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8960)

  Сбросить внутреннее состояние object модулятора

  **Форма вызова [`gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8960):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_reset(input__q)
  ```

  **Реализация C:** [gmskmod.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-133)

  Источник: [liquid.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8993) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8942) · [liquid.h:8994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8994) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8942)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_beaa10a5497d5322).

  <a id="reading-method-capi_beaa10a5497d5322"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-modem"></a>
### Символьная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ms`, `_scheme`, `_table`, `_M` | Схема модуляции либо таблица из `_M` комплексных точек созвездия. |
| `_s`, `_x`, `_y` | Целочисленный номер символа и комплексный отсчёт: modulate создаёт отсчёт, demodulate восстанавливает номер. |
| `_soft_bits`, `_x_hat` | Мягкие решения по битам и оценка ближайшей точки созвездия. |

- [`audio.dsp\liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L26824)

  **Форма вызова [`liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L26824):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_apsk(input__ms)
  ```

  **Реализация C:** [modem_utilities.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-225)

  Источник: [liquid.h:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8812) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26819)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d24aafb8d3c6848d).

  <a id="reading-method-capi_d24aafb8d3c6848d"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L26829)

  **Форма вызова [`liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L26829):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_ask(input__ms)
  ```

  **Реализация C:** [modem_utilities.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-186)

  Источник: [liquid.h:8810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8810) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26819)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_342a8e661d3c74ff).

  <a id="reading-method-capi_342a8e661d3c74ff"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L26834)

  **Форма вызова [`liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L26834):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_dpsk(input__ms)
  ```

  **Реализация C:** [modem_utilities.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-166)

  Источник: [liquid.h:8809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8809) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26819)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7cf18222d4440b7e).

  <a id="reading-method-capi_7cf18222d4440b7e"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L26840)

  запросить основные type модуляции

  **Форма вызова [`liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L26840):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_psk(input__ms)
  ```

  <a id="worked-capi_d52bd1f818c3b6eb"></a>
  **Пример на LMX · `liquid_modem_is_psk`**

  Сохраним ответ `liquid_modem_is_psk` и отметим его в счётчике истинных ответов.

  ```lm2
  int:
      matches := 0, flag := audio.dsp\liquid_dsp\liquid_modem_is_psk(_ms)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [modem_utilities.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-146)

  Источник: [modem_utilities.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-145) · [liquid.h:8807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8807) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26819)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d52bd1f818c3b6eb).

  <a id="reading-method-capi_d52bd1f818c3b6eb"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L26845)

  **Форма вызова [`liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L26845):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_qam(input__ms)
  ```

  **Реализация C:** [modem_utilities.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-206)

  Источник: [liquid.h:8811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8811) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26819)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce1f15d7a7e72d1a).

  <a id="reading-method-capi_ce1f15d7a7e72d1a"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_copy`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77bf02802b8b9abe)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова `modem_copy`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8891) · [Описание LMX: acoustic_liquid_dsp.lmx:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1926) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Описание LMX: acoustic_liquid_dsp.lmx:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1926)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_77bf02802b8b9abe).

  <a id="reading-method-capi_77bf02802b8b9abe"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_create`](../../docs/core_catalog/bindings/audio.lm2#L26856)

  object линейного модулятора/демодулятора (модема) FIXME: необходимо указать pointer модема и modemcf на одну и ту же структуру typedef struct MODEM(_s) * MODEM(); Создайте object цифрового модема с определенной схемой.

  **Форма вызова [`modem_create`](../../docs/core_catalog/bindings/audio.lm2#L26856):**

  ```lm2
  audio.dsp\liquid_dsp\modem_create(input__scheme)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  временная прокладка для поддержки обратной совместимости между "modemcf" и "modem"

  </details>

  **Реализация C:** [modem.shim.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-30)

  Источник: [modem.shim.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-23) · [liquid.h:8869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8869) · [LMX adapter: audio.lm2:26849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26849)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_501f80ed3116228c).

  <a id="reading-method-capi_501f80ed3116228c"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L21037)

  Создайте object линейного цифрового модема с произвольными точками созвездия, заданными внешней таблицей символов. Точки выборки предоставляются в виде сложных пар float и при необходимости преобразуются внутри страны.

  **Форма вызова [`modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L21037):**

  ```lm2
  audio.dsp\liquid_dsp\modem_create_arbitrary(input__table input__M)
  ```

  **Реализация C:** [modem.shim.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-33)

  Источник: [liquid.h:8877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8877) · [LMX adapter: audio.lm2:21028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21028) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:21028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21028)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90869a3fbfbde8db).

  <a id="reading-method-capi_90869a3fbfbde8db"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16691)

  Демодулируйте входную выборку и обеспечьте оценку максимального правдоподобия символа, который бы ее сгенерировал.

  **Форма вызова [`modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16691):**

  ```lm2
  audio.dsp\liquid_dsp\modem_demodulate(input__q input__x input__s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Демодулируйте входную выборку и обеспечьте оценку максимального правдоподобия символа, который бы ее сгенерировал. Выходные данные представляют собой значение жесткого решения для входной выборки. Это эффективно достигается за счет использования преимуществ симметрии большинства type модуляции. Например, квадратурная и прямоугольная квадратурная амплитудная модуляция с кодированием Грея может использовать поиск пополам независимо от синфазного и квадратурного каналов. Однако схемы произвольной модуляции относительно медленны для больших type модуляции, поскольку демодулятор должен вычислить расстояние между полученной выборкой и всеми возможными символами, чтобы получить оптимальный символ.

  </details>

  **Реализация C:** [modem.shim.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-60)

  Источник: [liquid.h:8922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8922) · [LMX adapter: audio.lm2:16678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16678) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:16678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16678)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_467b1f29062f8975).

  <a id="reading-method-capi_467b1f29062f8975"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L16709)

  Демодулируйте входную выборку и предоставьте (приблизительный) логарифмический коэффициент правдоподобия (LLR, мягкие bit) в качестве выходных данных. Подобно method демодуляции с жестким решением, он эффективно вычисляется для большинства type модуляции.

  **Форма вызова [`modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L16709):**

  ```lm2
  audio.dsp\liquid_dsp\modem_demodulate_soft(input__q input__x input__s input__soft_bits)
  ```

  **Реализация C:** [modem.shim.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-63)

  Источник: [liquid.h:8941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8941) · [LMX adapter: audio.lm2:16696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16696) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:16696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16696)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21b7cd0b374f6266).

  <a id="reading-method-capi_21b7cd0b374f6266"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26699)

  Уничтожить object модема, освободив всю выделенную memory.

  **Форма вызова [`modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26699):**

  ```lm2
  audio.dsp\liquid_dsp\modem_destroy(input__q)
  ```

  **Реализация C:** [modem.shim.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-39)

  Источник: [liquid.h:8894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8894) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26693) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26693)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_465f79a034fa581a).

  <a id="reading-method-capi_465f79a034fa581a"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L26738)

  Получить количество bit на символ (bit/с) object модема

  **Форма вызова [`modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L26738):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_bps(input__q)
  ```

  **Реализация C:** [modem.shim.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-51)

  Источник: [liquid.h:8908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8908) · [LMX adapter: audio.lm2:26726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26726) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:26726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26726)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a821eb9b41dec5bd).

  <a id="reading-method-capi_a821eb9b41dec5bd"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L26683)

  Получите величину вектора ошибок демодулятора

  **Форма вызова [`modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L26683):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_demodulator_evm(input__q)
  ```

  **Реализация C:** [modem.shim.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-73)

  Источник: [liquid.h:8961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8961) · [LMX adapter: audio.lm2:26677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26677) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:26677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5090fc03d6a72edd).

  <a id="reading-method-capi_5090fc03d6a72edd"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L26689)

  Получить фазовую ошибку демодулятора

  **Форма вызова [`modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L26689):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_demodulator_phase_error(input__q)
  ```

  **Реализация C:** [modem.shim.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-70)

  Источник: [liquid.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8958) · [LMX adapter: audio.lm2:26677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26677) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:26677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7aa78a2832133a0d).

  <a id="reading-method-capi_7aa78a2832133a0d"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L16736)

  Получите предполагаемую выборку передачи демодулятора

  **Форма вызова [`modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L16736):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_demodulator_sample(input__q input__x_hat)
  ```

  **Реализация C:** [modem.shim.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-67)

  Источник: [liquid.h:8954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8954) · [LMX adapter: audio.lm2:16727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16727) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:16727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4688b16d6707063).

  <a id="reading-method-capi_f4688b16d6707063"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L26722)

  Получить схему модуляции модемного object

  **Форма вызова [`modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L26722):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_scheme(input__q)
  ```

  **Реализация C:** [modem.shim.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-54)

  Источник: [liquid.h:8911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8911) · [LMX adapter: audio.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26716) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26716)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_49f5783098ffafa6).

  <a id="reading-method-capi_49f5783098ffafa6"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16751)

  Модулируйте входной символ (bit) и генерируйте выходную комплексную выборку

  **Форма вызова [`modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16751):**

  ```lm2
  audio.dsp\liquid_dsp\modem_modulate(input__q input__s input__y)
  ```

  **Реализация C:** [modem.shim.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-57)

  Источник: [liquid.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8914) · [LMX adapter: audio.lm2:16741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16741) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:16741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16741)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aff1eeada5c50392).

  <a id="reading-method-capi_aff1eeada5c50392"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_print`](../../docs/core_catalog/bindings/audio.lm2#L26705)

  Распечатать статус модема на стандартный вывод

  **Форма вызова [`modem_print`](../../docs/core_catalog/bindings/audio.lm2#L26705):**

  ```lm2
  audio.dsp\liquid_dsp\modem_print(input__q)
  ```

  **Реализация C:** [modem.shim.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-42)

  Источник: [liquid.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8897) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26693) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26693)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c82f05011a439d2).

  <a id="reading-method-capi_4c82f05011a439d2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16722)

  Воссоздать схему модуляции, перераспределяя memory по мере необходимости.

  **Форма вызова [`modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16722):**

  ```lm2
  audio.dsp\liquid_dsp\modem_recreate(input__q input__scheme)
  ```

  **Реализация C:** [modem.shim.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-36)

  Источник: [liquid.h:8885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8885) · [LMX adapter: audio.lm2:16714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16714) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:16714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_641a4190453d0cf3).

  <a id="reading-method-capi_641a4190453d0cf3"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L26712)

  Сброс внутреннего состояния модемного object; обратите внимание, что это актуально только для type модуляции, которые сохраняют внутреннее состояние, таких как LIQUID_MODEM_DPSK4, поскольку большинство type линейной модуляции не имеют состояния.

  **Форма вызова [`modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L26712):**

  ```lm2
  audio.dsp\liquid_dsp\modem_reset(input__q)
  ```

  **Реализация C:** [modem.shim.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-45)

  Источник: [liquid.h:8900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8900) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26693) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26693)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d01ab6582b620db).

  <a id="reading-method-capi_9d01ab6582b620db"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26749)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26749):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_copy(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-234)

  Источник: [liquid.h:8891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8891) · [LMX adapter: audio.lm2:26743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26743) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26743)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_092d0f6edb0b93b9).

  <a id="reading-method-capi_092d0f6edb0b93b9"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26867)

  object линейного модулятора/демодулятора (модема) FIXME: необходимо указать pointer модема и modemcf на одну и ту же структуру typedef struct MODEM(_s) * MODEM(); Создайте object цифрового модема с определенной схемой.

  **Форма вызова [`modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26867):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_create(input__scheme)
  ```

  **Реализация C:** [modem_common.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-139)

  Источник: [liquid.h:8869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8869) · [LMX adapter: audio.lm2:26860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26860) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26860)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8081a0747d7f5a56).

  <a id="reading-method-capi_8081a0747d7f5a56"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L21050)

  Создайте object линейного цифрового модема с произвольными точками созвездия, заданными внешней таблицей символов. Точки выборки предоставляются в виде сложных пар float и при необходимости преобразуются внутри страны.

  **Форма вызова [`modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L21050):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_create_arbitrary(input__table input__M)
  ```

  **Реализация C:** [modem_arb.proto.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_arb.proto.c&lang=ru#line-28)

  Источник: [liquid.h:8877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8877) · [LMX adapter: audio.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21041) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21041)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_11f98708d6cac3e8).

  <a id="reading-method-capi_11f98708d6cac3e8"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16769)

  Демодулируйте входную выборку и обеспечьте оценку максимального правдоподобия символа, который бы ее сгенерировал.

  **Форма вызова [`modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16769):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_demodulate(input__q input__x input__s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Демодулируйте входную выборку и обеспечьте оценку максимального правдоподобия символа, который бы ее сгенерировал. Выходные данные представляют собой значение жесткого решения для входной выборки. Это эффективно достигается за счет использования преимуществ симметрии большинства type модуляции. Например, квадратурная и прямоугольная квадратурная амплитудная модуляция с кодированием Грея может использовать поиск пополам независимо от синфазного и квадратурного каналов. Однако схемы произвольной модуляции относительно медленны для больших type модуляции, поскольку демодулятор должен вычислить расстояние между полученной выборкой и всеми возможными символами, чтобы получить оптимальный символ.

  </details>

  **Реализация C:** [modem_common.proto.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-422)

  Источник: [liquid.h:8922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8922) · [LMX adapter: audio.lm2:16756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16756) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:16756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16756)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97703d564adb2b09).

  <a id="reading-method-capi_97703d564adb2b09"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L16787)

  Демодулируйте входную выборку и предоставьте (приблизительный) логарифмический коэффициент правдоподобия (LLR, мягкие bit) в качестве выходных данных. Подобно method демодуляции с жестким решением, он эффективно вычисляется для большинства type модуляции.

  **Форма вызова [`modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L16787):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_demodulate_soft(input__q input__x input__s input__soft_bits)
  ```

  **Реализация C:** [modem_common.proto.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-431)

  Источник: [liquid.h:8941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8941) · [LMX adapter: audio.lm2:16774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16774) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:16774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16774)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_233bfe7316b08a7f).

  <a id="reading-method-capi_233bfe7316b08a7f"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26775)

  Уничтожить object модема, освободив всю выделенную memory.

  **Форма вызова [`modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26775):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_destroy(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-276)

  Источник: [liquid.h:8894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8894) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26769) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26769)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_960e8ad2d18e71e3).

  <a id="reading-method-capi_960e8ad2d18e71e3"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L26814)

  Получить количество bit на символ (bit/с) object модема

  **Форма вызова [`modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L26814):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_bps(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-373)

  Источник: [liquid.h:8908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8908) · [LMX adapter: audio.lm2:26802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26802) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26802)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e19bca473a17a08a).

  <a id="reading-method-capi_e19bca473a17a08a"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L26759)

  Получите величину вектора ошибок демодулятора

  **Форма вызова [`modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L26759):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_demodulator_evm(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-573)

  Источник: [liquid.h:8961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8961) · [LMX adapter: audio.lm2:26753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26753) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_871b86e05993e54a).

  <a id="reading-method-capi_871b86e05993e54a"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L26765)

  Получить фазовую ошибку демодулятора

  **Форма вызова [`modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L26765):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_demodulator_phase_error(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-567)

  Источник: [liquid.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8958) · [LMX adapter: audio.lm2:26753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26753) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8690fc66cd27d71e).

  <a id="reading-method-capi_8690fc66cd27d71e"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L16814)

  Получите предполагаемую выборку передачи демодулятора

  **Форма вызова [`modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L16814):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_demodulator_sample(input__q input__x_hat)
  ```

  **Реализация C:** [modem_common.proto.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-559)

  Источник: [liquid.h:8954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8954) · [LMX adapter: audio.lm2:16805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16805) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:16805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16805)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eab5b8ad7cecb171).

  <a id="reading-method-capi_eab5b8ad7cecb171"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L26798)

  Получить схему модуляции модемного object

  **Форма вызова [`modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L26798):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_scheme(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-379)

  Источник: [liquid.h:8911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8911) · [LMX adapter: audio.lm2:26792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26792) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26792)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d88c436978ad40d3).

  <a id="reading-method-capi_d88c436978ad40d3"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16829)

  Модулируйте входной символ (bit) и генерируйте выходную комплексную выборку

  **Форма вызова [`modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16829):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_modulate(input__q input__s input__y)
  ```

  **Реализация C:** [modem_common.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-388)

  Источник: [liquid.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8914) · [LMX adapter: audio.lm2:16819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16819) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:16819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16819)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b422854f6e04eff).

  <a id="reading-method-capi_3b422854f6e04eff"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L26781)

  Распечатать статус модема на стандартный вывод

  **Форма вызова [`modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L26781):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_print(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-301)

  Источник: [liquid.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8897) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26769) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26769)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f714d38b2542c17).

  <a id="reading-method-capi_1f714d38b2542c17"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16800)

  Воссоздать схему модуляции, перераспределяя memory по мере необходимости.

  **Форма вызова [`modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16800):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_recreate(input__q input__scheme)
  ```

  **Реализация C:** [modem_common.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-219)

  Источник: [liquid.h:8885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8885) · [LMX adapter: audio.lm2:16792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16792) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:16792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16792)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3aa22456b1302e5).

  <a id="reading-method-capi_f3aa22456b1302e5"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L26788)

  Сброс внутреннего состояния модемного object; обратите внимание, что это актуально только для type модуляции, которые сохраняют внутреннее состояние, таких как LIQUID_MODEM_DPSK4, поскольку большинство type линейной модуляции не имеют состояния.

  **Форма вызова [`modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L26788):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_reset(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-309)

  Источник: [liquid.h:8900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8900) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26769) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26769)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1be1760d240694ce).

  <a id="reading-method-capi_1be1760d240694ce"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

<a id="family-dsp-detector"></a>
### Обнаружение и синхронизация последовательности

| Аргументы | Назначение и использование |
| --- | --- |
| `_sequence`, `_sequence_len`, `_seq`, `_seq_len` | Известная последовательность символов/отсчётов и её длина. |
| `_k`, `_m`, `_beta`, `_bps`, `_h`, `_type`, `_ftype`, `_cpfsk_type` | Параметры формирования эталона: отсчёты на символ, задержка, roll-off, разрядность и тип модуляции. |
| `_callback`, `_context` | Callback обнаружения и пользовательские данные. |

- [`audio.dsp\qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L22025)

  создать детектор из последовательности символов CP-FSK  (при условии, что один bit/символ)

  **Форма вызова [`qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L22025):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_create_cpfsk(input__sequence input__sequence_len input__bps input__h input__k input__m input__beta input__type)
  ```

  **Реализация C:** [qdetector.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-228)

  Источник: [liquid.h:7046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7046) · [LMX adapter: audio.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22007) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22007)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4883924e8ef4a03).

  <a id="reading-method-capi_f4883924e8ef4a03"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L22063)

  создать детектор из последовательности символов GMSK

  **Форма вызова [`qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L22063):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_create_gmsk(input__sequence input__sequence_len input__k input__m input__beta)
  ```

  <a id="worked-capi_dca768f913b14233"></a>
  **Пример на LMX · `qdetector_cccf_create_gmsk`**

  Соберём входные данные для `qdetector_cccf_create_gmsk` в одном описании метода.

  ```lm2
  ReadQdetectorCccfCreateGmsk:
      _sequence :@uchar
      uint: _sequence_len _k _m
      _beta :float
      return: audio.dsp\liquid_dsp\qdetector_cccf
      run:
          return: audio.dsp\liquid_dsp\qdetector_cccf_create_gmsk(_sequence _sequence_len _k _m _beta)
  ```

  При вызове `run` получим значение типа `qdetector_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [qdetector.proto.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-184)

  Источник: [liquid.h:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7034) · [LMX adapter: audio.lm2:22051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22051) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:22051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22051)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dca768f913b14233).

  <a id="reading-method-capi_dca768f913b14233"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L21858)

  создать детектор с последовательностью символов CP-FSK

  **Форма вызова [`qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L21858):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_create_cpfsk(input__seq input__seq_len input__ftype input__bps input__h input__k input__m input__beta input__cpfsk_type input__callback input__context)
  ```

  **Реализация C:** [qdsync.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-135)

  Источник: [liquid.h:7177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7177) · [LMX adapter: audio.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21833) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21833)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40167cdf59b63cd4).

  <a id="reading-method-capi_40167cdf59b63cd4"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

<a id="family-dsp-packet"></a>
### Пакеты и кодирование полезных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload`, `_payload_len` | Полезные данные и размер в байтах; encode читает их, decode восстанавливает. |
| `_frame`, `_syms`, `_bits`, `_symbol` | Кодированный кадр, массив символов или биты для выбранного этапа обработки. |
| `_check`, `_fec0`, `_fec1`, `_ms` | Проверка целостности, внутреннее/внешнее FEC и схема модуляции. |

- [`audio.dsp\qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L18135)

  Настроить object с определенными parameter LIQUID_FEC_GOLAY2412

  **Форма вызова [`qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L18135):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_configure(input__q input__payload_len input__check input__fec0 input__fec1 input__ms)
  ```

  **Реализация C:** [qpacketmodem.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-149)

  Источник: [liquid.h:5844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5844) · [LMX adapter: audio.lm2:18120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18120) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18120)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59a99334ae7e0444).

  <a id="reading-method-capi_59a99334ae7e0444"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L28148)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L28148):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_copy(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-89)

  Источник: [liquid.h:5832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5832) · [LMX adapter: audio.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28142) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28142)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2421f8edd7f1d401).

  <a id="reading-method-capi_2421f8edd7f1d401"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e419a2780e328a3)

  **Форма вызова `qpacketmodem_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [qpacketmodem.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-49)

  Источник: [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Описание LMX: acoustic_liquid_dsp.lmx:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2284)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e419a2780e328a3).

  <a id="reading-method-capi_2e419a2780e328a3"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L18064)

  декодировать packet из модулированных выборок frame, возвращая flag, если CRC прошел, используя декодирование с жестким решением. _return: flag, указывающий, прошла ли проверка целостности данных

  **Форма вызова [`qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L18064):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode(input__q input__frame input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-308)

  Источник: [liquid.h:5918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5918) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18053) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18053)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_064824e0a5f84d5b).

  <a id="reading-method-capi_064824e0a5f84d5b"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L18101)

  декодировать packet из демодулированных bit frame (декодирование с мягким решением)

  **Форма вызова [`qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L18101):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_bits(input__q input__bits input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-278)

  Источник: [liquid.h:5902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5902) · [LMX adapter: audio.lm2:18092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18092) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_185ca446fc739c06).

  <a id="reading-method-capi_185ca446fc739c06"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L18073)

  декодировать packet из модулированных выборок frame, возвращая flag, если CRC прошел с использованием декодирования с мягким решением. _return: flag, указывающий, прошла ли проверка целостности данных

  **Форма вызова [`qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L18073):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_soft(input__q input__frame input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-345)

  Источник: [liquid.h:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5928) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18053) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18053)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93729b02c5543e32).

  <a id="reading-method-capi_93729b02c5543e32"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L18087)

  Декодируйте весь packet, предполагая, что весь frame был получен. _return: flag, указывающий, прошла ли проверка целостности данных.

  **Форма вызова [`qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L18087):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_soft_payload(input__q input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-386)

  Источник: [liquid.h:5946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5946) · [LMX adapter: audio.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18078) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18078)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_149980805048cc4a).

  <a id="reading-method-capi_149980805048cc4a"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L18048)

  декодировать символ из модулированных выборок frame, возвращая flag, если все символы получены. _return: flag, указывающий, были ли получены все символы.

  **Форма вызова [`qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L18048):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_soft_sym(input__q input__symbol)
  ```

  **Реализация C:** [qpacketmodem.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-377)

  Источник: [liquid.h:5938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5938) · [LMX adapter: audio.lm2:18039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18039) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_330d51cd3e94a8ef).

  <a id="reading-method-capi_330d51cd3e94a8ef"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L18115)

  декодировать packet из index демодулированных символов frame (декодирование с жестким решением) [размер: frame_len x 1] _return : flag, указывающий, прошла ли проверка целостности данных

  **Форма вызова [`qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L18115):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_syms(input__q input__syms input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-259)

  Источник: [liquid.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5891) · [LMX adapter: audio.lm2:18105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18105) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18105)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1913b8cd7841c474).

  <a id="reading-method-capi_1913b8cd7841c474"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28174)

  Уничтожить object, освободив всю выделенную memory

  **Форма вызова [`qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28174):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_destroy(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-112)

  Источник: [liquid.h:5835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5835) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b9f2d008344dac5).

  <a id="reading-method-capi_3b9f2d008344dac5"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L18019)

  кодировать и модулировать packet в модулированные образцы frame

  **Форма вызова [`qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L18019):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_encode(input__q input__payload input__frame)
  ```

  **Реализация C:** [qpacketmodem.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-290)

  Источник: [liquid.h:5910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5910) · [LMX adapter: audio.lm2:18009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18009) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e44fc4a4e79a2198).

  <a id="reading-method-capi_e44fc4a4e79a2198"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L18034)

  кодировать packet в немодулированные index символов frame

  **Форма вызова [`qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L18034):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_encode_syms(input__q input__payload input__syms)
  ```

  **Реализация C:** [qpacketmodem.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-234)

  Источник: [liquid.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5883) · [LMX adapter: audio.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18024) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7110eca7463e597d).

  <a id="reading-method-capi_7110eca7463e597d"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L28196)

  Получите проверку целостности данных, например. LIQUID_CRC_32

  **Форма вызова [`qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L28196):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_crc(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-200)

  Источник: [liquid.h:5865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5865) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_936f57fd3d850f42).

  <a id="reading-method-capi_936f57fd3d850f42"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L28158)

  Получите величину вектора ошибок демодулятора после получения frame

  **Форма вызова [`qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L28158):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_demodulator_evm(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-225)

  Источник: [liquid.h:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5880) · [LMX adapter: audio.lm2:28152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28152) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28152)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29dd4a71316ef4bd).

  <a id="reading-method-capi_29dd4a71316ef4bd"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L28164)

  Получить фазовую ошибку демодулятора (мгновенную) [радианы]

  **Форма вызова [`qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L28164):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_demodulator_phase_error(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-220)

  Источник: [liquid.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5877) · [LMX adapter: audio.lm2:28152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28152) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28152)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a3fe1ce398d90f0).

  <a id="reading-method-capi_0a3fe1ce398d90f0"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L28202)

  Получите внутреннюю схему прямого исправления ошибок, например. LIQUID_GOLAY_2412

  **Форма вызова [`qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L28202):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_fec0(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-205)

  Источник: [liquid.h:5868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5868) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ddd3148624240e2).

  <a id="reading-method-capi_9ddd3148624240e2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L28208)

  Получите внешнюю схему прямого исправления ошибок, например. LIQUID_GOLAY_2412

  **Форма вызова [`qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L28208):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_fec1(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-210)

  Источник: [liquid.h:5871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5871) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc04259f49d73ab8).

  <a id="reading-method-capi_cc04259f49d73ab8"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L28214)

  Получить длину закодированного frame в символах

  **Форма вызова [`qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L28214):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_frame_len(input__q)
  ```

  <a id="worked-capi_3c8337971b91aafc"></a>
  **Пример на LMX · `qpacketmodem_get_frame_len`**

  Сравним результат `qpacketmodem_get_frame_len` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\qpacketmodem_get_frame_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [qpacketmodem.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-188)

  Источник: [liquid.h:5859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5859) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3c8337971b91aafc).

  <a id="reading-method-capi_3c8337971b91aafc"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L28220)

  Получите схему модуляции, например. LIQUID_MODEM_QPSK

  **Форма вызова [`qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L28220):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_modscheme(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-215)

  Источник: [liquid.h:5874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5874) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f6d27ca2f226ec2).

  <a id="reading-method-capi_3f6d27ca2f226ec2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L28226)

  Получить длину незакодированной/декодированной payload (в byte)

  **Форма вызова [`qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L28226):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_payload_len(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-194)

  Источник: [liquid.h:5862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5862) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28190)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ba17ea0dd795b89).

  <a id="reading-method-capi_4ba17ea0dd795b89"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L28180)

  Распечатать статус модема на стандартный вывод

  **Форма вызова [`qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L28180):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_print(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-133)

  Источник: [liquid.h:5838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5838) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a4e00fe735d5f5c2).

  <a id="reading-method-capi_a4e00fe735d5f5c2"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L28186)

  Сброс внутреннего состояния модемного object

  **Форма вызова [`qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L28186):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_reset(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-127)

  Источник: [liquid.h:5841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5841) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8097f497f3583324).

  <a id="reading-method-capi_8097f497f3583324"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
