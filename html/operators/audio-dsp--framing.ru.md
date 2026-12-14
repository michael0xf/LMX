# Кадры и пакетная передача

Кадры и пакетная передача — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Генератор кадра объединяет заголовок, полезные данные и параметры защиты в сигнал. Синхронизатор принимает поток отсчётов, обнаруживает кадр и передаёт декодированные данные вместе с результатами проверки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4720) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-framing"></a>
## Кадры и пакетная передача

Построение и распознавание кадров и пакетов передачи.


<a id="family-dsp-packet"></a>
### Пакеты и кодирование полезных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_p`, `_pkt`, `_packet`, `_msg`, `_msg_dec`, `_dec_msg_len` | Packetizer, кодированный пакет и исходные/декодированные байты; `_dec_msg_len` — длина полезных данных. |
| `_crc`, `_fec0`, `_fec1` | Вид CRC и два уровня кодирования с исправлением ошибок. |
| `_callback`, `_userdata` | Callback завершённого кадра и пользовательские данные. |
| `_bps`, `_k`, `_m` | Битов на символ, отсчётов на символ и задержка фильтра в символах. |

- [`audio\dsp\bpacketgen_create`](../../docs/core_catalog/bindings/audio.lm2#L26066)

  создать object bpacketgen

  **Форма вызова [`bpacketgen_create`](../../docs/core_catalog/bindings/audio.lm2#L26066):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_create(input__m input__dec_msg_len input__crc input__fec0 input__fec1)
  ```

  **Реализация C:** [bpacketgen.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-75)

  Источник: [bpacketgen.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-69) · [liquid.h:6315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6315) · [Адаптер LMX: audio.lm2:26055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6747a2bb8f269ca3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6321 (liquid_dsp: bpacketgen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6321) · [Адаптер LMX: audio.lm2:26055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26055)

- [`audio\dsp\bpacketgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5382)

  уничтожить object bpacketgen, освободив всю внутренне выделенную memory

  **Форма вызова [`bpacketgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5382):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_destroy(input__q)
  ```

  **Реализация C:** [bpacketgen.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-184)

  Источник: [bpacketgen.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-183) · [liquid.h:6341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6341) · [Адаптер LMX: audio.lm2:5377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ebb598b31617b51).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6342 (liquid_dsp: bpacketgen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6342) · [Адаптер LMX: audio.lm2:5377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5377)

- [`audio\dsp\bpacketgen_encode`](../../docs/core_catalog/bindings/audio.lm2#L10282)

  Закодируйте необработанное сообщение в packet, пригодный для передачи.

  **Форма вызова [`bpacketgen_encode`](../../docs/core_catalog/bindings/audio.lm2#L10282):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_encode(input__q input__msg_dec input__packet)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  кодировать packet

  </details>

  **Реализация C:** [bpacketgen.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-221)

  Источник: [bpacketgen.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-220) · [liquid.h:6350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6350) · [Адаптер LMX: audio.lm2:10274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10274)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_133af82249948e60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6354 (liquid_dsp: bpacketgen_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6354) · [Адаптер LMX: audio.lm2:10274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10274)

- [`audio\dsp\bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/audio.lm2#L5373)

  возвращаемая длина полного packet

  **Форма вызова [`bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/audio.lm2#L5373):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_get_packet_len(input__q)
  ```

  <a id="worked-capi_a2d1a1fc5c72f1bd"></a>
  **Пример на LMX · `bpacketgen_get_packet_len`**

  Сравним результат `bpacketgen_get_packet_len` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\bpacketgen_get_packet_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [bpacketgen.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-215)

  Источник: [bpacketgen.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-214) · [liquid.h:6347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6347) · [Адаптер LMX: audio.lm2:5367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5367)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2d1a1fc5c72f1bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6348 (liquid_dsp: bpacketgen_get_packet_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6348) · [Адаптер LMX: audio.lm2:5367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5367)

- [`audio\dsp\bpacketgen_print`](../../docs/core_catalog/bindings/audio.lm2#L5388)

  вывести внутренние данные bpacketgen на стандартный вывод

  **Форма вызова [`bpacketgen_print`](../../docs/core_catalog/bindings/audio.lm2#L5388):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренние данные bpacketgen

  </details>

  **Реализация C:** [bpacketgen.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-199)

  Источник: [bpacketgen.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-198) · [liquid.h:6344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6344) · [Адаптер LMX: audio.lm2:5377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_585c0b61e86d6c38).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6345 (liquid_dsp: bpacketgen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6345) · [Адаптер LMX: audio.lm2:5377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5377)

- [`audio\dsp\bpacketgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10300)

  воссоздать object bpacketgen из старого object

  **Форма вызова [`bpacketgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10300):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_recreate(input__q input__m input__dec_msg_len input__crc input__fec0 input__fec1)
  ```

  **Реализация C:** [bpacketgen.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-136)

  Источник: [bpacketgen.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=ru#line-129) · [liquid.h:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6327) · [Адаптер LMX: audio.lm2:10287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10287)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6dbe54c6eb169a21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6334 (liquid_dsp: bpacketgen_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6334) · [Адаптер LMX: audio.lm2:10287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10287)

- [`audio\dsp\bpacketsync_create`](../../docs/core_catalog/bindings/audio.lm2#L24265)

  Создайте object bpacketsync, подходящий для восстановления данных из object bpacketgen.

  **Форма вызова [`bpacketsync_create`](../../docs/core_catalog/bindings/audio.lm2#L24265):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_create(input__m input__callback input__userdata)
  ```

  **Реализация C:** [bpacketsync.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-102)

  Источник: [liquid.h:6368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6368) · [Адаптер LMX: audio.lm2:24255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24255) · [liquid.h:6372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6372) · [Адаптер LMX: audio.lm2:24255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24255)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_26d73b5f92bcfc39).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6372 (liquid_dsp: bpacketsync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6372) · [Адаптер LMX: audio.lm2:24255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24255)

- [`audio\dsp\bpacketsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5399)

  уничтожить object bpacketsync, освободив всю внутренне выделенную memory

  **Форма вызова [`bpacketsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5399):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_destroy(input__q)
  ```

  **Реализация C:** [bpacketsync.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-161)

  Источник: [liquid.h:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6376) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393) · [liquid.h:6377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6377) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_79c46ba2dfd694ff).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6377 (liquid_dsp: bpacketsync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6377) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393)

- [`audio\dsp\bpacketsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L10315)

  запустить синхронизатор для array входных byte

  **Форма вызова [`bpacketsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L10315):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_execute(input__q input__bytes input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  запустить синхронизатор для array входных byte

  </details>

  **Реализация C:** [bpacketsync.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-216)

  Источник: [bpacketsync.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-212) · [liquid.h:6385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6385) · [Адаптер LMX: audio.lm2:10305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10305)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fe060d6fb4748e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6389 (liquid_dsp: bpacketsync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6389) · [Адаптер LMX: audio.lm2:10305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10305)

- [`audio\dsp\bpacketsync_execute_bit`](../../docs/core_catalog/bindings/audio.lm2#L10328)

  выполнять по одному bit за раз

  **Форма вызова [`bpacketsync_execute_bit`](../../docs/core_catalog/bindings/audio.lm2#L10328):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_execute_bit(input__q input__bit)
  ```

  **Реализация C:** [bpacketsync.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-268)

  Источник: [bpacketsync.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-267) · [liquid.h:6407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6407) · [Адаптер LMX: audio.lm2:10320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10320)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41cb57fe7ad44a43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6408 (liquid_dsp: bpacketsync_execute_bit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6408) · [Адаптер LMX: audio.lm2:10320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10320)

- [`audio\dsp\bpacketsync_execute_byte`](../../docs/core_catalog/bindings/audio.lm2#L10340)

  запустить синхронизатор для входного byte

  **Форма вызова [`bpacketsync_execute_byte`](../../docs/core_catalog/bindings/audio.lm2#L10340):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_execute_byte(input__q input__byte)
  ```

  **Реализация C:** [bpacketsync.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-229)

  Источник: [bpacketsync.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-226) · [liquid.h:6393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6393) · [Адаптер LMX: audio.lm2:10332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10332)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f4eeee04f222a68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6396 (liquid_dsp: bpacketsync_execute_byte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6396) · [Адаптер LMX: audio.lm2:10332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10332)

- [`audio\dsp\bpacketsync_execute_sym`](../../docs/core_catalog/bindings/audio.lm2#L10355)

  запустить синхронизатор для входного символа

  **Форма вызова [`bpacketsync_execute_sym`](../../docs/core_catalog/bindings/audio.lm2#L10355):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_execute_sym(input__q input__sym input__bps)
  ```

  **Реализация C:** [bpacketsync.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-247)

  Источник: [bpacketsync.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-243) · [liquid.h:6399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6399) · [Адаптер LMX: audio.lm2:10345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10345)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c56713786f019091).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6403 (liquid_dsp: bpacketsync_execute_sym)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6403) · [Адаптер LMX: audio.lm2:10345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10345)

- [`audio\dsp\bpacketsync_print`](../../docs/core_catalog/bindings/audio.lm2#L5405)

  вывести внутренние данные bpacketsync на стандартный вывод

  **Форма вызова [`bpacketsync_print`](../../docs/core_catalog/bindings/audio.lm2#L5405):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_print(input__q)
  ```

  **Реализация C:** [bpacketsync.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-180)

  Источник: [liquid.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6379) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393) · [liquid.h:6380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6380) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d253a18adb19e08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6380 (liquid_dsp: bpacketsync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6380) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393)

- [`audio\dsp\bpacketsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L5411)

  сбросить внутреннее состояние bpacketsync

  **Форма вызова [`bpacketsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L5411):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_reset(input__q)
  ```

  **Реализация C:** [bpacketsync.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=ru#line-196)

  Источник: [liquid.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6382) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393) · [liquid.h:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6383) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_16f2091788146f74).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6383 (liquid_dsp: bpacketsync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6383) · [Адаптер LMX: audio.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5393)

- [`audio\dsp\packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L24827)

  Вычислите количество декодированных byte перед пакетизацией

  **Форма вызова [`packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L24827):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_compute_dec_msg_len(input__k input__crc input__fec0 input__fec1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет количество декодированных byte перед пакетизацией

  </details>

  **Реализация C:** [packetizer.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-85)

  Источник: [packetizer.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-79) · [liquid.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1891) · [Адаптер LMX: audio.lm2:24817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e0509ea2792cc8c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1896 (liquid_dsp: packetizer_compute_dec_msg_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1896) · [Адаптер LMX: audio.lm2:24817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24817)

- [`audio\dsp\packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L24841)

  Вычислить количество закодированных byte после пакетирования

  **Форма вызова [`packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L24841):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_compute_enc_msg_len(input__n input__crc input__fec0 input__fec1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет количество закодированных byte после пакетирования

  </details>

  **Реализация C:** [packetizer.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-67)

  Источник: [packetizer.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-61) · [liquid.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1881) · [Адаптер LMX: audio.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24831)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c47abccfc805e552).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1886 (liquid_dsp: packetizer_compute_enc_msg_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1886) · [Адаптер LMX: audio.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24831)

- [`audio\dsp\packetizer_copy`](../../docs/core_catalog/bindings/audio.lm2#L27783)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`packetizer_copy`](../../docs/core_catalog/bindings/audio.lm2#L27783):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_copy(input__p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object пакетизатора

  </details>

  **Реализация C:** [packetizer.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-202)

  Источник: [packetizer.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-201) · [liquid.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1923) · [Адаптер LMX: audio.lm2:27777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27777)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a6f2389048a44115).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1924 (liquid_dsp: packetizer_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1924) · [Адаптер LMX: audio.lm2:27777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27777)

- [`audio\dsp\packetizer_create`](../../docs/core_catalog/bindings/audio.lm2#L24813)

  Создать object пакетизатора _n: количество некодированных входных byte.

  **Форма вызова [`packetizer_create`](../../docs/core_catalog/bindings/audio.lm2#L24813):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_create(input__dec_msg_len input__crc input__fec0 input__fec1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object пакетизатора

  _n: количество некодированных входных byte

  </details>

  **Реализация C:** [packetizer.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-118)

  Источник: [packetizer.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-112) · [liquid.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1901) · [Адаптер LMX: audio.lm2:24803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24803)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d118b98c0e191797).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1906 (liquid_dsp: packetizer_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1906) · [Адаптер LMX: audio.lm2:24803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24803)

- [`audio\dsp\packetizer_decode`](../../docs/core_catalog/bindings/audio.lm2#L17797)

  Запустите пакетизатор для декодирования входного сообщения и возврата проверки достоверности результирующих данных.

  **Форма вызова [`packetizer_decode`](../../docs/core_catalog/bindings/audio.lm2#L17797):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_decode(input__p input__pkt input__msg)
  ```

  **Реализация C:** [packetizer.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-346)

  Источник: [packetizer.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-340) · [liquid.h:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1957) · [Адаптер LMX: audio.lm2:17787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17787)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9422f941002f9d70).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1963 (liquid_dsp: packetizer_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1963) · [Адаптер LMX: audio.lm2:17787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17787)

- [`audio\dsp\packetizer_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L17805)

  Запустите пакетизатор для декодирования входного сообщения и возврата проверки достоверности результирующих данных.

  **Форма вызова [`packetizer_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L17805):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_decode_soft(input__p input__pkt input__msg)
  ```

  **Реализация C:** [packetizer.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-395)

  Источник: [packetizer.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-389) · [liquid.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1967) · [Адаптер LMX: audio.lm2:17787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17787)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f1f159b64407bdc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1973 (liquid_dsp: packetizer_decode_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1973) · [Адаптер LMX: audio.lm2:17787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17787)

- [`audio\dsp\packetizer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27819)

  Уничтожить object пакетизатора

  **Форма вызова [`packetizer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27819):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_destroy(input__p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object пакетизатора

  </details>

  **Реализация C:** [packetizer.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-218)

  Источник: [packetizer.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-217) · [liquid.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1926) · [Адаптер LMX: audio.lm2:27813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27813)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc9255af44f3c9d7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1927 (liquid_dsp: packetizer_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1927) · [Адаптер LMX: audio.lm2:27813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27813)

- [`audio\dsp\packetizer_encode`](../../docs/core_catalog/bindings/audio.lm2#L17783)

  Выполнить пакетизатор входного сообщения

  **Форма вызова [`packetizer_encode`](../../docs/core_catalog/bindings/audio.lm2#L17783):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_encode(input__p input__msg input__pkt)
  ```

  **Реализация C:** [packetizer.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-293)

  Источник: [packetizer.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-288) · [liquid.h:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1948) · [Адаптер LMX: audio.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17773)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a56081a7beeff72).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1953 (liquid_dsp: packetizer_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1953) · [Адаптер LMX: audio.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17773)

- [`audio\dsp\packetizer_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L27793)

  Получить указанную проверку целостности данных

  **Форма вызова [`packetizer_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L27793):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_crc(input__p)
  ```

  **Реализация C:** [packetizer.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-273)

  Источник: [liquid.h:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1938) · [Адаптер LMX: audio.lm2:27787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27787) · [liquid.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1939) · [Адаптер LMX: audio.lm2:27787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27787)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3c343c4337a5d452).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1939 (liquid_dsp: packetizer_get_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1939) · [Адаптер LMX: audio.lm2:27787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27787)

- [`audio\dsp\packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L27835)

  Получить длину декодированного сообщения

  **Форма вызова [`packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L27835):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_dec_msg_len(input__p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину декодированного сообщения

  </details>

  **Реализация C:** [packetizer.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-262)

  Источник: [packetizer.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-261) · [liquid.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1932) · [Адаптер LMX: audio.lm2:27829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27829)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2c1631c41a251fa8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1933 (liquid_dsp: packetizer_get_dec_msg_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1933) · [Адаптер LMX: audio.lm2:27829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27829)

- [`audio\dsp\packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L27841)

  Получить длину закодированного сообщения

  **Форма вызова [`packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L27841):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_enc_msg_len(input__p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину закодированного сообщения

  </details>

  **Реализация C:** [packetizer.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-268)

  Источник: [packetizer.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-267) · [liquid.h:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1935) · [Адаптер LMX: audio.lm2:27829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27829)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d04faf613e0a7352).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1936 (liquid_dsp: packetizer_get_enc_msg_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1936) · [Адаптер LMX: audio.lm2:27829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27829)

- [`audio\dsp\packetizer_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L27803)

  Получите указанную внутреннюю схему прямого исправления ошибок.

  **Форма вызова [`packetizer_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L27803):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_fec0(input__p)
  ```

  **Реализация C:** [packetizer.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-278)

  Источник: [liquid.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1941) · [Адаптер LMX: audio.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27797) · [liquid.h:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1942) · [Адаптер LMX: audio.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27797)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0368a190a724cbcd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1942 (liquid_dsp: packetizer_get_fec0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1942) · [Адаптер LMX: audio.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27797)

- [`audio\dsp\packetizer_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L27809)

  Получить указанную внешнюю схему прямого исправления ошибок

  **Форма вызова [`packetizer_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L27809):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_fec1(input__p)
  ```

  **Реализация C:** [packetizer.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-283)

  Источник: [liquid.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1944) · [Адаптер LMX: audio.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27797) · [liquid.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1945) · [Адаптер LMX: audio.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27797)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b261a0a3eb0349aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1945 (liquid_dsp: packetizer_get_fec1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1945) · [Адаптер LMX: audio.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27797)

- [`audio\dsp\packetizer_print`](../../docs/core_catalog/bindings/audio.lm2#L27825)

  Распечатать внутренние данные object пакетизатора

  **Форма вызова [`packetizer_print`](../../docs/core_catalog/bindings/audio.lm2#L27825):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_print(input__p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренние данные object пакетизатора

  </details>

  **Реализация C:** [packetizer.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-243)

  Источник: [packetizer.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-242) · [liquid.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1929) · [Адаптер LMX: audio.lm2:27813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27813)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82d5ea15fcb2071b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1930 (liquid_dsp: packetizer_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1930) · [Адаптер LMX: audio.lm2:27813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27813)

- [`audio\dsp\packetizer_recreate`](../../docs/core_catalog/bindings/audio.lm2#L17822)

  Воссоздать object пакетизатора _n: количество некодированных входных byte.

  **Форма вызова [`packetizer_recreate`](../../docs/core_catalog/bindings/audio.lm2#L17822):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_recreate(input__p input__dec_msg_len input__crc input__fec0 input__fec1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать object пакетизатора

  _n: количество некодированных входных byte

  </details>

  **Реализация C:** [packetizer.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-174)

  Источник: [packetizer.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=ru#line-167) · [liquid.h:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1911) · [Адаптер LMX: audio.lm2:17810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17810)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_656d0e9a5909199e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1917 (liquid_dsp: packetizer_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1917) · [Адаптер LMX: audio.lm2:17810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17810)

<a id="family-dsp-frame"></a>
### Формирование и приём кадров

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_header`, `_payload`, `_payload_len` | Заголовок, полезные байты и их длина при сборке кадра. |
| `_props`, `_soft`, `_threshold` | Настройки формата кадра, режим мягких решений и порог обнаружения. |
| `_x`, `_buf`, `_buffer`, `_n`, `_len`, `_buf_len`, `_buffer_len` | Входные/выходные отсчёты и длина блока; генератор пишет кадр в сигнал, синхронизатор читает сигнал. |
| `_callback`, `_userdata`, `_context` | Callback обнаруженного кадра и передаваемые ему пользовательские данные. |
| `_stats`, `_filename` | Статистика декодирования и имя файла для диагностического вывода. |

- [`audio\dsp\dsssframe64gen_copy`](../../docs/core_catalog/bindings/audio.lm2#L6288)

  копировать object

  **Форма вызова [`dsssframe64gen_copy`](../../docs/core_catalog/bindings/audio.lm2#L6288):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_copy(input_q_orig)
  ```

  **Реализация C:** [dsssframe64gen.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-93)

  Источник: [dsssframe64gen.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-92) · [liquid.h:6650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6650) · [Адаптер LMX: audio.lm2:6282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6282)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_188b94ea28bc2683).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6651 (liquid_dsp: dsssframe64gen_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6651) · [Адаптер LMX: audio.lm2:6282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6282)

- [`audio\dsp\dsssframe64gen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5b5409f92039cc4)

  создать object dsssframe64gen

  **Форма вызова `dsssframe64gen_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [dsssframe64gen.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-53)

  Источник: [liquid.h:6647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6647) · [Описание LMX: acoustic_liquid_dsp.lmx:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-766) · [liquid.h:6648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6648) · [Описание LMX: acoustic_liquid_dsp.lmx:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-766)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5b5409f92039cc4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6648 (liquid_dsp: dsssframe64gen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6648) · [Описание LMX: acoustic_liquid_dsp.lmx:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-766)

- [`audio\dsp\dsssframe64gen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6262)

  уничтожить object dsssframe64gen

  **Форма вызова [`dsssframe64gen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6262):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_destroy(input__q)
  ```

  **Реализация C:** [dsssframe64gen.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-112)

  Источник: [dsssframe64gen.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-111) · [liquid.h:6653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6653) · [Адаптер LMX: audio.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6256)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_588e0fd3f4624550).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6654 (liquid_dsp: dsssframe64gen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6654) · [Адаптер LMX: audio.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6256)

- [`audio\dsp\dsssframe64gen_execute`](../../docs/core_catalog/bindings/audio.lm2#L11180)

  создать frame _frame : выходные образцы frame, [размер: dsssframegen64gen_get_frame_len() x 1]

  **Форма вызова [`dsssframe64gen_execute`](../../docs/core_catalog/bindings/audio.lm2#L11180):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_execute(input__q input__header input__payload input__buf)
  ```

  **Реализация C:** [dsssframe64gen.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-144)

  Источник: [liquid.h:6662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6662) · [Адаптер LMX: audio.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11169) · [liquid.h:6667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6667) · [Адаптер LMX: audio.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11169)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b1bdd55cbec5a972).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6667 (liquid_dsp: dsssframe64gen_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6667) · [Адаптер LMX: audio.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11169)

- [`audio\dsp\dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L6278)

  получить длину собранной рамы (образцы)

  **Форма вызова [`dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L6278):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_get_frame_len(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить полную длину frame [примеры]

  </details>

  **Реализация C:** [dsssframe64gen.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-133)

  Источник: [dsssframe64gen.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-132) · [liquid.h:6659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6659) · [Адаптер LMX: audio.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6272)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92e624f1aefa8c45).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6660 (liquid_dsp: dsssframe64gen_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6660) · [Адаптер LMX: audio.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6272)

- [`audio\dsp\dsssframe64gen_print`](../../docs/core_catalog/bindings/audio.lm2#L6268)

  Распечатать внутренние данные object dsssframe64gen

  **Форма вызова [`dsssframe64gen_print`](../../docs/core_catalog/bindings/audio.lm2#L6268):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_print(input__q)
  ```

  **Реализация C:** [dsssframe64gen.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-126)

  Источник: [dsssframe64gen.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=ru#line-125) · [liquid.h:6656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6656) · [Адаптер LMX: audio.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6256)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d4873bed6c1b4c78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6657 (liquid_dsp: dsssframe64gen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6657) · [Адаптер LMX: audio.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6256)

- [`audio\dsp\dsssframe64sync_copy`](../../docs/core_catalog/bindings/audio.lm2#L6358)

  копировать object

  **Форма вызова [`dsssframe64sync_copy`](../../docs/core_catalog/bindings/audio.lm2#L6358):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_copy(input_q_orig)
  ```

  **Реализация C:** [dsssframe64sync.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-138)

  Источник: [dsssframe64sync.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-137) · [liquid.h:6680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6680) · [Адаптер LMX: audio.lm2:6352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6352)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad47627d7ac7ba42).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6681 (liquid_dsp: dsssframe64sync_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6681) · [Адаптер LMX: audio.lm2:6352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6352)

- [`audio\dsp\dsssframe64sync_create`](../../docs/core_catalog/bindings/audio.lm2#L14309)

  создать object dsssframe64sync _context: пользовательский object данных, передаваемый в callback

  **Форма вызова [`dsssframe64sync_create`](../../docs/core_catalog/bindings/audio.lm2#L14309):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_create(input__callback input__userdata)
  ```

  **Реализация C:** [dsssframe64sync.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-87)

  Источник: [dsssframe64sync.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-84) · [liquid.h:6678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6678) · [Адаптер LMX: audio.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14301)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_229711158aa3fda5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6678 (liquid_dsp: dsssframe64sync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6678) · [Адаптер LMX: audio.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14301)

- [`audio\dsp\dsssframe64sync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6325)

  уничтожить object синхронизатора frame, освободив всю внутреннюю memory

  **Форма вызова [`dsssframe64sync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6325):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_destroy(input__q)
  ```

  **Реализация C:** [dsssframe64sync.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-163)

  Источник: [dsssframe64sync.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-162) · [liquid.h:6683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6683) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c24b53494180d880).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6683 (liquid_dsp: dsssframe64sync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6683) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

- [`audio\dsp\dsssframe64sync_execute`](../../docs/core_catalog/bindings/audio.lm2#L11246)

  выполнить синхронизатор frame

  **Форма вызова [`dsssframe64sync_execute`](../../docs/core_catalog/bindings/audio.lm2#L11246):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_execute(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [dsssframe64sync.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-230)

  Источник: [liquid.h:6691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6691) · [Адаптер LMX: audio.lm2:11236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11236) · [liquid.h:6695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6695) · [Адаптер LMX: audio.lm2:11236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11236)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_89c8dc5a2451dac8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6695 (liquid_dsp: dsssframe64sync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6695) · [Адаптер LMX: audio.lm2:11236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11236)

- [`audio\dsp\dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6315)

  получить статистику данных frame

  **Форма вызова [`dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6315):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_get_framedatastats(input__q)
  ```

  **Реализация C:** [dsssframe64sync.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-271)

  Источник: [dsssframe64sync.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-270) · [liquid.h:6714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6714) · [Адаптер LMX: audio.lm2:6309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6309)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_56e291544f62dbc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6715 (liquid_dsp: dsssframe64sync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6715) · [Адаптер LMX: audio.lm2:6309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6309)

- [`audio\dsp\dsssframe64sync_get_range`](../../docs/core_catalog/bindings/audio.lm2#L6299)

  получить диапазон поиска offset несущей [радианы/выборка]

  **Форма вызова [`dsssframe64sync_get_range`](../../docs/core_catalog/bindings/audio.lm2#L6299):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_get_range(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить порог обнаружения

  </details>

  **Реализация C:** [dsssframe64sync.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-259)

  Источник: [dsssframe64sync.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-258) · [liquid.h:6704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6704) · [Адаптер LMX: audio.lm2:6293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6293)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f94413f9312e81a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6705 (liquid_dsp: dsssframe64sync_get_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6705) · [Адаптер LMX: audio.lm2:6293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6293)

- [`audio\dsp\dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6305)

  получить порог обнаружения

  **Форма вызова [`dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6305):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_get_threshold(input__q)
  ```

  **Реализация C:** [dsssframe64sync.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-246)

  Источник: [dsssframe64sync.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-245) · [liquid.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6697) · [Адаптер LMX: audio.lm2:6293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6293)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d960f65ea298991).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6698 (liquid_dsp: dsssframe64sync_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6698) · [Адаптер LMX: audio.lm2:6293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6293)

- [`audio\dsp\dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L6330)

  **Форма вызова [`dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L6330):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_is_frame_open(input__q)
  ```

  **Реализация C:** [dsssframe64sync.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-205)

  Источник: [liquid.h:6686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6686) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_008294fc5ef5b7fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6686 (liquid_dsp: dsssframe64sync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6686) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

- [`audio\dsp\dsssframe64sync_print`](../../docs/core_catalog/bindings/audio.lm2#L6336)

  распечатать внутренности object синхронизатора frame

  **Форма вызова [`dsssframe64sync_print`](../../docs/core_catalog/bindings/audio.lm2#L6336):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_print(input__q)
  ```

  **Реализация C:** [dsssframe64sync.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-177)

  Источник: [dsssframe64sync.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-176) · [liquid.h:6684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6684) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9652b018b7237e18).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6684 (liquid_dsp: dsssframe64sync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6684) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

- [`audio\dsp\dsssframe64sync_reset`](../../docs/core_catalog/bindings/audio.lm2#L6342)

  сбросить object синхронизатора frame

  **Форма вызова [`dsssframe64sync_reset`](../../docs/core_catalog/bindings/audio.lm2#L6342):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_reset(input__q)
  ```

  **Реализация C:** [dsssframe64sync.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-187)

  Источник: [dsssframe64sync.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-186) · [liquid.h:6685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6685) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d63f47f2a0f2c3c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6685 (liquid_dsp: dsssframe64sync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6685) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

- [`audio\dsp\dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6348)

  сбросить статистику данных frame

  **Форма вызова [`dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6348):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_reset_framedatastats(input__q)
  ```

  **Реализация C:** [dsssframe64sync.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-265)

  Источник: [dsssframe64sync.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-264) · [liquid.h:6711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6711) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_933ad44dc4c1b55c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6712 (liquid_dsp: dsssframe64sync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6712) · [Адаптер LMX: audio.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6319)

- [`audio\dsp\dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L11218)

  установить callback

  **Форма вызова [`dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L11218):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_set_callback(input__q input__callback)
  ```

  **Реализация C:** [dsssframe64sync.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-211)

  Источник: [dsssframe64sync.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-210) · [liquid.h:6687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6687) · [Адаптер LMX: audio.lm2:11210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ea4b7e9471d2f296).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6687 (liquid_dsp: dsssframe64sync_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6687) · [Адаптер LMX: audio.lm2:11210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11210)

- [`audio\dsp\dsssframe64sync_set_context`](../../docs/core_catalog/bindings/audio.lm2#L11231)

  установить пользовательское field данных (context)

  **Форма вызова [`dsssframe64sync_set_context`](../../docs/core_catalog/bindings/audio.lm2#L11231):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_set_context(input__q input__context)
  ```

  **Реализация C:** [dsssframe64sync.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-219)

  Источник: [dsssframe64sync.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-218) · [liquid.h:6689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6689) · [Адаптер LMX: audio.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11223)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aae6d3a918ac43b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6689 (liquid_dsp: dsssframe64sync_set_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6689) · [Адаптер LMX: audio.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11223)

- [`audio\dsp\dsssframe64sync_set_range`](../../docs/core_catalog/bindings/audio.lm2#L11193)

  установить диапазон поиска offset несущей

  **Форма вызова [`dsssframe64sync_set_range`](../../docs/core_catalog/bindings/audio.lm2#L11193):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_set_range(input__q input__dphi_max)
  ```

  **Реализация C:** [dsssframe64sync.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-252)

  Источник: [dsssframe64sync.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-251) · [liquid.h:6707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6707) · [Адаптер LMX: audio.lm2:11185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11185)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59ec3395c283e275).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6708 (liquid_dsp: dsssframe64sync_set_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6708) · [Адаптер LMX: audio.lm2:11185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11185)

- [`audio\dsp\dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L11205)

  установить порог обнаружения

  **Форма вызова [`dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L11205):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_set_threshold(input__q input__threshold)
  ```

  **Реализация C:** [dsssframe64sync.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-239)

  Источник: [dsssframe64sync.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=ru#line-238) · [liquid.h:6700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6700) · [Адаптер LMX: audio.lm2:11197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11197)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_51c03a81ea7db8f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6701 (liquid_dsp: dsssframe64sync_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6701) · [Адаптер LMX: audio.lm2:11197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11197)

- [`audio\dsp\dsssframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L11262)

  собрать frame из array данных

  **Форма вызова [`dsssframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L11262):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  **Реализация C:** [dsssframegen.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-267)

  Источник: [liquid.h:6603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6603) · [Адаптер LMX: audio.lm2:11251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11251) · [liquid.h:6608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6608) · [Адаптер LMX: audio.lm2:11251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11251)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4364d7069ea2676d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6608 (liquid_dsp: dsssframegen_assemble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6608) · [Адаптер LMX: audio.lm2:11251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11251)

- [`audio\dsp\dsssframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L28467)

  **Форма вызова [`dsssframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L28467):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_create(input__props)
  ```

  **Реализация C:** [dsssframegen.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-106)

  Источник: [liquid.h:6592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6592) · [Адаптер LMX: audio.lm2:28462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28462)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_84024075c362a5f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6592 (liquid_dsp: dsssframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6592) · [Адаптер LMX: audio.lm2:28462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28462)

- [`audio\dsp\dsssframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6368)

  **Форма вызова [`dsssframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6368):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_destroy(input__q)
  ```

  **Реализация C:** [dsssframegen.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-157)

  Источник: [liquid.h:6593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6593) · [Адаптер LMX: audio.lm2:6363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0107d13502de1dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6593 (liquid_dsp: dsssframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6593) · [Адаптер LMX: audio.lm2:6363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6363)

- [`audio\dsp\dsssframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L6387)

  **Форма вызова [`dsssframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L6387):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_getframelen(input__q)
  ```

  **Реализация C:** [dsssframegen.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-252)

  Источник: [liquid.h:6601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6601) · [Адаптер LMX: audio.lm2:6382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6382)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_62f8cf6c942cc406).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6601 (liquid_dsp: dsssframegen_getframelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6601) · [Адаптер LMX: audio.lm2:6382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6382)

- [`audio\dsp\dsssframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L11274)

  **Форма вызова [`dsssframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L11274):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_getprops(input__q input__props)
  ```

  **Реализация C:** [dsssframegen.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-194)

  Источник: [liquid.h:6596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6596) · [Адаптер LMX: audio.lm2:11267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75e8219948c65358).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6596 (liquid_dsp: dsssframegen_getprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6596) · [Адаптер LMX: audio.lm2:11267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11267)

- [`audio\dsp\dsssframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L6373)

  **Форма вызова [`dsssframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L6373):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_is_assembled(input__q)
  ```

  **Реализация C:** [dsssframegen.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-189)

  Источник: [liquid.h:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6595) · [Адаптер LMX: audio.lm2:6363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e986ae60dcf3f7d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6595 (liquid_dsp: dsssframegen_is_assembled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6595) · [Адаптер LMX: audio.lm2:6363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6363)

- [`audio\dsp\dsssframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L6378)

  **Форма вызова [`dsssframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L6378):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_reset(input__q)
  ```

  **Реализация C:** [dsssframegen.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-177)

  Источник: [liquid.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6594) · [Адаптер LMX: audio.lm2:6363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e073789c307ffa62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6594 (liquid_dsp: dsssframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6594) · [Адаптер LMX: audio.lm2:6363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6363)

- [`audio\dsp\dsssframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L11312)

  **Форма вызова [`dsssframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L11312):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_set_header_len(input__q input__len)
  ```

  **Реализация C:** [dsssframegen.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-222)

  Источник: [liquid.h:6598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6598) · [Адаптер LMX: audio.lm2:11305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11305)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5372d1d3e163851a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6598 (liquid_dsp: dsssframegen_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6598) · [Адаптер LMX: audio.lm2:11305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11305)

- [`audio\dsp\dsssframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L11280)

  **Форма вызова [`dsssframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L11280):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_set_header_props(input__q input__props)
  ```

  **Реализация C:** [dsssframegen.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-234)

  Источник: [liquid.h:6599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6599) · [Адаптер LMX: audio.lm2:11267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85a3ab0ddc5fe180).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6599 (liquid_dsp: dsssframegen_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6599) · [Адаптер LMX: audio.lm2:11267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11267)

- [`audio\dsp\dsssframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L11286)

  **Форма вызова [`dsssframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L11286):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_setprops(input__q input__props)
  ```

  **Реализация C:** [dsssframegen.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-200)

  Источник: [liquid.h:6597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6597) · [Адаптер LMX: audio.lm2:11267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_61cd2a5d08815534).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6597 (liquid_dsp: dsssframegen_setprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6597) · [Адаптер LMX: audio.lm2:11267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11267)

- [`audio\dsp\dsssframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L11300)

  **Форма вызова [`dsssframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L11300):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_write_samples(input__q input__buffer input__buffer_len)
  ```

  **Реализация C:** [dsssframegen.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=ru#line-305)

  Источник: [liquid.h:6613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6613) · [Адаптер LMX: audio.lm2:11291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11291)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3523d705a9486a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6613 (liquid_dsp: dsssframegen_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6613) · [Адаптер LMX: audio.lm2:11291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11291)

- [`audio\dsp\dsssframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14320)

  **Форма вызова [`dsssframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14320):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_create(input__callback input__userdata)
  ```

  **Реализация C:** [dsssframesync.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-106)

  Источник: [liquid.h:6624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6624) · [Адаптер LMX: audio.lm2:14313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14313)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1324c2aec3e279ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6624 (liquid_dsp: dsssframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6624) · [Адаптер LMX: audio.lm2:14313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14313)

- [`audio\dsp\dsssframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L6406)

  **Форма вызова [`dsssframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L6406):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_debug_disable(input__q)
  ```

  **Реализация C:** [dsssframesync.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-585)

  Источник: [liquid.h:6636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6636) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e6f286b19db08c5b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6636 (liquid_dsp: dsssframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6636) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

- [`audio\dsp\dsssframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L6411)

  **Форма вызова [`dsssframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L6411):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_debug_enable(input__q)
  ```

  **Реализация C:** [dsssframesync.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-580)

  Источник: [liquid.h:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6635) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b96d7347d6559b30).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6635 (liquid_dsp: dsssframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6635) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

- [`audio\dsp\dsssframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L11324)

  **Форма вызова [`dsssframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L11324):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_debug_print(input__q input__filename)
  ```

  **Реализация C:** [dsssframesync.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-590)

  Источник: [liquid.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6637) · [Адаптер LMX: audio.lm2:11317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11317)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ad5b24ce64985bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6637 (liquid_dsp: dsssframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6637) · [Адаптер LMX: audio.lm2:11317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11317)

- [`audio\dsp\dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L11336)

  **Форма вызова [`dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L11336):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_decode_header_soft(input__q input__soft)
  ```

  **Реализация C:** [dsssframesync.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-237)

  Источник: [liquid.h:6630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6630) · [Адаптер LMX: audio.lm2:11329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11329)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e7376f1e3b8e101).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6630 (liquid_dsp: dsssframesync_decode_header_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6630) · [Адаптер LMX: audio.lm2:11329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11329)

- [`audio\dsp\dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L11342)

  **Форма вызова [`dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L11342):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_decode_payload_soft(input__q input__soft)
  ```

  **Реализация C:** [dsssframesync.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-243)

  Источник: [liquid.h:6631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6631) · [Адаптер LMX: audio.lm2:11329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11329)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dd7c876d2b9b4995).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6631 (liquid_dsp: dsssframesync_decode_payload_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6631) · [Адаптер LMX: audio.lm2:11329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11329)

- [`audio\dsp\dsssframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6416)

  **Форма вызова [`dsssframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6416):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_destroy(input__q)
  ```

  **Реализация C:** [dsssframesync.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-165)

  Источник: [liquid.h:6625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6625) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5dc61bdfcda42068).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6625 (liquid_dsp: dsssframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6625) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

- [`audio\dsp\dsssframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L11368)

  **Форма вызова [`dsssframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L11368):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_execute(input__q input__x input__n)
  ```

  **Реализация C:** [dsssframesync.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-266)

  Источник: [liquid.h:6633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6633) · [Адаптер LMX: audio.lm2:11359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11359)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b6fe91b511fbd00).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6633 (liquid_dsp: dsssframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6633) · [Адаптер LMX: audio.lm2:11359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11359)

- [`audio\dsp\dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6397)

  **Форма вызова [`dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6397):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_get_framedatastats(input__q)
  ```

  **Реализация C:** [dsssframesync.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-575)

  Источник: [liquid.h:6638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6638) · [Адаптер LMX: audio.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6392)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98c57efe88dbd64d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6638 (liquid_dsp: dsssframesync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6638) · [Адаптер LMX: audio.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6392)

- [`audio\dsp\dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L6421)

  **Форма вызова [`dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L6421):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_is_frame_open(input__q)
  ```

  **Реализация C:** [dsssframesync.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-213)

  Источник: [liquid.h:6628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6628) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb4f0385fd10e305).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6628 (liquid_dsp: dsssframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6628) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

- [`audio\dsp\dsssframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L6426)

  **Форма вызова [`dsssframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L6426):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_print(input__q)
  ```

  **Реализация C:** [dsssframesync.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-190)

  Источник: [liquid.h:6626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6626) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_08495a0517b3693e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6626 (liquid_dsp: dsssframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6626) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

- [`audio\dsp\dsssframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L6431)

  **Форма вызова [`dsssframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L6431):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_reset(input__q)
  ```

  **Реализация C:** [dsssframesync.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-196)

  Источник: [liquid.h:6627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6627) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e281a966b4c41609).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6627 (liquid_dsp: dsssframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6627) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

- [`audio\dsp\dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6436)

  **Форма вызова [`dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6436):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_reset_framedatastats(input__q)
  ```

  **Реализация C:** [dsssframesync.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-570)

  Источник: [liquid.h:6634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6634) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_176ca22e23271ad6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6634 (liquid_dsp: dsssframesync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6634) · [Адаптер LMX: audio.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6401)

- [`audio\dsp\dsssframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L11380)

  **Форма вызова [`dsssframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L11380):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_set_header_len(input__q input__len)
  ```

  **Реализация C:** [dsssframesync.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-218)

  Источник: [liquid.h:6629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6629) · [Адаптер LMX: audio.lm2:11373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11373)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7277e0ff0508e36c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6629 (liquid_dsp: dsssframesync_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6629) · [Адаптер LMX: audio.lm2:11373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11373)

- [`audio\dsp\dsssframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L11354)

  **Форма вызова [`dsssframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L11354):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_set_header_props(input__q input__props)
  ```

  **Реализация C:** [dsssframesync.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=ru#line-249)

  Источник: [liquid.h:6632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6632) · [Адаптер LMX: audio.lm2:11347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11347)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd48e0c4f3d8c82c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6632 (liquid_dsp: dsssframesync_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6632) · [Адаптер LMX: audio.lm2:11347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11347)

- [`audio\dsp\flexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L13898)

  собрать frame из array данных

  **Форма вызова [`flexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L13898):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполнить генератор frame (создать frame) _payload_dec_len: длина payload

  </details>

  **Реализация C:** [flexframegen.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-343)

  Источник: [flexframegen.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-338) · [liquid.h:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6229) · [Адаптер LMX: audio.lm2:13887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13887)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6a451e34c310d8b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6234 (liquid_dsp: flexframegen_assemble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6234) · [Адаптер LMX: audio.lm2:13887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13887)

- [`audio\dsp\flexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L28487)

  создать object flexframegen

  **Форма вызова [`flexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L28487):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_create(input__props)
  ```

  **Реализация C:** [flexframegen.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-108)

  Источник: [liquid.h:6197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6197) · [Адаптер LMX: audio.lm2:28481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28481) · [liquid.h:6199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6199) · [Адаптер LMX: audio.lm2:28481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28481)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_379a0326a4d8716e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6199 (liquid_dsp: flexframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6199) · [Адаптер LMX: audio.lm2:28481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28481)

- [`audio\dsp\flexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7830)

  уничтожить object flexframegen

  **Форма вызова [`flexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7830):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_destroy(input__q)
  ```

  **Реализация C:** [flexframegen.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-153)

  Источник: [liquid.h:6201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6201) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824) · [liquid.h:6202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6202) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_84ca6c67101e0799).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6202 (liquid_dsp: flexframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6202) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824)

- [`audio\dsp\flexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L7858)

  получить длину собранной рамы (образцы)

  **Форма вызова [`flexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L7858):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_getframelen(input__q)
  ```

  <a id="worked-capi_a717cccd72a14c68"></a>
  **Пример на LMX · `flexframegen_getframelen`**

  Сравним результат `flexframegen_getframelen` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\flexframegen_getframelen(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину frame (количество выборок)

  </details>

  **Реализация C:** [flexframegen.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-323)

  Источник: [flexframegen.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-322) · [liquid.h:6226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6226) · [Адаптер LMX: audio.lm2:7852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7852)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a717cccd72a14c68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6227 (liquid_dsp: flexframegen_getframelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6227) · [Адаптер LMX: audio.lm2:7852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7852)

- [`audio\dsp\flexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L13911)

  получить свойства фрейма

  **Форма вызова [`flexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L13911):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_getprops(input__q input__props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить свойства flexframegen

  </details>

  **Реализация C:** [flexframegen.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-223)

  Источник: [flexframegen.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-220) · [liquid.h:6213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6213) · [Адаптер LMX: audio.lm2:13903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d9dbb32d44b87c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6214 (liquid_dsp: flexframegen_getprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6214) · [Адаптер LMX: audio.lm2:13903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13903)

- [`audio\dsp\flexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L7836)

  flag возврата, указывающий, собрана рама или нет.

  **Форма вызова [`flexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L7836):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_is_assembled(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  рама собрана?

  </details>

  **Реализация C:** [flexframegen.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-215)

  Источник: [flexframegen.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-214) · [liquid.h:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6210) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4801e6e52877fd36).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6211 (liquid_dsp: flexframegen_is_assembled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6211) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824)

- [`audio\dsp\flexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L7842)

  Распечатать внутренности object flexframegen

  **Форма вызова [`flexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L7842):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_print(input__q)
  ```

  **Реализация C:** [flexframegen.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-174)

  Источник: [flexframegen.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-173) · [liquid.h:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6204) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e0c626d05c05dea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6205 (liquid_dsp: flexframegen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6205) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824)

- [`audio\dsp\flexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L7848)

  сбросить внутренние параметры object flexframegen

  **Форма вызова [`flexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L7848):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_reset(input__q)
  ```

  **Реализация C:** [flexframegen.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-203)

  Источник: [flexframegen.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-202) · [liquid.h:6207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6207) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7534d434d3460b76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6208 (liquid_dsp: flexframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6208) · [Адаптер LMX: audio.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7824)

- [`audio\dsp\flexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L13954)

  установить длину определяемой пользователем части заголовка

  **Форма вызова [`flexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L13954):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_set_header_len(input__q input__len)
  ```

  **Реализация C:** [flexframegen.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-262)

  Источник: [liquid.h:6219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6219) · [Адаптер LMX: audio.lm2:13946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13946) · [liquid.h:6220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6220) · [Адаптер LMX: audio.lm2:13946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13946)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_080da2d983e95e8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6220 (liquid_dsp: flexframegen_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6220) · [Адаптер LMX: audio.lm2:13946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13946)

- [`audio\dsp\flexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L13918)

  установить свойства для раздела заголовка

  **Форма вызова [`flexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L13918):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_set_header_props(input__q input__props)
  ```

  **Реализация C:** [flexframegen.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-297)

  Источник: [liquid.h:6222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6222) · [Адаптер LMX: audio.lm2:13903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13903) · [liquid.h:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6223) · [Адаптер LMX: audio.lm2:13903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30a107c0779dc173).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6223 (liquid_dsp: flexframegen_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6223) · [Адаптер LMX: audio.lm2:13903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13903)

- [`audio\dsp\flexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L13925)

  установить свойства фрейма

  **Форма вызова [`flexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L13925):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_setprops(input__q input__props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить свойства flexframegen

  </details>

  **Реализация C:** [flexframegen.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-234)

  Источник: [flexframegen.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-231) · [liquid.h:6216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6216) · [Адаптер LMX: audio.lm2:13903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fb5143e439b441e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6217 (liquid_dsp: flexframegen_setprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6217) · [Адаптер LMX: audio.lm2:13903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13903)

- [`audio\dsp\flexframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L13941)

  записывать образцы собранного frame, по два образца за раз, возвращая '1', когда frame завершен, и '0' в противном случае. В buffer будут записаны нули, если frame не собран

  **Форма вызова [`flexframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L13941):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_write_samples(input__q input__buffer input__buffer_len)
  ```

  **Реализация C:** [flexframegen.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-408)

  Источник: [liquid.h:6239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6239) · [Адаптер LMX: audio.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13930) · [liquid.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6245) · [Адаптер LMX: audio.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13930)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e99831494893d226).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6245 (liquid_dsp: flexframegen_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6245) · [Адаптер LMX: audio.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13930)

- [`audio\dsp\flexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L28477)

  **Форма вызова [`flexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L28477):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegenprops_init_default(input__fgprops)
  ```

  **Реализация C:** [flexframegen.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=ru#line-58)

  Источник: [liquid.h:6191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6191) · [Адаптер LMX: audio.lm2:28472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28472)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0375f08b17f95e9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6191 (liquid_dsp: flexframegenprops_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6191) · [Адаптер LMX: audio.lm2:28472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28472)

- [`audio\dsp\flexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14332)

  создать object flexframesync

  **Форма вызова [`flexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14332):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_create(input__callback input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object flexframesync

  </details>

  **Реализация C:** [flexframesync.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-156)

  Источник: [flexframesync.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-153) · [liquid.h:6253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6253) · [Адаптер LMX: audio.lm2:14324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14324)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f6fb66f1fb6dbdf7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6256 (liquid_dsp: flexframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6256) · [Адаптер LMX: audio.lm2:14324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14324)

- [`audio\dsp\flexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L7879)

  Отключить возможности отладки

  **Форма вызова [`flexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L7879):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_debug_disable(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  отключить отладку

  </details>

  **Реализация C:** [flexframesync.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-855)

  Источник: [flexframesync.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-854) · [liquid.h:6304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6304) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_400361135f5aba29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6305 (liquid_dsp: flexframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6305) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

- [`audio\dsp\flexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L7885)

  Включить возможности отладки

  **Форма вызова [`flexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L7885):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  включить отладку

  </details>

  **Реализация C:** [flexframesync.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-835)

  Источник: [flexframesync.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-834) · [liquid.h:6301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6301) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c9466bb105dcd48e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6302 (liquid_dsp: flexframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6302) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

- [`audio\dsp\flexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L13967)

  Экспорт отладки в конкретный файл

  **Форма вызова [`flexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L13967):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_debug_print(input__q input__filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать отладочную информацию

  </details>

  **Реализация C:** [flexframesync.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-867)

  Источник: [flexframesync.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-866) · [liquid.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6307) · [Адаптер LMX: audio.lm2:13959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6f789967fdbeb61).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6308 (liquid_dsp: flexframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6308) · [Адаптер LMX: audio.lm2:13959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13959)

- [`audio\dsp\flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L13980)

  включить или отключить мягкое декодирование заголовка

  **Форма вызова [`flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L13980):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_decode_header_soft(input__q input__soft)
  ```

  **Реализация C:** [flexframesync.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-343)

  Источник: [liquid.h:6275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6275) · [Адаптер LMX: audio.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13972) · [liquid.h:6276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6276) · [Адаптер LMX: audio.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13972)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9d1fc4a2616707d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6276 (liquid_dsp: flexframesync_decode_header_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6276) · [Адаптер LMX: audio.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13972)

- [`audio\dsp\flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L13987)

  включить или отключить мягкое декодирование payload

  **Форма вызова [`flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L13987):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_decode_payload_soft(input__q input__soft)
  ```

  **Реализация C:** [flexframesync.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-350)

  Источник: [liquid.h:6279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6279) · [Адаптер LMX: audio.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13972) · [liquid.h:6280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6280) · [Адаптер LMX: audio.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13972)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98ba23ecf13a230a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6280 (liquid_dsp: flexframesync_decode_payload_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6280) · [Адаптер LMX: audio.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13972)

- [`audio\dsp\flexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7891)

  уничтожить синхронизатор frame

  **Форма вызова [`flexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7891):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object синхронизатора frame, освободив всю внутреннюю memory

  </details>

  **Реализация C:** [flexframesync.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-244)

  Источник: [flexframesync.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-243) · [liquid.h:6259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6259) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_61f172e12d55ecc0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6260 (liquid_dsp: flexframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6260) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

- [`audio\dsp\flexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14015)

  проталкивать образцы через синхронизатор frame

  **Форма вызова [`flexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14015):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_execute(input__q input__x input__n)
  ```

  **Реализация C:** [flexframesync.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-382)

  Источник: [liquid.h:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6287) · [Адаптер LMX: audio.lm2:14005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14005) · [liquid.h:6291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6291) · [Адаптер LMX: audio.lm2:14005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14005)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66d73bd99ac2cc82).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6291 (liquid_dsp: flexframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6291) · [Адаптер LMX: audio.lm2:14005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14005)

- [`audio\dsp\flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L7869)

  Получить статистику данных frame

  **Форма вызова [`flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L7869):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_get_framedatastats(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить статистику данных frame

  </details>

  **Реализация C:** [flexframesync.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-829)

  Источник: [flexframesync.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-828) · [liquid.h:6298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6298) · [Адаптер LMX: audio.lm2:7863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a982c37d05b87e1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6299 (liquid_dsp: flexframesync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6299) · [Адаптер LMX: audio.lm2:7863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7863)

- [`audio\dsp\flexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L7897)

  frame обнаружен?

  **Форма вызова [`flexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L7897):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_is_frame_open(input__q)
  ```

  **Реализация C:** [flexframesync.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-309)

  Источник: [liquid.h:6268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6268) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873) · [liquid.h:6269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6269) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67c3e0750b1bea66).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6269 (liquid_dsp: flexframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6269) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

- [`audio\dsp\flexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L7903)

  внутренние свойства синхронизатора frame печати

  **Форма вызова [`flexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L7903):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренности object синхронизатора frame

  </details>

  **Реализация C:** [flexframesync.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-280)

  Источник: [flexframesync.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-279) · [liquid.h:6262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6262) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_543caae709a1e1c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6263 (liquid_dsp: flexframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6263) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

- [`audio\dsp\flexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L7909)

  сбросить внутреннее состояние синхронизатора frame

  **Форма вызова [`flexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L7909):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить object синхронизатора frame

  </details>

  **Реализация C:** [flexframesync.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-287)

  Источник: [flexframesync.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-286) · [liquid.h:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6265) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b9ff142b517538c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6266 (liquid_dsp: flexframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6266) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

- [`audio\dsp\flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L7915)

  Сбросить статистику данных frame

  **Форма вызова [`flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L7915):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить статистику данных frame

  </details>

  **Реализация C:** [flexframesync.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-823)

  Источник: [flexframesync.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-822) · [liquid.h:6295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6295) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a28f414e37364060).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6296 (liquid_dsp: flexframesync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6296) · [Адаптер LMX: audio.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7873)

- [`audio\dsp\flexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14028)

  изменить длину пользовательского региона в заголовке

  **Форма вызова [`flexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14028):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_set_header_len(input__q input__len)
  ```

  **Реализация C:** [flexframesync.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-314)

  Источник: [liquid.h:6271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6271) · [Адаптер LMX: audio.lm2:14020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14020) · [liquid.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6272) · [Адаптер LMX: audio.lm2:14020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14020)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2cf1f8e86bc1433).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6272 (liquid_dsp: flexframesync_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6272) · [Адаптер LMX: audio.lm2:14020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14020)

- [`audio\dsp\flexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L14000)

  установить свойства для раздела заголовка

  **Форма вызова [`flexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L14000):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_set_header_props(input__q input__props)
  ```

  **Реализация C:** [flexframesync.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=ru#line-357)

  Источник: [liquid.h:6283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6283) · [Адаптер LMX: audio.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13992) · [liquid.h:6284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6284) · [Адаптер LMX: audio.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13992)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3888bf20976d3d34).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6284 (liquid_dsp: flexframesync_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6284) · [Адаптер LMX: audio.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13992)

- [`audio\dsp\framedatastats_print`](../../docs/core_catalog/bindings/audio.lm2#L28532)

  Распечатать object FrameDataStats

  **Форма вызова [`framedatastats_print`](../../docs/core_catalog/bindings/audio.lm2#L28532):**

  ```lm2
  audio\dsp\liquid_dsp\framedatastats_print(input__stats)
  ```

  **Реализация C:** [framedatastats.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframedatastats.c&lang=ru#line-51)

  Источник: [framedatastats.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframedatastats.c&lang=ru#line-50) · [liquid.h:5794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5794) · [Адаптер LMX: audio.lm2:28526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28526)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c42090331b51e284).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5795 (liquid_dsp: framedatastats_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5795) · [Адаптер LMX: audio.lm2:28526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28526)

- [`audio\dsp\framedatastats_reset`](../../docs/core_catalog/bindings/audio.lm2#L28538)

  сбросить object FrameDataStats

  **Форма вызова [`framedatastats_reset`](../../docs/core_catalog/bindings/audio.lm2#L28538):**

  ```lm2
  audio\dsp\liquid_dsp\framedatastats_reset(input__stats)
  ```

  **Реализация C:** [framedatastats.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframedatastats.c&lang=ru#line-38)

  Источник: [framedatastats.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframedatastats.c&lang=ru#line-37) · [liquid.h:5791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5791) · [Адаптер LMX: audio.lm2:28526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28526)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b003c17152da2437).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5792 (liquid_dsp: framedatastats_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5792) · [Адаптер LMX: audio.lm2:28526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28526)

- [`audio\dsp\framegen64_copy`](../../docs/core_catalog/bindings/audio.lm2#L8468)

  Копировать object генератора frame

  **Форма вызова [`framegen64_copy`](../../docs/core_catalog/bindings/audio.lm2#L8468):**

  ```lm2
  audio\dsp\liquid_dsp\framegen64_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [framegen64.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=ru#line-90)

  Источник: [framegen64.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=ru#line-89) · [liquid.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6067) · [Адаптер LMX: audio.lm2:8462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8462)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40bce3c489854aed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6068 (liquid_dsp: framegen64_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:8462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8462)

- [`audio\dsp\framegen64_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93eda03a1eacaa7a)

  Создать генератор frame

  **Форма вызова `framegen64_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [framegen64.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=ru#line-50)

  Источник: [liquid.h:6064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6064) · [Описание LMX: acoustic_liquid_dsp.lmx:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1289) · [liquid.h:6065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6065) · [Описание LMX: acoustic_liquid_dsp.lmx:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1289)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93eda03a1eacaa7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6065 (liquid_dsp: framegen64_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6065) · [Описание LMX: acoustic_liquid_dsp.lmx:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1289)

- [`audio\dsp\framegen64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8478)

  Уничтожить генератор frame, освободив всю внутреннюю memory

  **Форма вызова [`framegen64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8478):**

  ```lm2
  audio\dsp\liquid_dsp\framegen64_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object framegen64

  </details>

  **Реализация C:** [framegen64.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=ru#line-101)

  Источник: [framegen64.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=ru#line-100) · [liquid.h:6070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6070) · [Адаптер LMX: audio.lm2:8472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8472)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e6d66c3bcf9e9d1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6071 (liquid_dsp: framegen64_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6071) · [Адаптер LMX: audio.lm2:8472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8472)

- [`audio\dsp\framegen64_execute`](../../docs/core_catalog/bindings/audio.lm2#L14203)

  Сгенерировать frame с учетом входного заголовка и field payload.

  **Форма вызова [`framegen64_execute`](../../docs/core_catalog/bindings/audio.lm2#L14203):**

  ```lm2
  audio\dsp\liquid_dsp\framegen64_execute(input__q input__header input__payload input__frame)
  ```

  **Реализация C:** [framegen64.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=ru#line-149)

  Источник: [liquid.h:6076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6076) · [Адаптер LMX: audio.lm2:14192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14192) · [liquid.h:6081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6081) · [Адаптер LMX: audio.lm2:14192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14192)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41956fe6dcf4bbe5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6081 (liquid_dsp: framegen64_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6081) · [Адаптер LMX: audio.lm2:14192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14192)

- [`audio\dsp\framegen64_print`](../../docs/core_catalog/bindings/audio.lm2#L8484)

  внутренние свойства генератора рамок печати

  **Форма вызова [`framegen64_print`](../../docs/core_catalog/bindings/audio.lm2#L8484):**

  ```lm2
  audio\dsp\liquid_dsp\framegen64_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Распечатать внутренности object framegen64

  </details>

  **Реализация C:** [framegen64.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=ru#line-114)

  Источник: [framegen64.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=ru#line-113) · [liquid.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6073) · [Адаптер LMX: audio.lm2:8472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8472)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5db4cf5223548900).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6074 (liquid_dsp: framegen64_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6074) · [Адаптер LMX: audio.lm2:8472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8472)

- [`audio\dsp\framesync64_copy`](../../docs/core_catalog/bindings/audio.lm2#L8495)

  Копировать object синхронизатора frame

  **Форма вызова [`framesync64_copy`](../../docs/core_catalog/bindings/audio.lm2#L8495):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [framesync64.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-138)

  Источник: [framesync64.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-137) · [liquid.h:6096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6096) · [Адаптер LMX: audio.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8489)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98c33a46c7ead41c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6097 (liquid_dsp: framesync64_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6097) · [Адаптер LMX: audio.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8489)

- [`audio\dsp\framesync64_create`](../../docs/core_catalog/bindings/audio.lm2#L14344)

  создать object framesync64

  **Форма вызова [`framesync64_create`](../../docs/core_catalog/bindings/audio.lm2#L14344):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_create(input__callback input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object framesync64

  </details>

  **Реализация C:** [framesync64.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-79)

  Источник: [framesync64.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-76) · [liquid.h:6090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6090) · [Адаптер LMX: audio.lm2:14336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14336)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41ba6446aadd75f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6093 (liquid_dsp: framesync64_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6093) · [Адаптер LMX: audio.lm2:14336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14336)

- [`audio\dsp\framesync64_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8541)

  устарело: отключить отладку

  **Форма вызова [`framesync64_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8541):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_debug_disable(input__q)
  ```

  **Реализация C:** [framesync64.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-300)

  Источник: [framesync64.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-299) · [liquid.h:6126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6126) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_02d5c807150c0e1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6126 (liquid_dsp: framesync64_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6126) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

- [`audio\dsp\framesync64_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8547)

  устарело: включить отладку

  **Форма вызова [`framesync64_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8547):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_debug_enable(input__q)
  ```

  **Реализация C:** [framesync64.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-294)

  Источник: [framesync64.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-293) · [liquid.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6122) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb9934d8294868da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6122 (liquid_dsp: framesync64_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6122) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

- [`audio\dsp\framesync64_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L14216)

  устарело: печатать отладочную информацию

  **Форма вызова [`framesync64_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L14216):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_debug_print(input__q input__filename)
  ```

  **Реализация C:** [framesync64.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-306)

  Источник: [framesync64.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-305) · [liquid.h:6130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6130) · [Адаптер LMX: audio.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14208)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d37ec2ea8985bc2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6130 (liquid_dsp: framesync64_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6130) · [Адаптер LMX: audio.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14208)

- [`audio\dsp\framesync64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8553)

  Уничтожить синхронизатор frame, освободив всю внутреннюю memory

  **Форма вызова [`framesync64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8553):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object синхронизатора frame, освободив всю внутреннюю memory

  </details>

  **Реализация C:** [framesync64.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-173)

  Источник: [framesync64.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-172) · [liquid.h:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6099) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_64a803167482c02e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6100 (liquid_dsp: framesync64_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6100) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

- [`audio\dsp\framesync64_execute`](../../docs/core_catalog/bindings/audio.lm2#L14296)

  Пропускайте образцы через синхронизатор frame

  **Форма вызова [`framesync64_execute`](../../docs/core_catalog/bindings/audio.lm2#L14296):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_execute(input__q input__x input__n)
  ```

  **Реализация C:** [framesync64.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-229)

  Источник: [liquid.h:6114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6114) · [Адаптер LMX: audio.lm2:14286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14286) · [liquid.h:6118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6118) · [Адаптер LMX: audio.lm2:14286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14286)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8fead89d1d8e4651).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6118 (liquid_dsp: framesync64_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6118) · [Адаптер LMX: audio.lm2:14286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14286)

- [`audio\dsp\framesync64_get_filename`](../../docs/core_catalog/bindings/audio.lm2#L8505)

  получить имя последнего записанного файла

  **Форма вызова [`framesync64_get_filename`](../../docs/core_catalog/bindings/audio.lm2#L8505):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_filename(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить имя последнего записанного файла отладки

  </details>

  **Реализация C:** [framesync64.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-368)

  Источник: [framesync64.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-367) · [liquid.h:6146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6146) · [Адаптер LMX: audio.lm2:8499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8499)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bdadcc6e8a311a2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6147 (liquid_dsp: framesync64_get_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6147) · [Адаптер LMX: audio.lm2:8499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8499)

- [`audio\dsp\framesync64_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8531)

  Получить статистику данных frame

  **Форма вызова [`framesync64_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8531):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_framedatastats(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить статистику данных frame

  </details>

  **Реализация C:** [framesync64.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-380)

  Источник: [framesync64.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-379) · [liquid.h:6168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6168) · [Адаптер LMX: audio.lm2:8525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8525)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f49b4913919d1e06).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6169 (liquid_dsp: framesync64_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6169) · [Адаптер LMX: audio.lm2:8525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8525)

- [`audio\dsp\framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/audio.lm2#L8581)

  получить количество экспортированных файлов

  **Форма вызова [`framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/audio.lm2#L8581):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_num_files_exported(input__q)
  ```

  **Реализация C:** [framesync64.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-362)

  Источник: [framesync64.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-361) · [liquid.h:6143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6143) · [Адаптер LMX: audio.lm2:8575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8575)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9af6c1b259c019eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6144 (liquid_dsp: framesync64_get_num_files_exported)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6144) · [Адаптер LMX: audio.lm2:8575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8575)

- [`audio\dsp\framesync64_get_prefix`](../../docs/core_catalog/bindings/audio.lm2#L8511)

  получить префикс для экспорта файлов отладки

  **Форма вызова [`framesync64_get_prefix`](../../docs/core_catalog/bindings/audio.lm2#L8511):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_prefix(input__q)
  ```

  **Реализация C:** [framesync64.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-356)

  Источник: [framesync64.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-355) · [liquid.h:6140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6140) · [Адаптер LMX: audio.lm2:8499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8499)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ead5ff7d89b095e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6141 (liquid_dsp: framesync64_get_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6141) · [Адаптер LMX: audio.lm2:8499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8499)

- [`audio\dsp\framesync64_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L8521)

  Получить порог обнаружения frame

  **Форма вызова [`framesync64_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L8521):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_threshold(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить порог обнаружения

  </details>

  **Реализация C:** [framesync64.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-313)

  Источник: [framesync64.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-312) · [liquid.h:6149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6149) · [Адаптер LMX: audio.lm2:8515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8515)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e93b6d313194f1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6150 (liquid_dsp: framesync64_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6150) · [Адаптер LMX: audio.lm2:8515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8515)

- [`audio\dsp\framesync64_print`](../../docs/core_catalog/bindings/audio.lm2#L8559)

  Печать внутренних свойств синхронизатора frame

  **Форма вызова [`framesync64_print`](../../docs/core_catalog/bindings/audio.lm2#L8559):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренности object синхронизатора frame

  </details>

  **Реализация C:** [framesync64.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-191)

  Источник: [framesync64.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-190) · [liquid.h:6102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6102) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e3b66b222b669e8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6103 (liquid_dsp: framesync64_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6103) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

- [`audio\dsp\framesync64_reset`](../../docs/core_catalog/bindings/audio.lm2#L8565)

  Сброс внутреннего состояния кадрового синхронизатора

  **Форма вызова [`framesync64_reset`](../../docs/core_catalog/bindings/audio.lm2#L8565):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_reset(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить object синхронизатора frame

  </details>

  **Реализация C:** [framesync64.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-202)

  Источник: [framesync64.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-201) · [liquid.h:6105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6105) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6484475a513d776f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6106 (liquid_dsp: framesync64_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6106) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

- [`audio\dsp\framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8571)

  Сбросить статистику данных frame

  **Форма вызова [`framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8571):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить статистику данных frame

  </details>

  **Реализация C:** [framesync64.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-374)

  Источник: [framesync64.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-373) · [liquid.h:6165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6165) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_146665b7e8c03058).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6166 (liquid_dsp: framesync64_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6166) · [Адаптер LMX: audio.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8535)

- [`audio\dsp\framesync64_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L14268)

  Установите callback

  **Форма вызова [`framesync64_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L14268):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_callback(input__q input__callback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить callback

  </details>

  **Реализация C:** [framesync64.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-210)

  Источник: [framesync64.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-209) · [liquid.h:6108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6108) · [Адаптер LMX: audio.lm2:14260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14260)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_687fe70ce62297ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6109 (liquid_dsp: framesync64_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6109) · [Адаптер LMX: audio.lm2:14260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14260)

- [`audio\dsp\framesync64_set_prefix`](../../docs/core_catalog/bindings/audio.lm2#L14228)

  установить префикс для экспорта файлов отладки, по умолчанию: "framesync64"

  **Форма вызова [`framesync64_set_prefix`](../../docs/core_catalog/bindings/audio.lm2#L14228):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_prefix(input__q input__prefix)
  ```

  **Реализация C:** [framesync64.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-335)

  Источник: [framesync64.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-332) · [liquid.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6134) · [Адаптер LMX: audio.lm2:14220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48bdf9cf8005a6cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6137 (liquid_dsp: framesync64_set_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6137) · [Адаптер LMX: audio.lm2:14220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14220)

- [`audio\dsp\framesync64_set_range`](../../docs/core_catalog/bindings/audio.lm2#L14243)

  Установите диапазон обнаружения offset несущей частоты. Это позволяет обнаруживать и захватывать frame в более широком или узком диапазоне offset частоты. Увеличение этого значения позволяет получить большее offset, но с более высокими вычислительными затратами и потенциально более высоким уровнем ложных тревог.

  **Форма вызова [`framesync64_set_range`](../../docs/core_catalog/bindings/audio.lm2#L14243):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_range(input__q input__range)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить дальность обнаружения

  </details>

  **Реализация C:** [framesync64.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-326)

  Источник: [framesync64.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-325) · [liquid.h:6157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6157) · [Адаптер LMX: audio.lm2:14233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14233)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1a50f6be814e8e09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6163 (liquid_dsp: framesync64_set_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6163) · [Адаптер LMX: audio.lm2:14233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14233)

- [`audio\dsp\framesync64_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L14255)

  Установить порог обнаружения frame

  **Форма вызова [`framesync64_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L14255):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_threshold(input__q input__threshold)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить порог обнаружения

  </details>

  **Реализация C:** [framesync64.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-319)

  Источник: [framesync64.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-318) · [liquid.h:6152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6152) · [Адаптер LMX: audio.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14247)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_16ac8c16da9e4f11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6155 (liquid_dsp: framesync64_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6155) · [Адаптер LMX: audio.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14247)

- [`audio\dsp\framesync64_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L14281)

  Установите пользовательское field данных

  **Форма вызова [`framesync64_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L14281):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_userdata(input__q input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить пользовательское field данных (context)

  </details>

  **Реализация C:** [framesync64.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-218)

  Источник: [framesync64.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=ru#line-217) · [liquid.h:6111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6111) · [Адаптер LMX: audio.lm2:14273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14273)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9932219d7460da2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6112 (liquid_dsp: framesync64_set_userdata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6112) · [Адаптер LMX: audio.lm2:14273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14273)

- [`audio\dsp\framesyncstats_init_default`](../../docs/core_catalog/bindings/audio.lm2#L28550)

  инициализировать object Framesyncstats по умолчанию

  **Форма вызова [`framesyncstats_init_default`](../../docs/core_catalog/bindings/audio.lm2#L28550):**

  ```lm2
  audio\dsp\liquid_dsp\framesyncstats_init_default(input__stats)
  ```

  **Реализация C:** [framesyncstats.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesyncstats.c&lang=ru#line-56)

  Источник: [framesyncstats.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesyncstats.c&lang=ru#line-55) · [liquid.h:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5776) · [Адаптер LMX: audio.lm2:28543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28543)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c252a9281e6843a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5777 (liquid_dsp: framesyncstats_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5777) · [Адаптер LMX: audio.lm2:28543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28543)

- [`audio\dsp\framesyncstats_print`](../../docs/core_catalog/bindings/audio.lm2#L28557)

  распечатать object Framesyncstats

  **Форма вызова [`framesyncstats_print`](../../docs/core_catalog/bindings/audio.lm2#L28557):**

  ```lm2
  audio\dsp\liquid_dsp\framesyncstats_print(input__stats)
  ```

  **Реализация C:** [framesyncstats.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesyncstats.c&lang=ru#line-62)

  Источник: [framesyncstats.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesyncstats.c&lang=ru#line-61) · [liquid.h:5779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5779) · [Адаптер LMX: audio.lm2:28543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28543)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9654f65796e4dd8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5780 (liquid_dsp: framesyncstats_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5780) · [Адаптер LMX: audio.lm2:28543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28543)

<a id="family-dsp-ofdm"></a>
### Кадры OFDM

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_M`, `_p` | Число поднесущих OFDM и массив из `_M` назначений поднесущих: null, pilot или data. |
| `_cp_len`, `_taper_len` | Длина циклического префикса и сглаживаемого края в отсчётах. |
| `_header`, `_payload`, `_payload_len`, `_props`, `_fgprops` | Заголовок, полезные байты и их длина, настройки кодирования/формата кадра. |
| `_x`, `_y`, `_buf`, `_n`, `_len` | Буферы комплексных отсчётов; длина одного символа учитывает `_M + _cp_len`. |
| `_callback`, `_userdata`, `_cfo` | Callback приёма с пользовательскими данными; `_cfo` задаёт поправку несущей. |

- [`audio\dsp\ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L17432)

  Собрать frame из array данных (pointer NULL будут использовать случайные данные)

  **Форма вызова [`ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L17432):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  собрать frame из array данных (pointer NULL будут использовать случайные данные)

  </details>

  **Реализация C:** [ofdmflexframegen.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-392)

  Источник: [ofdmflexframegen.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-387) · [liquid.h:6775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6775) · [Адаптер LMX: audio.lm2:17421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17421)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cbd0a1c7605055f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6780 (liquid_dsp: ofdmflexframegen_assemble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6780) · [Адаптер LMX: audio.lm2:17421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17421)

- [`audio\dsp\ofdmflexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L26435)

  Создайте object генератора гибкого кадрирования OFDM.

  **Форма вызова [`ofdmflexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L26435):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_create(input__M input__cp_len input__taper_len input__p input__fgprops)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object генератора гибкого кадрирования OFDM

  </details>

  **Реализация C:** [ofdmflexframegen.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-148)

  Источник: [ofdmflexframegen.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-142) · [liquid.h:6732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6732) · [Адаптер LMX: audio.lm2:26423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26423)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0549607fe2fe51b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6738 (liquid_dsp: ofdmflexframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6738) · [Адаптер LMX: audio.lm2:26423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26423)

- [`audio\dsp\ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27558)

  Уничтожить object ofdmflexframegen

  **Форма вызова [`ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27558):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_destroy(input__q)
  ```

  **Реализация C:** [ofdmflexframegen.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-223)

  Источник: [liquid.h:6744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6744) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552) · [liquid.h:6745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6745) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f98f1cfc2f71a99b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6745 (liquid_dsp: ofdmflexframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6745) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552)

- [`audio\dsp\ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L27586)

  Получить длину frame (символы)

  **Форма вызова [`ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L27586):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_getframelen(input__q)
  ```

  <a id="worked-capi_83facd59b72c0fe4"></a>
  **Пример на LMX · `ofdmflexframegen_getframelen`**

  Сравним результат `ofdmflexframegen_getframelen` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\ofdmflexframegen_getframelen(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину frame (символы)

  </details>

  **Реализация C:** [ofdmflexframegen.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-375)

  Источник: [ofdmflexframegen.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-373) · [liquid.h:6772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6772) · [Адаптер LMX: audio.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83facd59b72c0fe4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6773 (liquid_dsp: ofdmflexframegen_getframelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6773) · [Адаптер LMX: audio.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27580)

- [`audio\dsp\ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L17460)

  Получить свойства генератора frame

  **Форма вызова [`ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L17460):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_getprops(input__q input__props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить свойства ofdmflexframegen

  </details>

  **Реализация C:** [ofdmflexframegen.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-285)

  Источник: [ofdmflexframegen.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-282) · [liquid.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6756) · [Адаптер LMX: audio.lm2:17452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17452)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9cee583588dc2c19).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6757 (liquid_dsp: ofdmflexframegen_getprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6757) · [Адаптер LMX: audio.lm2:17452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17452)

- [`audio\dsp\ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L27564)

  flag возврата, указывающий, собран ли в данный момент frame.

  **Форма вызова [`ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L27564):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_is_assembled(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  рама собрана?

  </details>

  **Реализация C:** [ofdmflexframegen.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-264)

  Источник: [ofdmflexframegen.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-263) · [liquid.h:6753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6753) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_472821ec4b5bb10d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6754 (liquid_dsp: ofdmflexframegen_is_assembled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6754) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552)

- [`audio\dsp\ofdmflexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L27570)

  Печать parameter, свойств и т. д.

  **Форма вызова [`ofdmflexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L27570):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_print(input__q)
  ```

  **Реализация C:** [ofdmflexframegen.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-269)

  Источник: [liquid.h:6747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6747) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552) · [liquid.h:6748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6748) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_baa6667aa07384fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6748 (liquid_dsp: ofdmflexframegen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6748) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552)

- [`audio\dsp\ofdmflexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L27576)

  Сброс внутренних свойств object dmflexframegen

  **Форма вызова [`ofdmflexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L27576):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_reset(input__q)
  ```

  **Реализация C:** [ofdmflexframegen.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-247)

  Источник: [liquid.h:6750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6750) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552) · [liquid.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6751) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_898e8bd50746d38e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6751 (liquid_dsp: ofdmflexframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6751) · [Адаптер LMX: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27552)

- [`audio\dsp\ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L17487)

  Установить длину заголовка, определяемую пользователем

  **Форма вызова [`ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L17487):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_set_header_len(input__q input__len)
  ```

  **Реализация C:** [ofdmflexframegen.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-317)

  Источник: [liquid.h:6764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6764) · [Адаптер LMX: audio.lm2:17479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17479) · [liquid.h:6765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6765) · [Адаптер LMX: audio.lm2:17479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17479)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0de6de26209dc00b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6765 (liquid_dsp: ofdmflexframegen_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6765) · [Адаптер LMX: audio.lm2:17479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17479)

- [`audio\dsp\ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L17467)

  Установите пользовательские свойства заголовка

  **Форма вызова [`ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L17467):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_set_header_props(input__q input__props)
  ```

  **Реализация C:** [ofdmflexframegen.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-350)

  Источник: [liquid.h:6768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6768) · [Адаптер LMX: audio.lm2:17452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17452) · [liquid.h:6769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6769) · [Адаптер LMX: audio.lm2:17452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17452)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_95d5ecae8932a104).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6769 (liquid_dsp: ofdmflexframegen_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6769) · [Адаптер LMX: audio.lm2:17452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17452)

- [`audio\dsp\ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L17474)

  Установить свойства генератора frame

  **Форма вызова [`ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L17474):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_setprops(input__q input__props)
  ```

  **Реализация C:** [ofdmflexframegen.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-293)

  Источник: [liquid.h:6760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6760) · [Адаптер LMX: audio.lm2:17452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17452) · [liquid.h:6761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6761) · [Адаптер LMX: audio.lm2:17452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17452)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_276aa714121ade5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6761 (liquid_dsp: ofdmflexframegen_setprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6761) · [Адаптер LMX: audio.lm2:17452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17452)

- [`audio\dsp\ofdmflexframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L17447)

  Напишите образцы собранного каркаса.

  **Форма вызова [`ofdmflexframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L17447):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_write(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [ofdmflexframegen.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-451)

  Источник: [liquid.h:6785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6785) · [Адаптер LMX: audio.lm2:17437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17437) · [liquid.h:6789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6789) · [Адаптер LMX: audio.lm2:17437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17437)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_14576559d57b8b7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6789 (liquid_dsp: ofdmflexframegen_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6789) · [Адаптер LMX: audio.lm2:17437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17437)

- [`audio\dsp\ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L28588)

  **Форма вызова [`ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L28588):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegenprops_init_default(input__props)
  ```

  **Реализация C:** [ofdmflexframegen.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=ru#line-69)

  Источник: [liquid.h:6730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6730) · [Адаптер LMX: audio.lm2:28583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28583)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_08aff5bd6dbb2cee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6730 (liquid_dsp: ofdmflexframegenprops_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6730) · [Адаптер LMX: audio.lm2:28583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28583)

- [`audio\dsp\ofdmflexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L26399)

  создать object синхронизатора гибкого кадрирования OFDM

  **Форма вызова [`ofdmflexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L26399):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_create(input__M input__cp_len input__taper_len input__p input__callback input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object ofdmflexframesync

  </details>

  **Реализация C:** [ofdmflexframesync.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-139)

  Источник: [ofdmflexframesync.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-132) · [liquid.h:6797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6797) · [Адаптер LMX: audio.lm2:26385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26385)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2676a9a92898a4d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6804 (liquid_dsp: ofdmflexframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6804) · [Адаптер LMX: audio.lm2:26385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26385)

- [`audio\dsp\ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L27623)

  Отключить отладку object синхронизатора frame

  **Форма вызова [`ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L27623):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_debug_disable(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  отключить отладку для внутреннего синхронизатора frame OFDM

  </details>

  **Реализация C:** [ofdmflexframesync.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-422)

  Источник: [ofdmflexframesync.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-421) · [liquid.h:6868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6868) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1962c2a7203fec1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6869 (liquid_dsp: ofdmflexframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6869) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

- [`audio\dsp\ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L27629)

  Включить отладку object синхронизатора frame

  **Форма вызова [`ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L27629):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  method отладки

  включить отладку для внутреннего синхронизатора frame OFDM

  </details>

  **Реализация C:** [ofdmflexframesync.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-416)

  Источник: [ofdmflexframesync.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-411) · [liquid.h:6865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6865) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b7d7d3106cd9bc78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6866 (liquid_dsp: ofdmflexframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6866) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

- [`audio\dsp\ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L17500)

  Экспорт данных отладки в файл

  **Форма вызова [`ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L17500):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_debug_print(input__q input__filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать файл отладки для внутреннего синхронизатора frame OFDM

  </details>

  **Реализация C:** [ofdmflexframesync.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-428)

  Источник: [ofdmflexframesync.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-427) · [liquid.h:6871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6871) · [Адаптер LMX: audio.lm2:17492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17492)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b44a107611b946df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6872 (liquid_dsp: ofdmflexframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6872) · [Адаптер LMX: audio.lm2:17492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17492)

- [`audio\dsp\ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L17539)

  field заголовка декодирования (декодирование с мягким решением)

  **Форма вызова [`ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L17539):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_decode_header_soft(input__q input__soft)
  ```

  **Реализация C:** [ofdmflexframesync.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-285)

  Источник: [liquid.h:6821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6821) · [Адаптер LMX: audio.lm2:17531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17531) · [liquid.h:6822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6822) · [Адаптер LMX: audio.lm2:17531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17531)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4cf3a8a16c00489).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6822 (liquid_dsp: ofdmflexframesync_decode_header_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6822) · [Адаптер LMX: audio.lm2:17531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17531)

- [`audio\dsp\ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L17546)

  field payload декодирования (декодирование с мягким решением)

  **Форма вызова [`ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L17546):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_decode_payload_soft(input__q input__soft)
  ```

  **Реализация C:** [ofdmflexframesync.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-292)

  Источник: [liquid.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6825) · [Адаптер LMX: audio.lm2:17531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17531) · [liquid.h:6826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6826) · [Адаптер LMX: audio.lm2:17531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17531)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bbf7d63a3eaf5b43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6826 (liquid_dsp: ofdmflexframesync_decode_payload_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6826) · [Адаптер LMX: audio.lm2:17531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17531)

- [`audio\dsp\ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27635)

  Уничтожить object ofdmflexframesync

  **Форма вызова [`ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27635):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_destroy(input__q)
  ```

  **Реализация C:** [ofdmflexframesync.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-215)

  Источник: [liquid.h:6811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6811) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617) · [liquid.h:6812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6812) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1877affa93198586).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6812 (liquid_dsp: ofdmflexframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6812) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

- [`audio\dsp\ofdmflexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L17574)

  Обработка блока выборок через синхронизатор frame

  **Форма вызова [`ofdmflexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L17574):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_execute(input__q input__x input__n)
  ```

  **Реализация C:** [ofdmflexframesync.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-365)

  Источник: [liquid.h:6845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6845) · [Адаптер LMX: audio.lm2:17564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17564) · [liquid.h:6846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6846) · [Адаптер LMX: audio.lm2:17564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17564)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e896d52e2fe119ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6846 (liquid_dsp: ofdmflexframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6846) · [Адаптер LMX: audio.lm2:17564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17564)

- [`audio\dsp\ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L27597)

  запросить полученную оценку offset несущей

  **Форма вызова [`ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L27597):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_get_cfo(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  полученное offset несущей частоты

  </details>

  **Реализация C:** [ofdmflexframesync.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-384)

  Источник: [ofdmflexframesync.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-383) · [liquid.h:6853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6853) · [Адаптер LMX: audio.lm2:27591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27591)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_763a808f6463ae6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6854 (liquid_dsp: ofdmflexframesync_get_cfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6854) · [Адаптер LMX: audio.lm2:27591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27591)

- [`audio\dsp\ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L27613)

  Получить статистику данных frame

  **Форма вызова [`ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L27613):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_get_framedatastats(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить статистику данных frame

  </details>

  **Реализация C:** [ofdmflexframesync.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-396)

  Источник: [ofdmflexframesync.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-395) · [liquid.h:6859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6859) · [Адаптер LMX: audio.lm2:27607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27607)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_af01140a5c6c1e57).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6860 (liquid_dsp: ofdmflexframesync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6860) · [Адаптер LMX: audio.lm2:27607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27607)

- [`audio\dsp\ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L27603)

  запросить индикацию уровня полученного сигнала

  **Форма вызова [`ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L27603):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_get_rssi(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  method запроса

  индикация уровня принимаемого сигнала

  </details>

  **Реализация C:** [ofdmflexframesync.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-378)

  Источник: [ofdmflexframesync.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-373) · [liquid.h:6850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6850) · [Адаптер LMX: audio.lm2:27591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27591)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f61acbcf886c5f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6851 (liquid_dsp: ofdmflexframesync_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6851) · [Адаптер LMX: audio.lm2:27591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27591)

- [`audio\dsp\ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L27641)

  flag возврата, указывающий, является ли frame "open" (активно принимается)

  **Форма вызова [`ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L27641):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_is_frame_open(input__q)
  ```

  **Реализация C:** [ofdmflexframesync.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-359)

  Источник: [liquid.h:6842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6842) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617) · [liquid.h:6843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6843) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab40e0334f84c069).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6843 (liquid_dsp: ofdmflexframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6843) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

- [`audio\dsp\ofdmflexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L27647)

  Печать parameter, свойств и т. д.

  **Форма вызова [`ofdmflexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L27647):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_print(input__q)
  ```

  **Реализация C:** [ofdmflexframesync.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-238)

  Источник: [liquid.h:6814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6814) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617) · [liquid.h:6815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6815) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_365ec4448fed7dba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6815 (liquid_dsp: ofdmflexframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6815) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

- [`audio\dsp\ofdmflexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L27653)

  Сбросить внутреннее состояние object синхронизатора frame

  **Форма вызова [`ofdmflexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L27653):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_reset(input__q)
  ```

  **Реализация C:** [ofdmflexframesync.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-322)

  Источник: [liquid.h:6833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6833) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617) · [liquid.h:6834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6834) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0e88958e9e90cb0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6834 (liquid_dsp: ofdmflexframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6834) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

- [`audio\dsp\ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L27659)

  Сбросить статистику данных frame

  **Форма вызова [`ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L27659):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить статистику данных frame

  </details>

  **Реализация C:** [ofdmflexframesync.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-390)

  Источник: [ofdmflexframesync.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-389) · [liquid.h:6856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6856) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_040af0497d448550).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6857 (liquid_dsp: ofdmflexframesync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6857) · [Адаптер LMX: audio.lm2:27617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27617)

- [`audio\dsp\ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L17526)

  Установите пользовательскую callback

  **Форма вызова [`ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L17526):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_callback(input__q input__callback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить callback

  </details>

  **Реализация C:** [ofdmflexframesync.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-344)

  Источник: [ofdmflexframesync.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-343) · [liquid.h:6836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6836) · [Адаптер LMX: audio.lm2:17518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17518)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87b416484d77b572).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6837 (liquid_dsp: ofdmflexframesync_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6837) · [Адаптер LMX: audio.lm2:17518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17518)

- [`audio\dsp\ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L17513)

  установить полученную оценку offset несущей

  **Форма вызова [`ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L17513):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_cfo(input__q input__cfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить method

  полученное offset несущей частоты

  </details>

  **Реализация C:** [ofdmflexframesync.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-406)

  Источник: [ofdmflexframesync.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-401) · [liquid.h:6862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6862) · [Адаптер LMX: audio.lm2:17505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17505)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b8e6212099ae5c7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6863 (liquid_dsp: ofdmflexframesync_set_cfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6863) · [Адаптер LMX: audio.lm2:17505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17505)

- [`audio\dsp\ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L17600)

  Установить длину заголовка, определяемую пользователем

  **Форма вызова [`ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L17600):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_header_len(input__q input__len)
  ```

  **Реализация C:** [ofdmflexframesync.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-251)

  Источник: [liquid.h:6817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6817) · [Адаптер LMX: audio.lm2:17592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17592) · [liquid.h:6818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6818) · [Адаптер LMX: audio.lm2:17592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17592)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4117b694423d2d04).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6818 (liquid_dsp: ofdmflexframesync_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6818) · [Адаптер LMX: audio.lm2:17592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17592)

- [`audio\dsp\ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L17587)

  Установите пользовательские свойства заголовка

  **Форма вызова [`ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L17587):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_header_props(input__q input__props)
  ```

  **Реализация C:** [ofdmflexframesync.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-299)

  Источник: [liquid.h:6829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6829) · [Адаптер LMX: audio.lm2:17579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17579) · [liquid.h:6830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6830) · [Адаптер LMX: audio.lm2:17579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17579)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d9d9ddfb21f64a12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6830 (liquid_dsp: ofdmflexframesync_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6830) · [Адаптер LMX: audio.lm2:17579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17579)

- [`audio\dsp\ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L17559)

  Установите пользовательское field данных

  **Форма вызова [`ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L17559):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_userdata(input__q input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить пользовательское field данных (context)

  </details>

  **Реализация C:** [ofdmflexframesync.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-352)

  Источник: [ofdmflexframesync.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=ru#line-351) · [liquid.h:6839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6839) · [Адаптер LMX: audio.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c701485ed65cedf7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6840 (liquid_dsp: ofdmflexframesync_set_userdata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6840) · [Адаптер LMX: audio.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17551)

- [`audio\dsp\ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/audio.lm2#L25543)

  инициализировать распределение поднесущих по умолчанию

  **Форма вызова [`ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/audio.lm2#L25543):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframe_init_default_sctype(input__M input__p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать распределение поднесущих по умолчанию

  ключ: '.' (нулевой), 'P' (пилотный), '+' (данные).+++P++++++++P.........P++++++P+++

  </details>

  **Реализация C:** [ofdmframe.common.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=ru#line-174)

  Источник: [ofdmframe.common.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=ru#line-167) · [liquid.h:9706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9706) · [Адаптер LMX: audio.lm2:25535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25535)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f56493363a1b8166).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9709 (liquid_dsp: ofdmframe_init_default_sctype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9709) · [Адаптер LMX: audio.lm2:25535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25535)

- [`audio\dsp\ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/audio.lm2#L24671)

  инициализировать распределение поднесущих по умолчанию

  **Форма вызова [`ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/audio.lm2#L24671):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframe_init_sctype_range(input__M input__f0 input__f1 input__p)
  ```

  **Реализация C:** [ofdmframe.common.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=ru#line-220)

  Источник: [ofdmframe.common.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=ru#line-215) · [liquid.h:9712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9712) · [Адаптер LMX: audio.lm2:24660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38af53cfa945e19d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9717 (liquid_dsp: ofdmframe_init_sctype_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9717) · [Адаптер LMX: audio.lm2:24660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24660)

- [`audio\dsp\ofdmframe_print_sctype`](../../docs/core_catalog/bindings/audio.lm2#L21805)

  вывести распределение поднесущих на экран

  **Форма вызова [`ofdmframe_print_sctype`](../../docs/core_catalog/bindings/audio.lm2#L21805):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframe_print_sctype(input__p input__M)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вывести распределение поднесущих на экран

  ключ: '.' (нулевой), 'P' (пилотный), '+' (данные).+++P++++++++P.........P++++++P+++

  </details>

  **Реализация C:** [ofdmframe.common.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=ru#line-317)

  Источник: [ofdmframe.common.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=ru#line-312) · [liquid.h:9735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9735) · [Адаптер LMX: audio.lm2:21797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21797)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_588cbc626e011862).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9738 (liquid_dsp: ofdmframe_print_sctype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9738) · [Адаптер LMX: audio.lm2:21797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21797)

- [`audio\dsp\ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/audio.lm2#L21920)

  проверить type поднесущей (подсчитать количество нулевых, пилотных поднесущих и поднесущих данных в распределении)

  **Форма вызова [`ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/audio.lm2#L21920):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframe_validate_sctype(input__p input__M input__M_null input__M_pilot input__M_data)
  ```

  **Реализация C:** [ofdmframe.common.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=ru#line-272)

  Источник: [ofdmframe.common.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=ru#line-265) · [liquid.h:9722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9722) · [Адаптер LMX: audio.lm2:21908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21908)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9cad9f3cba524207).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9729 (liquid_dsp: ofdmframe_validate_sctype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9729) · [Адаптер LMX: audio.lm2:21908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21908)

- [`audio\dsp\ofdmframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L26380)

  Создайте object генератора кадра OFDM.

  **Форма вызова [`ofdmframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L26380):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_create(input__M input__cp_len input__taper_len input__p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object генератора кадров OFDM

  </details>

  **Реализация C:** [ofdmframegen.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-84)

  Источник: [ofdmframegen.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-79) · [liquid.h:9745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9745) · [Адаптер LMX: audio.lm2:26370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26370)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01e51a63626641e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9750 (liquid_dsp: ofdmframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9750) · [Адаптер LMX: audio.lm2:26370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26370)

- [`audio\dsp\ofdmframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27670)

  Уничтожить object генератора кадров OFDM

  **Форма вызова [`ofdmframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27670):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  свободное преобразование memory object

  </details>

  **Реализация C:** [ofdmframegen.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-159)

  Источник: [ofdmframegen.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-158) · [liquid.h:9755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9755) · [Адаптер LMX: audio.lm2:27664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27664)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_373a04fb2ca9d494).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9756 (liquid_dsp: ofdmframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9756) · [Адаптер LMX: audio.lm2:27664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27664)

- [`audio\dsp\ofdmframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L27676)

  Распечатать object генератора кадров OFDM на стандартный вывод

  **Форма вызова [`ofdmframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L27676):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_print(input__q)
  ```

  **Реализация C:** [ofdmframegen.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-187)

  Источник: [liquid.h:9758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9758) · [Адаптер LMX: audio.lm2:27664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27664) · [liquid.h:9759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9759) · [Адаптер LMX: audio.lm2:27664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27664)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d272eaff9eb0194b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9759 (liquid_dsp: ofdmframegen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9759) · [Адаптер LMX: audio.lm2:27664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27664)

- [`audio\dsp\ofdmframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L27682)

  Сбросить внутренние параметры object

  **Форма вызова [`ofdmframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L27682):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_reset(input__q)
  ```

  **Реализация C:** [ofdmframegen.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-200)

  Источник: [liquid.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9761) · [Адаптер LMX: audio.lm2:27664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27664) · [liquid.h:9762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9762) · [Адаптер LMX: audio.lm2:27664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27664)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c069288425fb94e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9762 (liquid_dsp: ofdmframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9762) · [Адаптер LMX: audio.lm2:27664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27664)

- [`audio\dsp\ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/audio.lm2#L17625)

  Запишите первый символ S0.

  **Форма вызова [`ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/audio.lm2#L17625):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_write_S0a(input__q input__y)
  ```

  **Реализация C:** [ofdmframegen.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-224)

  Источник: [liquid.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9764) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617) · [liquid.h:9765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9765) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57e0097f011a0e51).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9765 (liquid_dsp: ofdmframegen_write_S0a)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9765) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617)

- [`audio\dsp\ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/audio.lm2#L17632)

  Записать второй символ S0 в output buffer.

  **Форма вызова [`ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/audio.lm2#L17632):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_write_S0b(input__q input__y)
  ```

  **Реализация C:** [ofdmframegen.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-240)

  Источник: [liquid.h:9768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9768) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617) · [liquid.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9769) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8c94c01418fca1d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9769 (liquid_dsp: ofdmframegen_write_S0b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9769) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617)

- [`audio\dsp\ofdmframegen_write_S1`](../../docs/core_catalog/bindings/audio.lm2#L17639)

  Записать символ S1 в output buffer.

  **Форма вызова [`ofdmframegen_write_S1`](../../docs/core_catalog/bindings/audio.lm2#L17639):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_write_S1(input__q input__y)
  ```

  **Реализация C:** [ofdmframegen.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-255)

  Источник: [liquid.h:9772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9772) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617) · [liquid.h:9773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9773) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd4961625edd80a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9773 (liquid_dsp: ofdmframegen_write_S1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9773) · [Адаптер LMX: audio.lm2:17617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17617)

- [`audio\dsp\ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/audio.lm2#L17653)

  Записать символ данных в output buffer

  **Форма вызова [`ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/audio.lm2#L17653):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_writesymbol(input__q input__x input__y)
  ```

  **Реализация C:** [ofdmframegen.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-268)

  Источник: [liquid.h:9776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9776) · [Адаптер LMX: audio.lm2:17644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17644) · [liquid.h:9777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9777) · [Адаптер LMX: audio.lm2:17644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17644)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e63d56d93672a3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9777 (liquid_dsp: ofdmframegen_writesymbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9777) · [Адаптер LMX: audio.lm2:17644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17644)

- [`audio\dsp\ofdmframegen_writetail`](../../docs/core_catalog/bindings/audio.lm2#L17613)

  Записать хвост в output buffer

  **Форма вызова [`ofdmframegen_writetail`](../../docs/core_catalog/bindings/audio.lm2#L17613):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_writetail(input__q input__x)
  ```

  **Реализация C:** [ofdmframegen.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=ru#line-303)

  Источник: [liquid.h:9781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9781) · [Адаптер LMX: audio.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17605) · [liquid.h:9782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9782) · [Адаптер LMX: audio.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17605)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ae56f52ab2cb2d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9782 (liquid_dsp: ofdmframegen_writetail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9782) · [Адаптер LMX: audio.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17605)

- [`audio\dsp\ofdmframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L26418)

  Создайте object синхронизатора кадрирования OFDM.

  **Форма вызова [`ofdmframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L26418):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_create(input__M input__cp_len input__taper_len input__p input__callback input__userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object синхронизатора кадрирования OFDM

  </details>

  **Реализация C:** [ofdmframesync.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-179)

  Источник: [ofdmframesync.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-172) · [liquid.h:9795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9795) · [Адаптер LMX: audio.lm2:26404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8b3e336ad8cf1e99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9802 (liquid_dsp: ofdmframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9802) · [Адаптер LMX: audio.lm2:26404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26404)

- [`audio\dsp\ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L27709)

  Отключить возможности отладки

  **Форма вызова [`ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L27709):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_debug_disable(input__q)
  ```

  **Реализация C:** [ofdmframesync.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-1164)

  Источник: [liquid.h:9838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9838) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703) · [liquid.h:9839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9839) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4af9d421be2b5d36).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9839 (liquid_dsp: ofdmframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9839) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

- [`audio\dsp\ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L27715)

  Включить возможности отладки

  **Форма вызова [`ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L27715):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  включить отладку

  </details>

  **Реализация C:** [ofdmframesync.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-1138)

  Источник: [ofdmframesync.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-1137) · [liquid.h:9835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9835) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_36b0d7059cf3d1b3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9836 (liquid_dsp: ofdmframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9836) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

- [`audio\dsp\ofdmframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L17666)

  Экспорт отладки в конкретный файл

  **Форма вызова [`ofdmframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L17666):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_debug_print(input__q input__filename)
  ```

  **Реализация C:** [ofdmframesync.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-1175)

  Источник: [liquid.h:9841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9841) · [Адаптер LMX: audio.lm2:17658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17658) · [liquid.h:9842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9842) · [Адаптер LMX: audio.lm2:17658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17658)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2937239d29dc38ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9842 (liquid_dsp: ofdmframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9842) · [Адаптер LMX: audio.lm2:17658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17658)

- [`audio\dsp\ofdmframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27721)

  Уничтожить object синхронизатора кадрирования OFDM, освободив всю внутреннюю memory.

  **Форма вызова [`ofdmframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27721):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_destroy(input__q)
  ```

  **Реализация C:** [ofdmframesync.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-303)

  Источник: [liquid.h:9809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9809) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703) · [liquid.h:9810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9810) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_53d9880cceb2272e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9810 (liquid_dsp: ofdmframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9810) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

- [`audio\dsp\ofdmframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L17694)

  Обработка выборки в buffer (обнаружение преамбулы, синхронизация и т. д.)

  **Форма вызова [`ofdmframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L17694):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_execute(input__q input__x input__n)
  ```

  **Реализация C:** [ofdmframesync.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-396)

  Источник: [liquid.h:9821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9821) · [Адаптер LMX: audio.lm2:17684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17684) · [liquid.h:9822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9822) · [Адаптер LMX: audio.lm2:17684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17684)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6a0891a6ed3c0597).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9822 (liquid_dsp: ofdmframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9822) · [Адаптер LMX: audio.lm2:17684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17684)

- [`audio\dsp\ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L27693)

  Получить текущую оценку offset оператора связи

  **Форма вызова [`ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L27693):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_get_cfo(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить оценку offset несущей частоты приемника

  </details>

  **Реализация C:** [ofdmframesync.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-451)

  Источник: [ofdmframesync.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-450) · [liquid.h:9829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9829) · [Адаптер LMX: audio.lm2:27687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27687)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03afc6b284dc8e9c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9830 (liquid_dsp: ofdmframesync_get_cfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9830) · [Адаптер LMX: audio.lm2:27687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27687)

- [`audio\dsp\ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L27699)

  Получить индикацию уровня принимаемого сигнала (RSSI)

  **Форма вызова [`ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L27699):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_get_rssi(input__q)
  ```

  **Реализация C:** [ofdmframesync.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-445)

  Источник: [liquid.h:9826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9826) · [Адаптер LMX: audio.lm2:27687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27687) · [liquid.h:9827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9827) · [Адаптер LMX: audio.lm2:27687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27687)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c95c7620f3b56aed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9827 (liquid_dsp: ofdmframesync_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9827) · [Адаптер LMX: audio.lm2:27687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27687)

- [`audio\dsp\ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L27727)

  flag возврата, указывающий, является ли frame "open" (активно принимается)

  **Форма вызова [`ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L27727):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_is_frame_open(input__q)
  ```

  **Реализация C:** [ofdmframesync.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-391)

  Источник: [liquid.h:9818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9818) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703) · [liquid.h:9819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9819) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_60275689a5c7bfa7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9819 (liquid_dsp: ofdmframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9819) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

- [`audio\dsp\ofdmframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L27733)

  Распечатать object синхронизатора кадрирования OFDM на стандартный вывод

  **Форма вызова [`ofdmframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L27733):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_print(input__q)
  ```

  **Реализация C:** [ofdmframesync.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-348)

  Источник: [liquid.h:9812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9812) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703) · [liquid.h:9813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9813) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a086fb200b0af17d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9813 (liquid_dsp: ofdmframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9813) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

- [`audio\dsp\ofdmframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L27739)

  Сброс object синхронизатора кадрирования OFDM

  **Форма вызова [`ofdmframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L27739):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_reset(input__q)
  ```

  **Реализация C:** [ofdmframesync.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-361)

  Источник: [liquid.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9815) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703) · [liquid.h:9816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9816) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e5892420b7251082).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9816 (liquid_dsp: ofdmframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9816) · [Адаптер LMX: audio.lm2:27703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27703)

- [`audio\dsp\ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L17679)

  Установить оценку offset несущей

  **Форма вызова [`ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L17679):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_set_cfo(input__q input__cfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить оценку offset несущей частоты приемника

  </details>

  **Реализация C:** [ofdmframesync.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-457)

  Источник: [ofdmframesync.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=ru#line-456) · [liquid.h:9832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9832) · [Адаптер LMX: audio.lm2:17671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17671)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92be05a91d978165).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:9833 (liquid_dsp: ofdmframesync_set_cfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9833) · [Адаптер LMX: audio.lm2:17671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17671)

<a id="family-dsp-pilot"></a>
### Пилотные символы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload_len`, `_pilot_spacing` | Число полезных символов и расстояние между вставляемыми pilot-символами. |

- [`audio\dsp\qpilot_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L31176)

  получить длину frame с определенной длиной payload и расстоянием между пилотами

  **Форма вызова [`qpilot_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L31176):**

  ```lm2
  audio\dsp\liquid_dsp\qpilot_frame_len(input__payload_len input__pilot_spacing)
  ```

  **Реализация C:** [qpilotgen.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-44)

  Источник: [qpilotgen.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-43) · [liquid.h:5963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5963) · [Адаптер LMX: audio.lm2:31168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e361339a1e5358f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5964 (liquid_dsp: qpilot_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5964) · [Адаптер LMX: audio.lm2:31168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31168)

- [`audio\dsp\qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L28270)

  Получить длину frame, включая пилоты [символы]

  **Форма вызова [`qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L28270):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_get_frame_len(input__q)
  ```

  <a id="worked-capi_24cf8e8e0b02826b"></a>
  **Пример на LMX · `qpilotgen_get_frame_len`**

  Сравним результат `qpilotgen_get_frame_len` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\qpilotgen_get_frame_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину frame в символах

  </details>

  **Реализация C:** [qpilotgen.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-151)

  Источник: [qpilotgen.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-150) · [liquid.h:5993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5993) · [Адаптер LMX: audio.lm2:28264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24cf8e8e0b02826b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5994 (liquid_dsp: qpilotgen_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5994) · [Адаптер LMX: audio.lm2:28264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28264)

- [`audio\dsp\qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L28341)

  Получить длину frame, включая пилоты [символы]

  **Форма вызова [`qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L28341):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_frame_len(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину frame в символах

  </details>

  **Реализация C:** [qpilotsync.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-168)

  Источник: [qpilotsync.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-167) · [liquid.h:6029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6029) · [Адаптер LMX: audio.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28335)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30321ddc26c933ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:6030 (liquid_dsp: qpilotsync_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6030) · [Адаптер LMX: audio.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28335)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
