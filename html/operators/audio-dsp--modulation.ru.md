# Модуляция и демодуляция

Модуляция и демодуляция — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Модулятор переводит символы в отсчёты сигнала, демодулятор оценивает символы по принятым отсчётам. Выберите схему и её параметры при создании объекта; отдельные методы возвращают жёсткое решение или мягкую информацию для декодера.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4768) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L15293)

  создать object ampmodem _m: index модуляции

  **Форма вызова [`ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L15293):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_create(input__mod_index input__type input__suppressed_carrier)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object ampmodem

  </details>

  **Реализация C:** [ampmodem.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-66)

  Источник: [ampmodem.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-62) · [liquid.h:9398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9398) · [Адаптер LMX: audio.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15283)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_139486954512c78d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15283)

- [`audio\dsp\ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L11132)

  демодулировать один образец

  **Форма вызова [`ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L11132):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_demodulate(input__q input__y input__x)
  ```

  **Реализация C:** [ampmodem.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-233)

  Источник: [liquid.h:9430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9430) · [Адаптер LMX: audio.lm2:11122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11122) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:11122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11122)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c13b5ccedf90001).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_demodulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:11122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11122)

- [`audio\dsp\ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L11166)

  демодулировать блок семплов

  **Форма вызова [`ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L11166):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_demodulate_block(input__q input__r input__n input__m)
  ```

  **Реализация C:** [ampmodem.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-246)

  Источник: [liquid.h:9433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9433) · [Адаптер LMX: audio.lm2:11154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11154) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:11154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11154)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_09ca18d94be0d631).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_demodulate_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:11154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11154)

- [`audio\dsp\ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5105)

  уничтожить object ampmodem

  **Форма вызова [`ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5105):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_destroy(input__q)
  ```

  **Реализация C:** [ampmodem.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-123)

  Источник: [liquid.h:9406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9406) · [Адаптер LMX: audio.lm2:5099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5099) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:5099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5099)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_281e4a0ccf8fd766).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:5099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5099)

- [`audio\dsp\ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L5127)

  получить задержку от операции демодуляции

  **Форма вызова [`ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L5127):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_get_delay_demod(input__q)
  ```

  **Реализация C:** [ampmodem.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-178)

  Источник: [liquid.h:9418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9418) · [Адаптер LMX: audio.lm2:5121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5121) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:5121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5121)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b37a6f396596c8e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_get_delay_demod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:5121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5121)

- [`audio\dsp\ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L5133)

  получить задержку от операции модуляции

  **Форма вызова [`ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L5133):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_get_delay_mod(input__q)
  ```

  <a id="worked-capi_abf1ece6d24e7bbf"></a>
  **Пример на LMX · `ampmodem_get_delay_mod`**

  Сверим ответ `ampmodem_get_delay_mod` с контрольным значением `expected` того же типа.

  ```lm2
  uint: observed := audio\dsp\liquid_dsp\ampmodem_get_delay_mod(_q)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  method доступа

  </details>

  **Реализация C:** [ampmodem.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-164)

  Источник: [ampmodem.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-163) · [liquid.h:9415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9415) · [Адаптер LMX: audio.lm2:5121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5121)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_abf1ece6d24e7bbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_get_delay_mod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:5121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5121)

- [`audio\dsp\ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L11117)

  модулировать один сэмпл

  **Форма вызова [`ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L11117):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_modulate(input__q input__x input__y)
  ```

  **Реализация C:** [ampmodem.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-192)

  Источник: [liquid.h:9421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9421) · [Адаптер LMX: audio.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11107) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11107)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b6ff0e259a0e182).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_modulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11107)

- [`audio\dsp\ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L11149)

  модулировать блок сэмплов

  **Форма вызова [`ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L11149):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_modulate_block(input__q input__m input__n input__s)
  ```

  **Реализация C:** [ampmodem.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-220)

  Источник: [liquid.h:9424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9424) · [Адаптер LMX: audio.lm2:11137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11137) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:11137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11137)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_80a5fd5507f6e4c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_modulate_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:11137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11137)

- [`audio\dsp\ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L5111)

  Распечатать внутренности object ampmodem

  **Форма вызова [`ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L5111):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_print(input__q)
  ```

  **Реализация C:** [ampmodem.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-137)

  Источник: [liquid.h:9409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9409) · [Адаптер LMX: audio.lm2:5099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5099) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:5099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5099)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe0f4a891fe3bcbd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:5099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5099)

- [`audio\dsp\ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5117)

  сбросить состояние object ampmodem

  **Форма вызова [`ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5117):**

  ```lm2
  audio\dsp\liquid_dsp\ampmodem_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить все внутренние object

  </details>

  **Реализация C:** [ampmodem.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-153)

  Источник: [ampmodem.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=ru#line-152) · [liquid.h:9412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9412) · [Адаптер LMX: audio.lm2:5099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5099)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2bd391248d4c8e63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9440 (liquid_dsp: ampmodem_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9440) · [Адаптер LMX: audio.lm2:5099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5099)

<a id="family-dsp-cpfsk"></a>
### Частотная модуляция с непрерывной фазой

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_bps`, `_h`, `_k`, `_m`, `_beta`, `_type`, `_BT` | Битов на символ, индекс CPFSK, отсчётов на символ, задержка фильтра в символах, roll-off/форма импульса; `_BT` — bandwidth–time для MSK. |
| `_s`, `_y` | Номер символа и буфер из `_k` отсчётов: модулятор записывает буфер, демодулятор читает его. |

- [`audio\dsp\cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L6016)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L6016):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_copy(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-161)

  Источник: [liquid.h:9163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9163) · [Адаптер LMX: audio.lm2:6010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6010) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6010)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f4902a0d0dc6b41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6010)

- [`audio\dsp\cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L26361)

  создать object демодулятора

  **Форма вызова [`cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L26361):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_create(input__bps input__h input__k input__m input__beta input__type)
  ```

  **Реализация C:** [cpfskdem.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-103)

  Источник: [liquid.h:9137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9137) · [Адаптер LMX: audio.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26345) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26345)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_27c9c80170c06d99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26345)

- [`audio\dsp\cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L27333)

  создать object демодулятора для гауссовой манипуляции с минимальным сдвигом

  **Форма вызова [`cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L27333):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_create_gmsk(input__k input__m input__BT)
  ```

  **Реализация C:** [cpfskdem.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-195)

  Источник: [liquid.h:9155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9155) · [Адаптер LMX: audio.lm2:27323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27323) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:27323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c935f9cfcfe21f53).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_create_gmsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:27323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27323)

- [`audio\dsp\cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L33030)

  создать object демодулятора для манипуляции с минимальным сдвигом

  **Форма вызова [`cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L33030):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_create_msk(input__k)
  ```

  **Реализация C:** [cpfskdem.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-186)

  Источник: [liquid.h:9151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9151) · [Адаптер LMX: audio.lm2:33024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33024) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:33024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33024)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d33be1a9f9b12491).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_create_msk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:33024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33024)

- [`audio\dsp\cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L11975)

  демодулировать array выборок, предполагая идеальное время

  **Форма вызова [`cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L11975):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_demodulate(input__q input__y)
  ```

  **Реализация C:** [cpfskdem.proto.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-459)

  Источник: [liquid.h:9193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9193) · [Адаптер LMX: audio.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11967) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11967)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f3e3a499f10e5b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_demodulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11967)

- [`audio\dsp\cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6042)

  Уничтожить object демодулятора, освободив всю внутреннюю memory

  **Форма вызова [`cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6042):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_destroy(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-267)

  Источник: [liquid.h:9166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9166) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38e41cd66df0446c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

- [`audio\dsp\cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L6026)

  Получить parameter полосы пропускания демодулятора

  **Форма вызова [`cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L6026):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_beta(input__q)
  ```

  <a id="worked-capi_2d9b4ceed7cbc221"></a>
  **Пример на LMX · `cpfskdem_get_beta`**

  Измерим отклонение результата `cpfskdem_get_beta` от опорного значения `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\cpfskdem_get_beta(_q)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [cpfskdem.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-349)

  Источник: [liquid.h:9187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9187) · [Адаптер LMX: audio.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6020) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6020)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d9b4ceed7cbc221).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_get_beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6020)

- [`audio\dsp\cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6070)

  Получить количество bit демодулятора на символ

  **Форма вызова [`cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6070):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_bits_per_symbol(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-325)

  Источник: [liquid.h:9175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9175) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e668fef98039cb73).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_get_bits_per_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064)

- [`audio\dsp\cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6076)

  Получить задержку передачи демодулятора [символы]

  **Форма вызова [`cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6076):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_delay(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-343)

  Источник: [liquid.h:9184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9184) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67782624d714f2ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064)

- [`audio\dsp\cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L6032)

  Получить index модуляции демодулятора

  **Форма вызова [`cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L6032):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_modulation_index(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-331)

  Источник: [liquid.h:9178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9178) · [Адаптер LMX: audio.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6020) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6020)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_969ae99e8f8c75fd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_get_modulation_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6020)

- [`audio\dsp\cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6082)

  Получить количество выборок демодулятора на символ

  **Форма вызова [`cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6082):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_samples_per_symbol(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-337)

  Источник: [liquid.h:9181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9181) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7784b651f64e4b30).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_get_samples_per_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6064)

- [`audio\dsp\cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6048)

  Получить type фильтра демодулятора

  **Форма вызова [`cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6048):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_get_type(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-355)

  Источник: [liquid.h:9190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9190) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd2d8ec9df8a8d54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

- [`audio\dsp\cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L6054)

  Распечатать внутренние данные object демодулятора

  **Форма вызова [`cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L6054):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_print(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-289)

  Источник: [liquid.h:9169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9169) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b768c5e332278db0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

- [`audio\dsp\cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L6060)

  Сбросить внутреннее состояние object

  **Форма вызова [`cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L6060):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskdem_reset(input__q)
  ```

  **Реализация C:** [cpfskdem.proto.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=ru#line-305)

  Источник: [liquid.h:9172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9172) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6958935199a92321).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9202 (liquid_dsp: cpfskdem_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9202) · [Адаптер LMX: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6036)

- [`audio\dsp\cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L6103)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L6103):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_copy(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-178)

  Источник: [liquid.h:9085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9085) · [Адаптер LMX: audio.lm2:6097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6097) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6097)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_58fd78e19f5716fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6097)

- [`audio\dsp\cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L26381)

  создать object cpfskmod (частотный модулятор)

  **Форма вызова [`cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L26381):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_create(input__bps input__h input__k input__m input__beta input__type)
  ```

  **Реализация C:** [cpfskmod.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-68)

  Источник: [liquid.h:9059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9059) · [Адаптер LMX: audio.lm2:26365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26365) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:26365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26365)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dae47f687923641e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:26365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26365)

- [`audio\dsp\cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L27347)

  создать object модулятора для манипуляции с минимальным сдвигом Гаусса

  **Форма вызова [`cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L27347):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_create_gmsk(input__k input__m input__BT)
  ```

  **Реализация C:** [cpfskmod.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-170)

  Источник: [liquid.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9077) · [Адаптер LMX: audio.lm2:27337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27337) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:27337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87cb9075ffeac966).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_create_gmsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:27337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27337)

- [`audio\dsp\cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L33040)

  создать object модулятора для манипуляции с минимальным сдвигом

  **Форма вызова [`cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L33040):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_create_msk(input__k)
  ```

  **Реализация C:** [cpfskmod.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-161)

  Источник: [liquid.h:9073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9073) · [Адаптер LMX: audio.lm2:33034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33034) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:33034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_05f47a21751bba6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_create_msk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:33034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33034)

- [`audio\dsp\cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6129)

  Уничтожить object модулятора, освободив всю выделенную memory.

  **Форма вызова [`cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6129):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_destroy(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-198)

  Источник: [liquid.h:9088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9088) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e76e97f54fafde2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123)

- [`audio\dsp\cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L6113)

  Получить parameter полосы пропускания модулятора

  **Форма вызова [`cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L6113):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_beta(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-263)

  Источник: [liquid.h:9109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9109) · [Адаптер LMX: audio.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6107) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6107)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e70dc2693cbdbb81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_get_beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6107)

- [`audio\dsp\cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6157)

  Получить количество bit модулятора на символ

  **Форма вызова [`cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6157):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_bits_per_symbol(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-239)

  Источник: [liquid.h:9097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9097) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4bf516c31305359).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_get_bits_per_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151)

- [`audio\dsp\cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6163)

  Получить задержку фильтра модулятора [символы]

  **Форма вызова [`cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6163):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_delay(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-257)

  Источник: [liquid.h:9106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9106) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d178a413be2620e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151)

- [`audio\dsp\cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L6119)

  Получить index модуляции модулятора

  **Форма вызова [`cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L6119):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_modulation_index(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-245)

  Источник: [liquid.h:9100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9100) · [Адаптер LMX: audio.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6107) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6107)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9011bd0452021895).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_get_modulation_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6107)

- [`audio\dsp\cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6169)

  Получить количество выборок модулятора на символ

  **Форма вызова [`cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6169):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_samples_per_symbol(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-251)

  Источник: [liquid.h:9103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9103) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e5b4fdbf0442c6af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_get_samples_per_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6151)

- [`audio\dsp\cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6135)

  Получить type фильтра модулятора

  **Форма вызова [`cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6135):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_get_type(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-269)

  Источник: [liquid.h:9112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9112) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c2f8d9054ee36e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123)

- [`audio\dsp\cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L11991)

  Модулируйте входной символ в серию выходных выборок, принимая во внимание текущее состояние внутреннего фильтра модулятора.

  **Форма вызова [`cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L11991):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_modulate(input__q input__s input__y)
  ```

  **Реализация C:** [cpfskmod.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-279)

  Источник: [liquid.h:9115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9115) · [Адаптер LMX: audio.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11980) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11980)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f73ec413fdfb17cc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_modulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11980)

- [`audio\dsp\cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L6141)

  Распечатать статус модулятора на стандартный вывод

  **Форма вызова [`cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L6141):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_print(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-211)

  Источник: [liquid.h:9091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9091) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40c82a3188734eea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123)

- [`audio\dsp\cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L6147)

  Сброс внутреннего состояния object модулятора

  **Форма вызова [`cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L6147):**

  ```lm2
  audio\dsp\liquid_dsp\cpfskmod_reset(input__q)
  ```

  **Реализация C:** [cpfskmod.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=ru#line-227)

  Источник: [liquid.h:9094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9094) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d30d828925a7b5e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9125 (liquid_dsp: cpfskmod_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9125) · [Адаптер LMX: audio.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6123)

<a id="family-dsp-freq"></a>
### Частотная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_kf` | Коэффициент частотной девиации FM. |
| `_m`, `_s`, `_r`, `_n` | Вещественное сообщение и комплексный сигнал; направление зависит от modulate/demodulate, блок содержит `_n` отсчётов. |

- [`audio\dsp\freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L8636)

  Создайте object freqdem (демодулятор частоты)

  **Форма вызова [`freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L8636):**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_create(input__kf)
  ```

  **Реализация C:** [freqdem.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-44)

  Источник: [liquid.h:9340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9340) · [Адаптер LMX: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8630) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8630)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0dffa157386e035c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9372 (liquid_dsp: freqdem_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8630)

- [`audio\dsp\freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L15597)

  Демодулируйте сложную входную выборку и получайте в результате действительное значение

  **Форма вызова [`freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L15597):**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_demodulate(input__q input__r input__m)
  ```

  **Реализация C:** [freqdem.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-93)

  Источник: [liquid.h:9353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9353) · [Адаптер LMX: audio.lm2:15587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15587) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:15587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15587)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5d9f7726bb978e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9372 (liquid_dsp: freqdem_demodulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:15587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15587)

- [`audio\dsp\freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L15614)

  Демодулировать блок сэмплов

  **Форма вызова [`freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L15614):**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_demodulate_block(input__q input__r input__n input__m)
  ```

  **Реализация C:** [freqdem.proto.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-110)

  Источник: [liquid.h:9361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9361) · [Адаптер LMX: audio.lm2:15602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15602) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:15602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15602)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bac74f668d6cd215).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9372 (liquid_dsp: freqdem_demodulate_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:15602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15602)

- [`audio\dsp\freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9280)

  Уничтожить частотный object

  **Форма вызова [`freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9280):**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_destroy(input__q)
  ```

  **Реализация C:** [freqdem.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-67)

  Источник: [liquid.h:9344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9344) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1eaf7090f3e0cf7a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9372 (liquid_dsp: freqdem_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273)

- [`audio\dsp\freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L9287)

  Распечатать внутренние данные object freqdem

  **Форма вызова [`freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L9287):**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_print(input__q)
  ```

  <a id="worked-capi_8e4d6576c3f7fbd8"></a>
  **Пример на LMX · `freqdem_print`**

  Сверим ответ `freqdem_print` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\freqdem_print(_q)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [freqdem.proto.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-75)

  Источник: [liquid.h:9347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9347) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e4d6576c3f7fbd8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9372 (liquid_dsp: freqdem_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273)

- [`audio\dsp\freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L9294)

  Сбросить внутреннее состояние object

  **Форма вызова [`freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L9294):**

  ```lm2
  audio\dsp\liquid_dsp\freqdem_reset(input__q)
  ```

  **Реализация C:** [freqdem.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=ru#line-82)

  Источник: [liquid.h:9350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9350) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c74bdcb6b15d7c08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9372 (liquid_dsp: freqdem_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9372) · [Адаптер LMX: audio.lm2:9273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9273)

- [`audio\dsp\freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L8646)

  Создайте object freqmod с определенным коэффициентом модуляции.

  **Форма вызова [`freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L8646):**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_create(input__kf)
  ```

  **Реализация C:** [freqmod.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-47)

  Источник: [liquid.h:9290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9290) · [Адаптер LMX: audio.lm2:8640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8640) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:8640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8640)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_00122604a0e08ced).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9323 (liquid_dsp: freqmod_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:8640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8640)

- [`audio\dsp\freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9316)

  Уничтожить object freqmod, освободив всю внутреннюю memory.

  **Форма вызова [`freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9316):**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_destroy(input__q)
  ```

  **Реализация C:** [freqmod.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-76)

  Источник: [liquid.h:9294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9294) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c24d46afce472de).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9323 (liquid_dsp: freqmod_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309)

- [`audio\dsp\freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L15629)

  Модулируйте одиночную выборку, создавая одну выходную выборку в сложной основной полосе частот.

  **Форма вызова [`freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L15629):**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_modulate(input__q input__m input__s)
  ```

  **Реализация C:** [freqmod.proto.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-108)

  Источник: [liquid.h:9303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9303) · [Адаптер LMX: audio.lm2:15619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15619) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:15619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15619)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b5a012c76de1576).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9323 (liquid_dsp: freqmod_modulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:15619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15619)

- [`audio\dsp\freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L15646)

  Модулировать блок семплов

  **Форма вызова [`freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L15646):**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_modulate_block(input__q input__m input__n input__s)
  ```

  **Реализация C:** [freqmod.proto.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-132)

  Источник: [liquid.h:9312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9312) · [Адаптер LMX: audio.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15634) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15634)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf09c1ed929e972e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9323 (liquid_dsp: freqmod_modulate_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15634)

- [`audio\dsp\freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L9323)

  Распечатать внутренние данные object freqmod на стандартный вывод

  **Форма вызова [`freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L9323):**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_print(input__q)
  ```

  **Реализация C:** [freqmod.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-87)

  Источник: [liquid.h:9297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9297) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_80620b9cf57ebf31).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9323 (liquid_dsp: freqmod_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309)

- [`audio\dsp\freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L9330)

  Сбросить внутреннее состояние object

  **Форма вызова [`freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L9330):**

  ```lm2
  audio\dsp\liquid_dsp\freqmod_reset(input__q)
  ```

  **Реализация C:** [freqmod.proto.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=ru#line-97)

  Источник: [liquid.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9300) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce65cfc9cc43ca5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9323 (liquid_dsp: freqmod_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9323) · [Адаптер LMX: audio.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9309)

<a id="family-dsp-fsk"></a>
### Частотная манипуляция FSK

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_k`, `_bandwidth` | Битов на FSK-символ, отсчётов на символ и полоса относительно частоты дискретизации. |
| `_s`, `_buf`, `_buf_len` | Номер символа, буфер отсчётов и его длина; модуляция записывает сигнал, демодуляция читает его. |
| `_header`, `_payload`, `_payload_len` | Байты заголовка, полезные данные и их длина в байтах для кадра. |
| `_callback`, `_userdata` | Callback приёма кадра и пользовательские данные. |

- [`audio\dsp\fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L9351)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L9351):**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [fskdem.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-139)

  Источник: [fskdem.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-138) · [liquid.h:9249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9249) · [Адаптер LMX: audio.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9345)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_622cd088c85a8e05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9250 (liquid_dsp: fskdem_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9250) · [Адаптер LMX: audio.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9345)

- [`audio\dsp\fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L27403)

  создать object fskdem (демодулятор частоты)

  **Форма вызова [`fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L27403):**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_create(input__m input__k input__bandwidth)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object fskdem (демодулятор частоты)

  </details>

  **Реализация C:** [fskdem.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-56)

  Источник: [fskdem.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-52) · [liquid.h:9241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9241) · [Адаптер LMX: audio.lm2:27393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7925969c9f48e6d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9245 (liquid_dsp: fskdem_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9245) · [Адаптер LMX: audio.lm2:27393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27393)

- [`audio\dsp\fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L15659)

  демодулировать символ, предполагая идеальную синхронизацию символа

  **Форма вызова [`fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L15659):**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_demodulate(input__q input__buf)
  ```

  **Реализация C:** [fskdem.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-208)

  Источник: [liquid.h:9261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9261) · [Адаптер LMX: audio.lm2:15651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15651) · [liquid.h:9264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9264) · [Адаптер LMX: audio.lm2:15651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15651)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_706f63ffdd3943c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9264 (liquid_dsp: fskdem_demodulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9264) · [Адаптер LMX: audio.lm2:15651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15651)

- [`audio\dsp\fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9371)

  уничтожить object fskdem

  **Форма вызова [`fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9371):**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_destroy(input__q)
  ```

  **Реализация C:** [fskdem.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-166)

  Источник: [fskdem.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-165) · [liquid.h:9252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9252) · [Адаптер LMX: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9365)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3dde1a1e7eea2bfd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9253 (liquid_dsp: fskdem_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9253) · [Адаптер LMX: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9365)

- [`audio\dsp\fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L9361)

  получить ошибку частоты демодулятора

  **Форма вызова [`fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L9361):**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_get_frequency_error(input__q)
  ```

  **Реализация C:** [fskdem.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-238)

  Источник: [fskdem.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-237) · [liquid.h:9267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9267) · [Адаптер LMX: audio.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9355)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d0d80242dbb1349).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9268 (liquid_dsp: fskdem_get_frequency_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9268) · [Адаптер LMX: audio.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9355)

- [`audio\dsp\fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L15675)

  получить энергию для определенного символа в определенном диапазоне

  **Форма вызова [`fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L15675):**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_get_symbol_energy(input__q input__s input__range)
  ```

  **Реализация C:** [fskdem.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-259)

  Источник: [fskdem.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-258) · [liquid.h:9270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9270) · [Адаптер LMX: audio.lm2:15664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15664)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7a96ed6c912db063).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9271 (liquid_dsp: fskdem_get_symbol_energy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9271) · [Адаптер LMX: audio.lm2:15664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15664)

- [`audio\dsp\fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L9377)

  распечатать внутренние данные object fskdem

  **Форма вызова [`fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L9377):**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_print(input__q)
  ```

  **Реализация C:** [fskdem.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-180)

  Источник: [fskdem.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-179) · [liquid.h:9255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9255) · [Адаптер LMX: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9365)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3591d130bdef4276).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9256 (liquid_dsp: fskdem_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9256) · [Адаптер LMX: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9365)

- [`audio\dsp\fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L9383)

  Сбросить внутреннее состояние object

  **Форма вызова [`fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L9383):**

  ```lm2
  audio\dsp\liquid_dsp\fskdem_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  состояние сброса

  </details>

  **Реализация C:** [fskdem.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-191)

  Источник: [fskdem.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=ru#line-190) · [liquid.h:9258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9258) · [Адаптер LMX: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9365)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9df9fc4ae2551df3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9259 (liquid_dsp: fskdem_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9259) · [Адаптер LMX: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9365)

- [`audio\dsp\fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L15707)

  Сборка payload для рамы FSK

  **Форма вызова [`fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L15707):**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  frame сборки _check: проверка достоверности данных _fec0: внутренняя прямая коррекция ошибок _fec1: внешняя прямая коррекция ошибок

  </details>

  **Реализация C:** [fskframegen.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-221)

  Источник: [fskframegen.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-213) · [liquid.h:6426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6426) · [Адаптер LMX: audio.lm2:15695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b5f72b2bd2b80fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6431 (liquid_dsp: fskframegen_assemble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6431) · [Адаптер LMX: audio.lm2:15695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15695)

- [`audio\dsp\fskframegen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59ff1994caa455be)

  Создать генератор frame M-FSK

  **Форма вызова `fskframegen_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [fskframegen.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-87)

  Источник: [liquid.h:6414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6414) · [Описание LMX: acoustic_liquid_dsp.lmx:1339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1339) · [liquid.h:6415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6415) · [Описание LMX: acoustic_liquid_dsp.lmx:1339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1339)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59ff1994caa455be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6415 (liquid_dsp: fskframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6415) · [Описание LMX: acoustic_liquid_dsp.lmx:1339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1339)

- [`audio\dsp\fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9404)

  Уничтожить генератор frame FSK, освободив всю внутреннюю memory.

  **Форма вызова [`fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9404):**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object fskframegen

  </details>

  **Реализация C:** [fskframegen.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-149)

  Источник: [fskframegen.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-148) · [liquid.h:6417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6417) · [Адаптер LMX: audio.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_750b09b06ca5fc38).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6418 (liquid_dsp: fskframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6418) · [Адаптер LMX: audio.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9398)

- [`audio\dsp\fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L9426)

  Получить длину собранной рамы (количество образцов)

  **Форма вызова [`fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L9426):**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_getframelen(input__q)
  ```

  <a id="worked-capi_0401516ed6cbcebc"></a>
  **Пример на LMX · `fskframegen_getframelen`**

  Сравним результат `fskframegen_getframelen` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\fskframegen_getframelen(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину frame (количество выборок)

  </details>

  **Реализация C:** [fskframegen.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-270)

  Источник: [fskframegen.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-269) · [liquid.h:6436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6436) · [Адаптер LMX: audio.lm2:9420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0401516ed6cbcebc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6437 (liquid_dsp: fskframegen_getframelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6437) · [Адаптер LMX: audio.lm2:9420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9420)

- [`audio\dsp\fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L9410)

  Распечатайте внутренние данные генератора frame FSK на стандартный вывод

  **Форма вызова [`fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L9410):**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Распечатать внутренние данные object fskframegen

  </details>

  **Реализация C:** [fskframegen.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-190)

  Источник: [fskframegen.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-189) · [liquid.h:6420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6420) · [Адаптер LMX: audio.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1aacaaf67c9c1ae7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6421 (liquid_dsp: fskframegen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6421) · [Адаптер LMX: audio.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9398)

- [`audio\dsp\fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L9416)

  Сброс генератора frame FSK

  **Форма вызова [`fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L9416):**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить object генератора frame

  </details>

  **Реализация C:** [fskframegen.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-174)

  Источник: [fskframegen.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-173) · [liquid.h:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6423) · [Адаптер LMX: audio.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_61940779ed1d3e6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6424 (liquid_dsp: fskframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6424) · [Адаптер LMX: audio.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9398)

- [`audio\dsp\fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L15690)

  Записать блок выборок в output buffer

  **Форма вызова [`fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L15690):**

  ```lm2
  audio\dsp\liquid_dsp\fskframegen_write_samples(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [fskframegen.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=ru#line-286)

  Источник: [liquid.h:6439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6439) · [Адаптер LMX: audio.lm2:15680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15680) · [liquid.h:6443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6443) · [Адаптер LMX: audio.lm2:15680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15680)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38c78fbfe551f158).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6443 (liquid_dsp: fskframegen_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6443) · [Адаптер LMX: audio.lm2:15680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15680)

- [`audio\dsp\fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L15570)

  Создать синхронизатор frame M-FSK.

  **Форма вызова [`fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L15570):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_create(input__callback input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать синхронизатор frame GMSK

  </details>

  **Реализация C:** [fskframesync.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-112)

  Источник: [fskframesync.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-109) · [liquid.h:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6451) · [Адаптер LMX: audio.lm2:15562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15562)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1058dee517dd5ef2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6454 (liquid_dsp: fskframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6454) · [Адаптер LMX: audio.lm2:15562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15562)

- [`audio\dsp\fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L9447)

  Отключить отладку для object синхронизатора frame.

  **Форма вызова [`fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L9447):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_debug_disable(input__q)
  ```

  **Реализация C:** [fskframesync.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-650)

  Источник: [liquid.h:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6481) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441) · [liquid.h:6482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6482) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e3118e2e03fd62b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6482 (liquid_dsp: fskframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6482) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

- [`audio\dsp\fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L9453)

  Включить отладку для object синхронизатора frame

  **Форма вызова [`fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L9453):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_debug_enable(input__q)
  ```

  **Реализация C:** [fskframesync.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-633)

  Источник: [liquid.h:6478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6478) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441) · [liquid.h:6479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6479) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41ccb125be18de6b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6479 (liquid_dsp: fskframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6479) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

- [`audio\dsp\fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L15720)

  Экспортировать отладочную информацию для object синхронизатора frame в файл.

  **Форма вызова [`fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L15720):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_debug_export(input__q input__filename)
  ```

  **Реализация C:** [fskframesync.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-660)

  Источник: [liquid.h:6484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6484) · [Адаптер LMX: audio.lm2:15712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15712) · [liquid.h:6485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6485) · [Адаптер LMX: audio.lm2:15712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76b2cca2f678b4c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6485 (liquid_dsp: fskframesync_debug_export)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6485) · [Адаптер LMX: audio.lm2:15712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15712)

- [`audio\dsp\fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9459)

  Уничтожить object синхронизатора frame, освободив всю внутреннюю memory.

  **Форма вызова [`fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9459):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object синхронизатора frame, освободив всю внутреннюю memory

  </details>

  **Реализация C:** [fskframesync.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-204)

  Источник: [fskframesync.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-203) · [liquid.h:6457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6457) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33e1b24d9239cfd6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6458 (liquid_dsp: fskframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6458) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

- [`audio\dsp\fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L15733)

  Запустите синхронизатор frame на одной входной выборке

  **Форма вызова [`fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L15733):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_execute(input__q input__x)
  ```

  **Реализация C:** [fskframesync.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-298)

  Источник: [liquid.h:6466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6466) · [Адаптер LMX: audio.lm2:15725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15725) · [liquid.h:6467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6467) · [Адаптер LMX: audio.lm2:15725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7712dd272a683a2f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6467 (liquid_dsp: fskframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6467) · [Адаптер LMX: audio.lm2:15725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15725)

- [`audio\dsp\fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15748)

  Запустите синхронизатор frame на блоке выборок

  **Форма вызова [`fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15748):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_execute_block(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [fskframesync.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-320)

  Источник: [liquid.h:6470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6470) · [Адаптер LMX: audio.lm2:15738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15738) · [liquid.h:6474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6474) · [Адаптер LMX: audio.lm2:15738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bec6104d83ef0b41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6474 (liquid_dsp: fskframesync_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6474) · [Адаптер LMX: audio.lm2:15738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15738)

- [`audio\dsp\fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L9465)

  Распечатать синхронизатор frame на стандартный вывод

  **Форма вызова [`fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L9465):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренности object синхронизатора frame

  </details>

  **Реализация C:** [fskframesync.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-247)

  Источник: [fskframesync.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-246) · [liquid.h:6460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6460) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_43f323c882eaf471).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6461 (liquid_dsp: fskframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6461) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

- [`audio\dsp\fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L9471)

  Сброс кадрового синхронизатора FSK

  **Форма вызова [`fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L9471):**

  ```lm2
  audio\dsp\liquid_dsp\fskframesync_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить object синхронизатора frame

  </details>

  **Реализация C:** [fskframesync.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-271)

  Источник: [fskframesync.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=ru#line-270) · [liquid.h:6463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6463) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_886c5149d9c1038b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6464 (liquid_dsp: fskframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6464) · [Адаптер LMX: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9441)

- [`audio\dsp\fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L9492)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L9492):**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [fskmod.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-82)

  Источник: [fskmod.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-81) · [liquid.h:9216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9216) · [Адаптер LMX: audio.lm2:9486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9486)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5eda874121e240a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9217 (liquid_dsp: fskmod_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9217) · [Адаптер LMX: audio.lm2:9486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9486)

- [`audio\dsp\fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L27417)

  Создать object fskmod (частотный модулятор)

  **Форма вызова [`fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L27417):**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_create(input__m input__k input__bandwidth)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object fskmod (частотный модулятор)

  </details>

  **Реализация C:** [fskmod.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-48)

  Источник: [fskmod.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-44) · [liquid.h:9208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9208) · [Адаптер LMX: audio.lm2:27407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27407)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5e58f017237de78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9212 (liquid_dsp: fskmod_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9212) · [Адаптер LMX: audio.lm2:27407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27407)

- [`audio\dsp\fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9502)

  Уничтожить object fskmod

  **Форма вызова [`fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9502):**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object fskmod

  </details>

  **Реализация C:** [fskmod.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-100)

  Источник: [fskmod.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-99) · [liquid.h:9219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9219) · [Адаптер LMX: audio.lm2:9496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9496)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_58821b269629ce29).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9220 (liquid_dsp: fskmod_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9220) · [Адаптер LMX: audio.lm2:9496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9496)

- [`audio\dsp\fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L15763)

  Модулируйте один входной образец в output buffer

  **Форма вызова [`fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L15763):**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_modulate(input__q input__s input__buf)
  ```

  **Реализация C:** [fskmod.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-133)

  Источник: [liquid.h:9228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9228) · [Адаптер LMX: audio.lm2:15753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15753) · [liquid.h:9232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9232) · [Адаптер LMX: audio.lm2:15753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fc3d8b72a9fe1f08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9232 (liquid_dsp: fskmod_modulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9232) · [Адаптер LMX: audio.lm2:15753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15753)

- [`audio\dsp\fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L9508)

  Распечатать внутренние данные object fskmod на стандартный вывод

  **Форма вызова [`fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L9508):**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренние данные object fskmod

  </details>

  **Реализация C:** [fskmod.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-111)

  Источник: [fskmod.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-110) · [liquid.h:9222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9222) · [Адаптер LMX: audio.lm2:9496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9496)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff2a5c1cdb0eb7a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9223 (liquid_dsp: fskmod_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9223) · [Адаптер LMX: audio.lm2:9496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9496)

- [`audio\dsp\fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L9514)

  Сбросить внутреннее состояние object

  **Форма вызова [`fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L9514):**

  ```lm2
  audio\dsp\liquid_dsp\fskmod_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  состояние сброса

  </details>

  **Реализация C:** [fskmod.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-122)

  Источник: [fskmod.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=ru#line-121) · [liquid.h:9225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9225) · [Адаптер LMX: audio.lm2:9496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9496)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1253dfe7552cafbb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9226 (liquid_dsp: fskmod_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9226) · [Адаптер LMX: audio.lm2:9496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9496)

<a id="family-dsp-gmsk"></a>
### Модуляция GMSK

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_k`, `_m`, `_BT` | Отсчётов на символ, задержка фильтра в символах и bandwidth–time Gaussian-фильтра. |
| `_sym`, `_y`, `_buf`, `_len`, `_buf_len`, `_x` | Символ/отсчёты и длина обрабатываемого блока; передающая сторона записывает сигнал, принимающая читает его. |
| `_header`, `_payload`, `_payload_len`, `_check`, `_fec0`, `_fec1` | Заголовок, полезные байты, их длина, проверка целостности и два уровня FEC. |
| `_callback`, `_userdata` | Callback принятого кадра и пользовательские данные. |

- [`audio\dsp\gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L9578)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L9578):**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [gmskdem.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-121)

  Источник: [gmskdem.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-120) · [liquid.h:9015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9015) · [Адаптер LMX: audio.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9572)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eea7e3f1e55aa7c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9016 (liquid_dsp: gmskdem_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9016) · [Адаптер LMX: audio.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9572)

- [`audio\dsp\gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L27361)

  создать object gmskdem

  **Форма вызова [`gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L27361):**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_create(input__k input__m input__BT)
  ```

  **Реализация C:** [gmskdem.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-69)

  Источник: [gmskdem.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-65) · [liquid.h:9008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9008) · [Адаптер LMX: audio.lm2:27351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27351)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d846fb764d2ed775).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9012 (liquid_dsp: gmskdem_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9012) · [Адаптер LMX: audio.lm2:27351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27351)

- [`audio\dsp\gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L15888)

  демодулировать символ, предполагая идеальную синхронизацию символа. _buf : buffer входной выборки, [размер: _k x 1]

  **Форма вызова [`gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L15888):**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_demodulate(input__q input__y input__sym)
  ```

  **Реализация C:** [gmskdem.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-220)

  Источник: [liquid.h:9030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9030) · [Адаптер LMX: audio.lm2:15878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15878) · [liquid.h:9034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9034) · [Адаптер LMX: audio.lm2:15878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15878)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_012e177dcf62245e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9034 (liquid_dsp: gmskdem_demodulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9034) · [Адаптер LMX: audio.lm2:15878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15878)

- [`audio\dsp\gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9588)

  Уничтожить демодулятор, освободив всю внутреннюю memory.

  **Форма вызова [`gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9588):**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_destroy(input__q)
  ```

  **Реализация C:** [gmskdem.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-148)

  Источник: [liquid.h:9018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9018) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582) · [liquid.h:9019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9019) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_065cde7b6308709d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9019 (liquid_dsp: gmskdem_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9019) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582)

- [`audio\dsp\gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L9594)

  Распечатать object демодулятора на стандартный вывод

  **Форма вызова [`gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L9594):**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_print(input__q)
  ```

  **Реализация C:** [gmskdem.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-173)

  Источник: [liquid.h:9021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9021) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582) · [liquid.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9022) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1c836cf972355ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9022 (liquid_dsp: gmskdem_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9022) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582)

- [`audio\dsp\gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L9600)

  Сброс внутреннего состояния object демодулятора

  **Форма вызова [`gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L9600):**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_reset(input__q)
  ```

  **Реализация C:** [gmskdem.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-186)

  Источник: [liquid.h:9024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9024) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582) · [liquid.h:9025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9025) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_526a8f895980b13b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9025 (liquid_dsp: gmskdem_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9025) · [Адаптер LMX: audio.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9582)

- [`audio\dsp\gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L15873)

  Установите полосу частот выравнивания демодулятора

  **Форма вызова [`gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L15873):**

  ```lm2
  audio\dsp\liquid_dsp\gmskdem_set_eq_bw(input__q input__bw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить полосу пропускания эквалайзера

  </details>

  **Реализация C:** [gmskdem.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-204)

  Источник: [gmskdem.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=ru#line-203) · [liquid.h:9027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9027) · [Адаптер LMX: audio.lm2:15865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15865)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db4ae6cb40212a90).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9028 (liquid_dsp: gmskdem_set_eq_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9028) · [Адаптер LMX: audio.lm2:15865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15865)

- [`audio\dsp\gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L15911)

  собрать раму

  **Форма вызова [`gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L15911):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_assemble(input__q input__header input__payload input__payload_len input__check input__fec0 input__fec1)
  ```

  **Реализация C:** [gmskframegen.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-262)

  Источник: [gmskframegen.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-254) · [liquid.h:6508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6508) · [Адаптер LMX: audio.lm2:15893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15893)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0799bb3715d2fca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6508 (liquid_dsp: gmskframegen_assemble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6508) · [Адаптер LMX: audio.lm2:15893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15893)

- [`audio\dsp\gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L15963)

  собрать frame по умолчанию с payload определенного размера

  **Форма вызова [`gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L15963):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_assemble_default(input__q input__payload_len)
  ```

  **Реализация C:** [gmskframegen.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-313)

  Источник: [gmskframegen.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-312) · [liquid.h:6515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6515) · [Адаптер LMX: audio.lm2:15955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15955)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76ceaa09311055a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6516 (liquid_dsp: gmskframegen_assemble_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6516) · [Адаптер LMX: audio.lm2:15955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15955)

- [`audio\dsp\gmskframegen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f3abeb49679e027)

  создать генератор frame GMSK по умолчанию (k=2, m=3, BT=0.5)

  **Форма вызова `gmskframegen_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [gmskframegen.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-151)

  Источник: [liquid.h:6501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6501) · [Описание LMX: acoustic_liquid_dsp.lmx:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1379) · [liquid.h:6502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6502) · [Описание LMX: acoustic_liquid_dsp.lmx:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f3abeb49679e027).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6502 (liquid_dsp: gmskframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6502) · [Описание LMX: acoustic_liquid_dsp.lmx:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1379)

- [`audio\dsp\gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L27375)

  создать генератор frame GMSK с определенными parameter

  **Форма вызова [`gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L27375):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_create_set(input__k input__m input__BT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object gmskframegen

  </details>

  **Реализация C:** [gmskframegen.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-96)

  Источник: [gmskframegen.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-92) · [liquid.h:6494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6494) · [Адаптер LMX: audio.lm2:27365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27365)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac0aaa6ba580a1d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6498 (liquid_dsp: gmskframegen_create_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6498) · [Адаптер LMX: audio.lm2:27365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27365)

- [`audio\dsp\gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9621)

  уничтожить object gmskframegen

  **Форма вызова [`gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9621):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_destroy(input__q)
  ```

  **Реализация C:** [gmskframegen.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-157)

  Источник: [gmskframegen.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-156) · [liquid.h:6503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6503) · [Адаптер LMX: audio.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70fb6f93e7dc9835).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6503 (liquid_dsp: gmskframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6503) · [Адаптер LMX: audio.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9615)

- [`audio\dsp\gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L9649)

  получить длину frame (количество выборок)

  **Форма вызова [`gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L9649):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_getframelen(input__q)
  ```

  <a id="worked-capi_f204da8518f14a33"></a>
  **Пример на LMX · `gmskframegen_getframelen`**

  Сравним результат `gmskframegen_getframelen` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\gmskframegen_getframelen(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [gmskframegen.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-321)

  Источник: [gmskframegen.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-320) · [liquid.h:6518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6518) · [Адаптер LMX: audio.lm2:9643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9643)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f204da8518f14a33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6518 (liquid_dsp: gmskframegen_getframelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6518) · [Адаптер LMX: audio.lm2:9643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9643)

- [`audio\dsp\gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L9627)

  рама собрана?

  **Форма вызова [`gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L9627):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_is_assembled(input__q)
  ```

  **Реализация C:** [gmskframegen.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-199)

  Источник: [gmskframegen.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-198) · [liquid.h:6504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6504) · [Адаптер LMX: audio.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c2562a74acaf294).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6504 (liquid_dsp: gmskframegen_is_assembled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6504) · [Адаптер LMX: audio.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9615)

- [`audio\dsp\gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L9633)

  Распечатать внутренние данные object gmskframegen

  **Форма вызова [`gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L9633):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_print(input__q)
  ```

  **Реализация C:** [gmskframegen.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-205)

  Источник: [gmskframegen.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-204) · [liquid.h:6505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6505) · [Адаптер LMX: audio.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33f7985eda517d61).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6505 (liquid_dsp: gmskframegen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6505) · [Адаптер LMX: audio.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9615)

- [`audio\dsp\gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L9639)

  сбросить object генератора frame

  **Форма вызова [`gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L9639):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_reset(input__q)
  ```

  **Реализация C:** [gmskframegen.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-183)

  Источник: [gmskframegen.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-182) · [liquid.h:6507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6507) · [Адаптер LMX: audio.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1b2148ec1f6818c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6507 (liquid_dsp: gmskframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6507) · [Адаптер LMX: audio.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9615)

- [`audio\dsp\gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L15951)

  **Форма вызова [`gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L15951):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_set_header_len(input__q input__len)
  ```

  **Реализация C:** [gmskframegen.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-229)

  Источник: [liquid.h:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6506) · [Адаптер LMX: audio.lm2:15944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15944)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_81512ca5844a9ef6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6506 (liquid_dsp: gmskframegen_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6506) · [Адаптер LMX: audio.lm2:15944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15944)

- [`audio\dsp\gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L15939)

  напишите образцы собранного каркаса

  **Форма вызова [`gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L15939):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_write(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [gmskframegen.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-365)

  Источник: [liquid.h:6520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6520) · [Адаптер LMX: audio.lm2:15929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15929) · [liquid.h:6524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6524) · [Адаптер LMX: audio.lm2:15929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15929)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3399d03ad817588e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6524 (liquid_dsp: gmskframegen_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6524) · [Адаптер LMX: audio.lm2:15929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15929)

- [`audio\dsp\gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L15924)

  напишите образцы собранного каркаса

  **Форма вызова [`gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L15924):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframegen_write_samples(input__q input__buf)
  ```

  **Реализация C:** [gmskframegen.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=ru#line-384)

  Источник: [liquid.h:6528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6528) · [Адаптер LMX: audio.lm2:15916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15916) · [liquid.h:6531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6531) · [Адаптер LMX: audio.lm2:15916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15916)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5106bbbb897c457c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6531 (liquid_dsp: gmskframegen_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6531) · [Адаптер LMX: audio.lm2:15916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15916)

- [`audio\dsp\gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L15582)

  создать синхронизатор frame GMSK с parameter по умолчанию (k=2, m=3, BT=0.5)

  **Форма вызова [`gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L15582):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_create(input__callback input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать синхронизатор frame GMSK с parameter по умолчанию (k=2, m=3, bt=0.5)

  </details>

  **Реализация C:** [gmskframesync.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-242)

  Источник: [gmskframesync.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-239) · [liquid.h:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6554) · [Адаптер LMX: audio.lm2:15574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15574)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7aedd216866501e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6557 (liquid_dsp: gmskframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6557) · [Адаптер LMX: audio.lm2:15574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15574)

- [`audio\dsp\gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L27673)

  создать синхронизатор frame GMSK

  **Форма вызова [`gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L27673):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_create_set(input__k input__m input__BT input__callback input__userdata)
  ```

  **Реализация C:** [gmskframesync.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-147)

  Источник: [gmskframesync.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-141) · [liquid.h:6543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6543) · [Адаптер LMX: audio.lm2:27659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27659)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21cb6a1f4e79938e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6549 (liquid_dsp: gmskframesync_create_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6549) · [Адаптер LMX: audio.lm2:27659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27659)

- [`audio\dsp\gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L9680)

  устарел

  **Форма вызова [`gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L9680):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_debug_disable(input__q)
  ```

  **Реализация C:** [gmskframesync.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-404)

  Источник: [gmskframesync.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-403) · [liquid.h:6574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6574) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da135845217696d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6574 (liquid_dsp: gmskframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6574) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

- [`audio\dsp\gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L9686)

  method отладки

  **Форма вызова [`gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L9686):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел

  </details>

  **Реализация C:** [gmskframesync.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-398)

  Источник: [gmskframesync.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-397) · [liquid.h:6571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6571) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b6729ad14dc86ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6572 (liquid_dsp: gmskframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6572) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

- [`audio\dsp\gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L15976)

  устарел

  **Форма вызова [`gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L15976):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_debug_print(input__q input__filename)
  ```

  **Реализация C:** [gmskframesync.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-410)

  Источник: [gmskframesync.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-409) · [liquid.h:6576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6576) · [Адаптер LMX: audio.lm2:15968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15968)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f6a51d5e1e13d27).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6576 (liquid_dsp: gmskframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6576) · [Адаптер LMX: audio.lm2:15968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15968)

- [`audio\dsp\gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9692)

  уничтожить object синхронизатора frame, освободив всю внутреннюю memory

  **Форма вызова [`gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9692):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_destroy(input__q)
  ```

  **Реализация C:** [gmskframesync.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-249)

  Источник: [gmskframesync.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-248) · [liquid.h:6559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6559) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c0f1489aba3a570).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6559 (liquid_dsp: gmskframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6559) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

- [`audio\dsp\gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L15990)

  **Форма вызова [`gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L15990):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_execute(input__q input__x input__n)
  ```

  **Реализация C:** [gmskframesync.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-365)

  Источник: [liquid.h:6564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6564) · [Адаптер LMX: audio.lm2:15981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15981)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c956ac51f023f89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6564 (liquid_dsp: gmskframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6564) · [Адаптер LMX: audio.lm2:15981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15981)

- [`audio\dsp\gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L9670)

  получить статистику данных frame

  **Форма вызова [`gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L9670):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_get_framedatastats(input__q)
  ```

  **Реализация C:** [gmskframesync.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-392)

  Источник: [gmskframesync.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-391) · [liquid.h:6569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6569) · [Адаптер LMX: audio.lm2:9664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9664)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5eca6a9372a7e2c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6569 (liquid_dsp: gmskframesync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6569) · [Адаптер LMX: audio.lm2:9664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9664)

- [`audio\dsp\gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L9697)

  **Форма вызова [`gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L9697):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_is_frame_open(input__q)
  ```

  **Реализация C:** [gmskframesync.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-342)

  Источник: [liquid.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6563) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97647a3b7ebbd1fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6563 (liquid_dsp: gmskframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6563) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

- [`audio\dsp\gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L9703)

  распечатать внутренности object синхронизатора frame

  **Форма вызова [`gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L9703):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_print(input__q)
  ```

  **Реализация C:** [gmskframesync.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-282)

  Источник: [gmskframesync.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-281) · [liquid.h:6560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6560) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6716143921496b60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6560 (liquid_dsp: gmskframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6560) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

- [`audio\dsp\gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L9709)

  сбросить object синхронизатора frame

  **Форма вызова [`gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L9709):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_reset(input__q)
  ```

  **Реализация C:** [gmskframesync.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-314)

  Источник: [gmskframesync.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-313) · [liquid.h:6562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6562) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_68b1f952f3d55744).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6562 (liquid_dsp: gmskframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6562) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

- [`audio\dsp\gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L9715)

  статистика данных frame

  **Форма вызова [`gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L9715):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить статистику данных frame

  </details>

  **Реализация C:** [gmskframesync.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-386)

  Источник: [gmskframesync.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-385) · [liquid.h:6567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6567) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_588880cf1ee096f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6568 (liquid_dsp: gmskframesync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6568) · [Адаптер LMX: audio.lm2:9674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9674)

- [`audio\dsp\gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L16002)

  **Форма вызова [`gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L16002):**

  ```lm2
  audio\dsp\liquid_dsp\gmskframesync_set_header_len(input__q input__len)
  ```

  **Реализация C:** [gmskframesync.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=ru#line-288)

  Источник: [liquid.h:6561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6561) · [Адаптер LMX: audio.lm2:15995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15995)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01bcb10392cc6ea9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6561 (liquid_dsp: gmskframesync_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6561) · [Адаптер LMX: audio.lm2:15995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15995)

- [`audio\dsp\gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L9736)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L9736):**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [gmskmod.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-89)

  Источник: [gmskmod.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-88) · [liquid.h:8984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8984) · [Адаптер LMX: audio.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9730)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e431f1d2414b08ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8985 (liquid_dsp: gmskmod_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8985) · [Адаптер LMX: audio.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9730)

- [`audio\dsp\gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L27389)

  Создать object gmskmod

  **Форма вызова [`gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L27389):**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_create(input__k input__m input__BT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object gmskmod

  </details>

  **Реализация C:** [gmskmod.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-50)

  Источник: [gmskmod.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-46) · [liquid.h:8976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8976) · [Адаптер LMX: audio.lm2:27379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_60a9a9951fd2476c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8980 (liquid_dsp: gmskmod_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8980) · [Адаптер LMX: audio.lm2:27379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27379)

- [`audio\dsp\gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9746)

  Уничтожить модулятор, освободив всю внутреннюю memory.

  **Форма вызова [`gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9746):**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_destroy(input__q)
  ```

  **Реализация C:** [gmskmod.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-109)

  Источник: [liquid.h:8987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8987) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740) · [liquid.h:8988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8988) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8fc51da3a7ce5616).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8988 (liquid_dsp: gmskmod_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8988) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740)

- [`audio\dsp\gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16017)

  Модулируйте один семпл в output buffer

  **Форма вызова [`gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16017):**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_modulate(input__q input__sym input__buf)
  ```

  **Реализация C:** [gmskmod.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-143)

  Источник: [liquid.h:8996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8996) · [Адаптер LMX: audio.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16007) · [liquid.h:9000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9000) · [Адаптер LMX: audio.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16007)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63f0a797e52cf8a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9000 (liquid_dsp: gmskmod_modulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9000) · [Адаптер LMX: audio.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16007)

- [`audio\dsp\gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L9752)

  Распечатать object модулятора на стандартный вывод

  **Форма вызова [`gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L9752):**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_print(input__q)
  ```

  **Реализация C:** [gmskmod.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-122)

  Источник: [liquid.h:8990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8990) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740) · [liquid.h:8991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8991) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e7897ee0e70e9e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8991 (liquid_dsp: gmskmod_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8991) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740)

- [`audio\dsp\gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L9758)

  Сбросить внутреннее состояние object модулятора

  **Форма вызова [`gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L9758):**

  ```lm2
  audio\dsp\liquid_dsp\gmskmod_reset(input__q)
  ```

  **Реализация C:** [gmskmod.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=ru#line-133)

  Источник: [liquid.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8993) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740) · [liquid.h:8994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8994) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_beaa10a5497d5322).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8994 (liquid_dsp: gmskmod_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8994) · [Адаптер LMX: audio.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9740)

<a id="family-dsp-modem"></a>
### Символьная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ms`, `_scheme`, `_table`, `_M` | Схема модуляции либо таблица из `_M` комплексных точек созвездия. |
| `_s`, `_x`, `_y` | Целочисленный номер символа и комплексный отсчёт: modulate создаёт отсчёт, demodulate восстанавливает номер. |
| `_soft_bits`, `_x_hat` | Мягкие решения по битам и оценка ближайшей точки созвездия. |

- [`audio\dsp\liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L28557)

  **Форма вызова [`liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L28557):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_apsk(input__ms)
  ```

  **Реализация C:** [modem_utilities.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-225)

  Источник: [liquid.h:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8812) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d24aafb8d3c6848d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8812 (liquid_dsp: liquid_modem_is_apsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8812) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

- [`audio\dsp\liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L28562)

  **Форма вызова [`liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L28562):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_ask(input__ms)
  ```

  **Реализация C:** [modem_utilities.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-186)

  Источник: [liquid.h:8810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8810) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_342a8e661d3c74ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8810 (liquid_dsp: liquid_modem_is_ask)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8810) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

- [`audio\dsp\liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L28567)

  **Форма вызова [`liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L28567):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_dpsk(input__ms)
  ```

  **Реализация C:** [modem_utilities.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-166)

  Источник: [liquid.h:8809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8809) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7cf18222d4440b7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8809 (liquid_dsp: liquid_modem_is_dpsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8809) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

- [`audio\dsp\liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L28573)

  запросить основные type модуляции

  **Форма вызова [`liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L28573):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_psk(input__ms)
  ```

  <a id="worked-capi_d52bd1f818c3b6eb"></a>
  **Пример на LMX · `liquid_modem_is_psk`**

  Сохраним ответ `liquid_modem_is_psk` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := audio\dsp\liquid_dsp\liquid_modem_is_psk(_ms)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [modem_utilities.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-146)

  Источник: [modem_utilities.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-145) · [liquid.h:8807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8807) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d52bd1f818c3b6eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8808 (liquid_dsp: liquid_modem_is_psk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8808) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

- [`audio\dsp\liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L28578)

  **Форма вызова [`liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L28578):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modem_is_qam(input__ms)
  ```

  **Реализация C:** [modem_utilities.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-206)

  Источник: [liquid.h:8811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8811) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce1f15d7a7e72d1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8811 (liquid_dsp: liquid_modem_is_qam)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8811) · [Адаптер LMX: audio.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28552)

- [`audio\dsp\modem_copy`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77bf02802b8b9abe)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова `modem_copy`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8891) · [Описание LMX: acoustic_liquid_dsp.lmx:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1926) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Описание LMX: acoustic_liquid_dsp.lmx:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1926)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_77bf02802b8b9abe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Описание LMX: acoustic_liquid_dsp.lmx:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1926)

- [`audio\dsp\modem_create`](../../docs/core_catalog/bindings/audio.lm2#L28589)

  object линейного модулятора/демодулятора (модема) FIXME: необходимо указать pointer модема и modemcf на одну и ту же структуру typedef struct MODEM(_s) * MODEM(); Создайте object цифрового модема с определенной схемой.

  **Форма вызова [`modem_create`](../../docs/core_catalog/bindings/audio.lm2#L28589):**

  ```lm2
  audio\dsp\liquid_dsp\modem_create(input__scheme)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  временная прокладка для поддержки обратной совместимости между "modemcf" и "modem"

  </details>

  **Реализация C:** [modem.shim.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-30)

  Источник: [modem.shim.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-23) · [liquid.h:8869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8869) · [Адаптер LMX: audio.lm2:28582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28582)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_501f80ed3116228c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28582)

- [`audio\dsp\modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L22504)

  Создайте object линейного цифрового модема с произвольными точками созвездия, заданными внешней таблицей символов. Точки выборки предоставляются в виде сложных пар float и при необходимости преобразуются внутри страны.

  **Форма вызова [`modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L22504):**

  ```lm2
  audio\dsp\liquid_dsp\modem_create_arbitrary(input__table input__M)
  ```

  **Реализация C:** [modem.shim.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-33)

  Источник: [liquid.h:8877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8877) · [Адаптер LMX: audio.lm2:22495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22495) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:22495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22495)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90869a3fbfbde8db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_create_arbitrary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:22495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22495)

- [`audio\dsp\modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L17991)

  Демодулируйте входную выборку и обеспечьте оценку максимального правдоподобия символа, который бы ее сгенерировал.

  **Форма вызова [`modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L17991):**

  ```lm2
  audio\dsp\liquid_dsp\modem_demodulate(input__q input__x input__s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Демодулируйте входную выборку и обеспечьте оценку максимального правдоподобия символа, который бы ее сгенерировал. Выходные данные представляют собой значение жесткого решения для входной выборки. Это эффективно достигается за счет использования преимуществ симметрии большинства type модуляции. Например, квадратурная и прямоугольная квадратурная амплитудная модуляция с кодированием Грея может использовать поиск пополам независимо от синфазного и квадратурного каналов. Однако схемы произвольной модуляции относительно медленны для больших type модуляции, поскольку демодулятор должен вычислить расстояние между полученной выборкой и всеми возможными символами, чтобы получить оптимальный символ.

  </details>

  **Реализация C:** [modem.shim.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-60)

  Источник: [liquid.h:8922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8922) · [Адаптер LMX: audio.lm2:17978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17978) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:17978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17978)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_467b1f29062f8975).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_demodulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:17978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17978)

- [`audio\dsp\modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L18009)

  Демодулируйте входную выборку и предоставьте (приблизительный) логарифмический коэффициент правдоподобия (LLR, мягкие bit) в качестве выходных данных. Подобно method демодуляции с жестким решением, он эффективно вычисляется для большинства type модуляции.

  **Форма вызова [`modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L18009):**

  ```lm2
  audio\dsp\liquid_dsp\modem_demodulate_soft(input__q input__x input__s input__soft_bits)
  ```

  **Реализация C:** [modem.shim.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-63)

  Источник: [liquid.h:8941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8941) · [Адаптер LMX: audio.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17996) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17996)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21b7cd0b374f6266).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_demodulate_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17996)

- [`audio\dsp\modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28412)

  Уничтожить object модема, освободив всю выделенную memory.

  **Форма вызова [`modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28412):**

  ```lm2
  audio\dsp\liquid_dsp\modem_destroy(input__q)
  ```

  **Реализация C:** [modem.shim.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-39)

  Источник: [liquid.h:8894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8894) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_465f79a034fa581a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406)

- [`audio\dsp\modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L28451)

  Получить количество bit на символ (bit/с) object модема

  **Форма вызова [`modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L28451):**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_bps(input__q)
  ```

  **Реализация C:** [modem.shim.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-51)

  Источник: [liquid.h:8908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8908) · [Адаптер LMX: audio.lm2:28439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28439) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28439)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a821eb9b41dec5bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_get_bps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28439)

- [`audio\dsp\modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L28396)

  Получите величину вектора ошибок демодулятора

  **Форма вызова [`modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L28396):**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_demodulator_evm(input__q)
  ```

  **Реализация C:** [modem.shim.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-73)

  Источник: [liquid.h:8961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8961) · [Адаптер LMX: audio.lm2:28390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28390) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5090fc03d6a72edd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_get_demodulator_evm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28390)

- [`audio\dsp\modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L28402)

  Получить фазовую ошибку демодулятора

  **Форма вызова [`modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L28402):**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_demodulator_phase_error(input__q)
  ```

  **Реализация C:** [modem.shim.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-70)

  Источник: [liquid.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8958) · [Адаптер LMX: audio.lm2:28390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28390) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7aa78a2832133a0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_get_demodulator_phase_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28390)

- [`audio\dsp\modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L18036)

  Получите предполагаемую выборку передачи демодулятора

  **Форма вызова [`modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L18036):**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_demodulator_sample(input__q input__x_hat)
  ```

  **Реализация C:** [modem.shim.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-67)

  Источник: [liquid.h:8954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8954) · [Адаптер LMX: audio.lm2:18027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18027) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:18027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18027)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4688b16d6707063).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_get_demodulator_sample)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:18027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18027)

- [`audio\dsp\modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L28435)

  Получить схему модуляции модемного object

  **Форма вызова [`modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L28435):**

  ```lm2
  audio\dsp\liquid_dsp\modem_get_scheme(input__q)
  ```

  **Реализация C:** [modem.shim.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-54)

  Источник: [liquid.h:8911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8911) · [Адаптер LMX: audio.lm2:28429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28429) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28429)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_49f5783098ffafa6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_get_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28429)

- [`audio\dsp\modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L18051)

  Модулируйте входной символ (bit) и генерируйте выходную комплексную выборку

  **Форма вызова [`modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L18051):**

  ```lm2
  audio\dsp\liquid_dsp\modem_modulate(input__q input__s input__y)
  ```

  **Реализация C:** [modem.shim.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-57)

  Источник: [liquid.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8914) · [Адаптер LMX: audio.lm2:18041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18041) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:18041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18041)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aff1eeada5c50392).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_modulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:18041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18041)

- [`audio\dsp\modem_print`](../../docs/core_catalog/bindings/audio.lm2#L28418)

  Распечатать статус модема на стандартный вывод

  **Форма вызова [`modem_print`](../../docs/core_catalog/bindings/audio.lm2#L28418):**

  ```lm2
  audio\dsp\liquid_dsp\modem_print(input__q)
  ```

  **Реализация C:** [modem.shim.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-42)

  Источник: [liquid.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8897) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c82f05011a439d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406)

- [`audio\dsp\modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18022)

  Воссоздать схему модуляции, перераспределяя memory по мере необходимости.

  **Форма вызова [`modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18022):**

  ```lm2
  audio\dsp\liquid_dsp\modem_recreate(input__q input__scheme)
  ```

  **Реализация C:** [modem.shim.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-36)

  Источник: [liquid.h:8885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8885) · [Адаптер LMX: audio.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18014) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18014)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_641a4190453d0cf3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18014)

- [`audio\dsp\modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L28425)

  Сброс внутреннего состояния модемного object; обратите внимание, что это актуально только для type модуляции, которые сохраняют внутреннее состояние, таких как LIQUID_MODEM_DPSK4, поскольку большинство type линейной модуляции не имеют состояния.

  **Форма вызова [`modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L28425):**

  ```lm2
  audio\dsp\liquid_dsp\modem_reset(input__q)
  ```

  **Реализация C:** [modem.shim.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-45)

  Источник: [liquid.h:8900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8900) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d01ab6582b620db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28406)

- [`audio\dsp\modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28472)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28472):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_copy(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-234)

  Источник: [liquid.h:8891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8891) · [Адаптер LMX: audio.lm2:28466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28466) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28466)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_092d0f6edb0b93b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28466)

- [`audio\dsp\modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28600)

  object линейного модулятора/демодулятора (модема) FIXME: необходимо указать pointer модема и modemcf на одну и ту же структуру typedef struct MODEM(_s) * MODEM(); Создайте object цифрового модема с определенной схемой.

  **Форма вызова [`modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28600):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_create(input__scheme)
  ```

  **Реализация C:** [modem_common.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-139)

  Источник: [liquid.h:8869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8869) · [Адаптер LMX: audio.lm2:28593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28593) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28593)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8081a0747d7f5a56).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28593)

- [`audio\dsp\modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L22517)

  Создайте object линейного цифрового модема с произвольными точками созвездия, заданными внешней таблицей символов. Точки выборки предоставляются в виде сложных пар float и при необходимости преобразуются внутри страны.

  **Форма вызова [`modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L22517):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_create_arbitrary(input__table input__M)
  ```

  **Реализация C:** [modem_arb.proto.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_arb.proto.c&lang=ru#line-28)

  Источник: [liquid.h:8877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8877) · [Адаптер LMX: audio.lm2:22508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22508) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:22508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22508)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_11f98708d6cac3e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_create_arbitrary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:22508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22508)

- [`audio\dsp\modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L18069)

  Демодулируйте входную выборку и обеспечьте оценку максимального правдоподобия символа, который бы ее сгенерировал.

  **Форма вызова [`modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L18069):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_demodulate(input__q input__x input__s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Демодулируйте входную выборку и обеспечьте оценку максимального правдоподобия символа, который бы ее сгенерировал. Выходные данные представляют собой значение жесткого решения для входной выборки. Это эффективно достигается за счет использования преимуществ симметрии большинства type модуляции. Например, квадратурная и прямоугольная квадратурная амплитудная модуляция с кодированием Грея может использовать поиск пополам независимо от синфазного и квадратурного каналов. Однако схемы произвольной модуляции относительно медленны для больших type модуляции, поскольку демодулятор должен вычислить расстояние между полученной выборкой и всеми возможными символами, чтобы получить оптимальный символ.

  </details>

  **Реализация C:** [modem_common.proto.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-422)

  Источник: [liquid.h:8922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8922) · [Адаптер LMX: audio.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18056) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18056)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97703d564adb2b09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_demodulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18056)

- [`audio\dsp\modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L18087)

  Демодулируйте входную выборку и предоставьте (приблизительный) логарифмический коэффициент правдоподобия (LLR, мягкие bit) в качестве выходных данных. Подобно method демодуляции с жестким решением, он эффективно вычисляется для большинства type модуляции.

  **Форма вызова [`modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L18087):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_demodulate_soft(input__q input__x input__s input__soft_bits)
  ```

  **Реализация C:** [modem_common.proto.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-431)

  Источник: [liquid.h:8941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8941) · [Адаптер LMX: audio.lm2:18074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18074) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18074)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_233bfe7316b08a7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_demodulate_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18074)

- [`audio\dsp\modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28498)

  Уничтожить object модема, освободив всю выделенную memory.

  **Форма вызова [`modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28498):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_destroy(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-276)

  Источник: [liquid.h:8894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8894) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_960e8ad2d18e71e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492)

- [`audio\dsp\modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L28537)

  Получить количество bit на символ (bit/с) object модема

  **Форма вызова [`modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L28537):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_bps(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-373)

  Источник: [liquid.h:8908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8908) · [Адаптер LMX: audio.lm2:28525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28525) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28525)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e19bca473a17a08a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_get_bps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28525)

- [`audio\dsp\modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L28482)

  Получите величину вектора ошибок демодулятора

  **Форма вызова [`modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L28482):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_demodulator_evm(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-573)

  Источник: [liquid.h:8961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8961) · [Адаптер LMX: audio.lm2:28476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28476) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28476)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_871b86e05993e54a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_get_demodulator_evm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28476)

- [`audio\dsp\modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L28488)

  Получить фазовую ошибку демодулятора

  **Форма вызова [`modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L28488):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_demodulator_phase_error(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-567)

  Источник: [liquid.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8958) · [Адаптер LMX: audio.lm2:28476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28476) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28476)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8690fc66cd27d71e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_get_demodulator_phase_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28476)

- [`audio\dsp\modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L18114)

  Получите предполагаемую выборку передачи демодулятора

  **Форма вызова [`modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L18114):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_demodulator_sample(input__q input__x_hat)
  ```

  **Реализация C:** [modem_common.proto.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-559)

  Источник: [liquid.h:8954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8954) · [Адаптер LMX: audio.lm2:18105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18105) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18105)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eab5b8ad7cecb171).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_get_demodulator_sample)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18105)

- [`audio\dsp\modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L28521)

  Получить схему модуляции модемного object

  **Форма вызова [`modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L28521):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_get_scheme(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-379)

  Источник: [liquid.h:8911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8911) · [Адаптер LMX: audio.lm2:28515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28515) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28515)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d88c436978ad40d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_get_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28515)

- [`audio\dsp\modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L18129)

  Модулируйте входной символ (bit) и генерируйте выходную комплексную выборку

  **Форма вызова [`modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L18129):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_modulate(input__q input__s input__y)
  ```

  **Реализация C:** [modem_common.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-388)

  Источник: [liquid.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8914) · [Адаптер LMX: audio.lm2:18119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18119) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18119)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b422854f6e04eff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_modulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18119)

- [`audio\dsp\modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28504)

  Распечатать статус модема на стандартный вывод

  **Форма вызова [`modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28504):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_print(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-301)

  Источник: [liquid.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8897) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f714d38b2542c17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492)

- [`audio\dsp\modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18100)

  Воссоздать схему модуляции, перераспределяя memory по мере необходимости.

  **Форма вызова [`modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18100):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_recreate(input__q input__scheme)
  ```

  **Реализация C:** [modem_common.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-219)

  Источник: [liquid.h:8885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8885) · [Адаптер LMX: audio.lm2:18092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18092) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3aa22456b1302e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:18092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18092)

- [`audio\dsp\modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28511)

  Сброс внутреннего состояния модемного object; обратите внимание, что это актуально только для type модуляции, которые сохраняют внутреннее состояние, таких как LIQUID_MODEM_DPSK4, поскольку большинство type линейной модуляции не имеют состояния.

  **Форма вызова [`modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28511):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_reset(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-309)

  Источник: [liquid.h:8900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8900) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1be1760d240694ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28492)

<a id="family-dsp-detector"></a>
### Обнаружение и синхронизация последовательности

| Аргументы | Назначение и использование |
| --- | --- |
| `_sequence`, `_sequence_len`, `_seq`, `_seq_len` | Известная последовательность символов/отсчётов и её длина. |
| `_k`, `_m`, `_beta`, `_bps`, `_h`, `_type`, `_ftype`, `_cpfsk_type` | Параметры формирования эталона: отсчёты на символ, задержка, roll-off, разрядность и тип модуляции. |
| `_callback`, `_context` | Callback обнаружения и пользовательские данные. |

- [`audio\dsp\qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L23530)

  создать детектор из последовательности символов CP-FSK  (при условии, что один bit/символ)

  **Форма вызова [`qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L23530):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_create_cpfsk(input__sequence input__sequence_len input__bps input__h input__k input__m input__beta input__type)
  ```

  **Реализация C:** [qdetector.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-228)

  Источник: [liquid.h:7046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7046) · [Адаптер LMX: audio.lm2:23510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23510) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [Адаптер LMX: audio.lm2:23510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23510)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4883924e8ef4a03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7132 (liquid_dsp: qdetector_cccf_create_cpfsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [Адаптер LMX: audio.lm2:23510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23510)

- [`audio\dsp\qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L23572)

  создать детектор из последовательности символов GMSK

  **Форма вызова [`qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L23572):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_create_gmsk(input__sequence input__sequence_len input__k input__m input__beta)
  ```

  <a id="worked-capi_dca768f913b14233"></a>
  **Пример на LMX · `qdetector_cccf_create_gmsk`**

  Соберём входные данные для `qdetector_cccf_create_gmsk` в одном описании метода.

  ```lm2
  ReadQdetectorCccfCreateGmsk:
      @uchar: _sequence
      uint: _sequence_len
      uint: _k
      uint: _m
      float: _beta
      return: audio\dsp\liquid_dsp\qdetector_cccf
      run:
          return: audio\dsp\liquid_dsp\qdetector_cccf_create_gmsk(_sequence _sequence_len _k _m _beta)
  ```

  При вызове `run` получим значение типа `qdetector_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [qdetector.proto.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-184)

  Источник: [liquid.h:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7034) · [Адаптер LMX: audio.lm2:23558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23558) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [Адаптер LMX: audio.lm2:23558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23558)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dca768f913b14233).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7132 (liquid_dsp: qdetector_cccf_create_gmsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [Адаптер LMX: audio.lm2:23558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23558)

- [`audio\dsp\qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L23357)

  создать детектор с последовательностью символов CP-FSK

  **Форма вызова [`qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L23357):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_create_cpfsk(input__seq input__seq_len input__ftype input__bps input__h input__k input__m input__beta input__cpfsk_type input__callback input__context)
  ```

  **Реализация C:** [qdsync.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-135)

  Источник: [liquid.h:7177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7177) · [Адаптер LMX: audio.lm2:23331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23331) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [Адаптер LMX: audio.lm2:23331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23331)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40167cdf59b63cd4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7270 (liquid_dsp: qdsync_cccf_create_cpfsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [Адаптер LMX: audio.lm2:23331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23331)

<a id="family-dsp-packet"></a>
### Пакеты и кодирование полезных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload`, `_payload_len` | Полезные данные и размер в байтах; encode читает их, decode восстанавливает. |
| `_frame`, `_syms`, `_bits`, `_symbol` | Кодированный кадр, массив символов или биты для выбранного этапа обработки. |
| `_check`, `_fec0`, `_fec1`, `_ms` | Проверка целостности, внутреннее/внешнее FEC и схема модуляции. |

- [`audio\dsp\qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L19462)

  Настроить object с определенными parameter LIQUID_FEC_GOLAY2412

  **Форма вызова [`qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L19462):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_configure(input__q input__payload_len input__check input__fec0 input__fec1 input__ms)
  ```

  **Реализация C:** [qpacketmodem.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-149)

  Источник: [liquid.h:5844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5844) · [Адаптер LMX: audio.lm2:19446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19446) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19446)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59a99334ae7e0444).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_configure)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19446)

- [`audio\dsp\qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L30121)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L30121):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_copy(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-89)

  Источник: [liquid.h:5832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5832) · [Адаптер LMX: audio.lm2:30115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30115) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30115)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2421f8edd7f1d401).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30115)

- [`audio\dsp\qpacketmodem_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e419a2780e328a3)

  **Форма вызова `qpacketmodem_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [qpacketmodem.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-49)

  Источник: [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Описание LMX: acoustic_liquid_dsp.lmx:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2284)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e419a2780e328a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Описание LMX: acoustic_liquid_dsp.lmx:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2284)

- [`audio\dsp\qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L19388)

  декодировать packet из модулированных выборок frame, возвращая flag, если CRC прошел, используя декодирование с жестким решением. _return: flag, указывающий, прошла ли проверка целостности данных

  **Форма вызова [`qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L19388):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode(input__q input__frame input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-308)

  Источник: [liquid.h:5918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5918) · [Адаптер LMX: audio.lm2:19377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19377) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_064824e0a5f84d5b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19377)

- [`audio\dsp\qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L19426)

  декодировать packet из демодулированных bit frame (декодирование с мягким решением)

  **Форма вызова [`qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L19426):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_bits(input__q input__bits input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-278)

  Источник: [liquid.h:5902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5902) · [Адаптер LMX: audio.lm2:19416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19416) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19416)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_185ca446fc739c06).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_decode_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19416)

- [`audio\dsp\qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L19397)

  декодировать packet из модулированных выборок frame, возвращая flag, если CRC прошел с использованием декодирования с мягким решением. _return: flag, указывающий, прошла ли проверка целостности данных

  **Форма вызова [`qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L19397):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_soft(input__q input__frame input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-345)

  Источник: [liquid.h:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5928) · [Адаптер LMX: audio.lm2:19377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19377) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93729b02c5543e32).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_decode_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19377)

- [`audio\dsp\qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L19411)

  Декодируйте весь packet, предполагая, что весь frame был получен. _return: flag, указывающий, прошла ли проверка целостности данных.

  **Форма вызова [`qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L19411):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_soft_payload(input__q input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-386)

  Источник: [liquid.h:5946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5946) · [Адаптер LMX: audio.lm2:19402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19402) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19402)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_149980805048cc4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_decode_soft_payload)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19402)

- [`audio\dsp\qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L19372)

  декодировать символ из модулированных выборок frame, возвращая flag, если все символы получены. _return: flag, указывающий, были ли получены все символы.

  **Форма вызова [`qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L19372):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_soft_sym(input__q input__symbol)
  ```

  **Реализация C:** [qpacketmodem.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-377)

  Источник: [liquid.h:5938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5938) · [Адаптер LMX: audio.lm2:19363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19363) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_330d51cd3e94a8ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_decode_soft_sym)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19363)

- [`audio\dsp\qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L19441)

  декодировать packet из index демодулированных символов frame (декодирование с жестким решением) [размер: frame_len x 1] _return : flag, указывающий, прошла ли проверка целостности данных

  **Форма вызова [`qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L19441):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_decode_syms(input__q input__syms input__payload)
  ```

  **Реализация C:** [qpacketmodem.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-259)

  Источник: [liquid.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5891) · [Адаптер LMX: audio.lm2:19430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19430) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19430)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1913b8cd7841c474).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_decode_syms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19430)

- [`audio\dsp\qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30147)

  Уничтожить object, освободив всю выделенную memory

  **Форма вызова [`qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30147):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_destroy(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-112)

  Источник: [liquid.h:5835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5835) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b9f2d008344dac5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141)

- [`audio\dsp\qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L19343)

  кодировать и модулировать packet в модулированные образцы frame

  **Форма вызова [`qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L19343):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_encode(input__q input__payload input__frame)
  ```

  **Реализация C:** [qpacketmodem.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-290)

  Источник: [liquid.h:5910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5910) · [Адаптер LMX: audio.lm2:19333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19333) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e44fc4a4e79a2198).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19333)

- [`audio\dsp\qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L19358)

  кодировать packet в немодулированные index символов frame

  **Форма вызова [`qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L19358):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_encode_syms(input__q input__payload input__syms)
  ```

  **Реализация C:** [qpacketmodem.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-234)

  Источник: [liquid.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5883) · [Адаптер LMX: audio.lm2:19348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19348) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19348)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7110eca7463e597d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_encode_syms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:19348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19348)

- [`audio\dsp\qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L30169)

  Получите проверку целостности данных, например. LIQUID_CRC_32

  **Форма вызова [`qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L30169):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_crc(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-200)

  Источник: [liquid.h:5865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5865) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_936f57fd3d850f42).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_get_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

- [`audio\dsp\qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L30131)

  Получите величину вектора ошибок демодулятора после получения frame

  **Форма вызова [`qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L30131):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_demodulator_evm(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-225)

  Источник: [liquid.h:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5880) · [Адаптер LMX: audio.lm2:30125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30125) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29dd4a71316ef4bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_get_demodulator_evm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30125)

- [`audio\dsp\qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L30137)

  Получить фазовую ошибку демодулятора (мгновенную) [радианы]

  **Форма вызова [`qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L30137):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_demodulator_phase_error(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-220)

  Источник: [liquid.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5877) · [Адаптер LMX: audio.lm2:30125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30125) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a3fe1ce398d90f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_get_demodulator_phase_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30125)

- [`audio\dsp\qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L30175)

  Получите внутреннюю схему прямого исправления ошибок, например. LIQUID_GOLAY_2412

  **Форма вызова [`qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L30175):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_fec0(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-205)

  Источник: [liquid.h:5868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5868) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ddd3148624240e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_get_fec0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

- [`audio\dsp\qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L30181)

  Получите внешнюю схему прямого исправления ошибок, например. LIQUID_GOLAY_2412

  **Форма вызова [`qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L30181):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_fec1(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-210)

  Источник: [liquid.h:5871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5871) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc04259f49d73ab8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_get_fec1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

- [`audio\dsp\qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L30187)

  Получить длину закодированного frame в символах

  **Форма вызова [`qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L30187):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_frame_len(input__q)
  ```

  <a id="worked-capi_3c8337971b91aafc"></a>
  **Пример на LMX · `qpacketmodem_get_frame_len`**

  Сравним результат `qpacketmodem_get_frame_len` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\qpacketmodem_get_frame_len(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [qpacketmodem.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-188)

  Источник: [liquid.h:5859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5859) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3c8337971b91aafc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

- [`audio\dsp\qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L30193)

  Получите схему модуляции, например. LIQUID_MODEM_QPSK

  **Форма вызова [`qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L30193):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_modscheme(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-215)

  Источник: [liquid.h:5874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5874) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f6d27ca2f226ec2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_get_modscheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

- [`audio\dsp\qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L30199)

  Получить длину незакодированной/декодированной payload (в byte)

  **Форма вызова [`qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L30199):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_get_payload_len(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-194)

  Источник: [liquid.h:5862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5862) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ba17ea0dd795b89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_get_payload_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30163)

- [`audio\dsp\qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L30153)

  Распечатать статус модема на стандартный вывод

  **Форма вызова [`qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L30153):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_print(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-133)

  Источник: [liquid.h:5838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5838) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a4e00fe735d5f5c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141)

- [`audio\dsp\qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L30159)

  Сброс внутреннего состояния модемного object

  **Форма вызова [`qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L30159):**

  ```lm2
  audio\dsp\liquid_dsp\qpacketmodem_reset(input__q)
  ```

  **Реализация C:** [qpacketmodem.proto.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=ru#line-127)

  Источник: [liquid.h:5841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5841) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8097f497f3583324).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5953 (liquid_dsp: qpacketmodem_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:30141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30141)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
