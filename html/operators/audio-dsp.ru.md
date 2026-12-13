# Обработка сигналов

Обработка сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Потоковая обработка работает с последовательностью отсчётов. Объект фильтра, синхронизатора или генератора хранит состояние между вызовами; подготовка, обработка блоков, сброс и освобождение образуют его обычный цикл работы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4768) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Осцилляторы и генерация сигналов](audio-dsp--oscillators.ru.md) | 145 |
| [Усиление и автоматическая регулировка](audio-dsp--gain.ru.md) | 81 |
| [Фильтры — 1](audio-dsp--filters-01.ru.md) | 300 |
| [Фильтры — 2](audio-dsp--filters-02.ru.md) | 215 |
| [Изменение частоты дискретизации](audio-dsp--resampling.ru.md) | 217 |
| [Спектральные преобразования](audio-dsp--transforms.ru.md) | 154 |
| [Векторные и матричные вычисления](audio-dsp--vector-math.ru.md) | 260 |
| [Числовые и специальные функции](audio-dsp--numeric.ru.md) | 56 |
| [Модуляция и демодуляция](audio-dsp--modulation.ru.md) | 178 |
| [Кадры и пакетная передача](audio-dsp--framing.ru.md) | 194 |
| [Кодирование и контроль ошибок](audio-dsp--coding.ru.md) | 62 |
| [Синхронизация и оценка канала](audio-dsp--synchronization.ru.md) | 255 |
| [Буферы и задержки](audio-dsp--buffers.ru.md) | 82 |
| [Поиск оптимума и генетические алгоритмы](audio-dsp--optimization.ru.md) | 54 |

## Содержание

- [Последовательности и корреляция](#purpose-sequences)
- [Оконные функции](#purpose-windows)
- [Квантование и преобразование отсчётов](#purpose-quantization)
- [Параметры, память и диагностика](#purpose-utilities)

<a id="purpose-sequences"></a>
## Последовательности и корреляция

Известные последовательности используют как тестовый сигнал или опорный шаблон. Корреляция оценивает сходство и сдвиг между последовательностями.

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_bs`, `_bs1`, `_bs2`, `_bs3`, `_ms` | Битовые последовательности и генератор m-последовательности; операции сравнения читают обе последовательности. |
| `_m`, `_g`, `_a` | Разрядность регистра, порождающий полином и его начальное состояние. |
| `_x`, `_n`, `_window_size`, `_delay` | Входные отсчёты/их число, размер окна корреляции и задержка в отсчётах. |
| `_rxx` | Место для вычисленного значения автокорреляции. |
| `_i`, `_v`, `_bit`, `num_bits` | Индекс бита, записываемое значение либо число битов, генерируемых за шаг. |

- [`audio\dsp\autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L33570)

  Создайте object автокоррелятора с определенной длиной окна и задержкой.

  **Форма вызова [`autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L33570):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_create(input__window_size input__delay)
  ```

  **Реализация C:** [autocorr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-56)

  Источник: [liquid.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3226) · [Адаптер LMX: audio.lm2:33562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33562) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:33562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33562)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d55af417e4557818).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:33562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33562)

- [`audio\dsp\autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5274)

  Уничтожить object автокоррелятора, освободив внутреннюю memory

  **Форма вызова [`autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5274):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_destroy(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-81)

  Источник: [liquid.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3233) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b120c337118e6120).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268)

- [`audio\dsp\autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11340)

  Вычислите одиночный выходной сигнал автокорреляции

  **Форма вызова [`autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11340):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_execute(input__q input__rxx)
  ```

  **Реализация C:** [autocorr.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-149)

  Источник: [liquid.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3256) · [Адаптер LMX: audio.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11332) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11332)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6524f7186e3b7eef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11332)

- [`audio\dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11372)

  Вычислить автокорреляцию на блоке выборок; входной и выходной array могут иметь один и тот же pointer

  **Форма вызова [`autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11372):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_execute_block(input__q input__x input__n input__rxx)
  ```

  **Реализация C:** [autocorr.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-170)

  Источник: [liquid.h:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3262) · [Адаптер LMX: audio.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11360) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11360)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_234b03e7d24bdb49).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11360)

- [`audio\dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5264)

  вернуть сумму квадратов буферизованных выборок

  **Форма вызова [`autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5264):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_get_energy(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-187)

  Источник: [liquid.h:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3273) · [Адаптер LMX: audio.lm2:5258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5258) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:5258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5258)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7067d3fce0a8a074).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_get_energy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:5258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5258)

- [`audio\dsp\autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5280)

  Вывести parameter автокоррелятора на стандартный вывод

  **Форма вызова [`autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5280):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_print(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-112)

  Источник: [liquid.h:3239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3239) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c23cf02aca7f329d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268)

- [`audio\dsp\autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11327)

  Вставьте образец в object автокоррелятора

  **Форма вызова [`autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11327):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_push(input__q input__x)
  ```

  **Реализация C:** [autocorr.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-119)

  Источник: [liquid.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3242) · [Адаптер LMX: audio.lm2:11319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11319) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:11319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eed4bfcc20f5648b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:11319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11319)

- [`audio\dsp\autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5286)

  Сбросить внутренние параметры object автокоррелятора

  **Форма вызова [`autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5286):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_reset(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-96)

  Источник: [liquid.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3236) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e5c39def9669700).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5268)

- [`audio\dsp\autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L11355)

  Записать блок выборок в object автокоррелятора

  **Форма вызова [`autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L11355):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_write(input__q input__x input__n)
  ```

  **Реализация C:** [autocorr.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-138)

  Источник: [liquid.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3248) · [Адаптер LMX: audio.lm2:11345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11345) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:11345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11345)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_27b8b85d9de0d87c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3276 (liquid_dsp: autocorr_cccf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [Адаптер LMX: audio.lm2:11345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11345)

- [`audio\dsp\autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33582)

  Создайте object автокоррелятора с определенной длиной окна и задержкой.

  **Форма вызова [`autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33582):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_create(input__window_size input__delay)
  ```

  **Реализация C:** [autocorr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-56)

  Источник: [liquid.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3226) · [Адаптер LMX: audio.lm2:33574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33574) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:33574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33574)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_00b0cd878bb9aab1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:33574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33574)

- [`audio\dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5317)

  Уничтожить object автокоррелятора, освободив внутреннюю memory

  **Форма вызова [`autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5317):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_destroy(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-81)

  Источник: [liquid.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3233) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eed3c43798e7a742).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311)

- [`audio\dsp\autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11398)

  Вычислите одиночный выходной сигнал автокорреляции

  **Форма вызова [`autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11398):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_execute(input__q input__rxx)
  ```

  **Реализация C:** [autocorr.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-149)

  Источник: [liquid.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3256) · [Адаптер LMX: audio.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11390) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33eaee734354cb88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11390)

- [`audio\dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11430)

  Вычислить автокорреляцию на блоке выборок; входной и выходной array могут иметь один и тот же pointer

  **Форма вызова [`autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11430):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_execute_block(input__q input__x input__n input__rxx)
  ```

  **Реализация C:** [autocorr.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-170)

  Источник: [liquid.h:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3262) · [Адаптер LMX: audio.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11418) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b72bf5697079140).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11418)

- [`audio\dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5307)

  вернуть сумму квадратов буферизованных выборок

  **Форма вызова [`autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5307):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_get_energy(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-187)

  Источник: [liquid.h:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3273) · [Адаптер LMX: audio.lm2:5301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5301) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:5301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5301)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3bc5fc55847bba6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_get_energy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:5301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5301)

- [`audio\dsp\autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5323)

  Вывести parameter автокоррелятора на стандартный вывод

  **Форма вызова [`autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5323):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_print(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-112)

  Источник: [liquid.h:3239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3239) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e44e108269145a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311)

- [`audio\dsp\autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11385)

  Вставьте образец в object автокоррелятора

  **Форма вызова [`autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11385):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [autocorr.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-119)

  Источник: [liquid.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3242) · [Адаптер LMX: audio.lm2:11377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11377) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:11377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3a5b9737394cfe9d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:11377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11377)

- [`audio\dsp\autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5329)

  Сбросить внутренние параметры object автокоррелятора

  **Форма вызова [`autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5329):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_reset(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-96)

  Источник: [liquid.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3236) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9df71cbca23bbdac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5311)

- [`audio\dsp\autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L11413)

  Записать блок выборок в object автокоррелятора

  **Форма вызова [`autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L11413):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_write(input__q input__x input__n)
  ```

  **Реализация C:** [autocorr.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-138)

  Источник: [liquid.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3248) · [Адаптер LMX: audio.lm2:11403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11403) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:11403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83ac4a5f7a8d6fc4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3281 (liquid_dsp: autocorr_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [Адаптер LMX: audio.lm2:11403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11403)

- [`audio\dsp\bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L5549)

  накапливать 1 в двоичной последовательности

  **Форма вызова [`bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L5549):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_accumulate(input__bs)
  ```

  **Реализация C:** [bsequence.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-257)

  Источник: [bsequence.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-256) · [liquid.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10609) · [Адаптер LMX: audio.lm2:5542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5542)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1c554187fecd9f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10610 (liquid_dsp: bsequence_accumulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10610) · [Адаптер LMX: audio.lm2:5542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5542)

- [`audio\dsp\bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L5481)

  вычислить двоичное сложение двух битовых последовательностей

  **Форма вызова [`bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L5481):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_add(input__bs1 input__bs2 input__bs3)
  ```

  **Реализация C:** [bsequence.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-213)

  Источник: [bsequence.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-212) · [liquid.h:10603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10603) · [Адаптер LMX: audio.lm2:5468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c4cfb909ca1d41ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10604 (liquid_dsp: bsequence_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10604) · [Адаптер LMX: audio.lm2:5468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5468)

- [`audio\dsp\bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L5517)

  круговой сдвиг (влево)

  **Форма вызова [`bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L5517):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_circshift(input__bs)
  ```

  **Реализация C:** [bsequence.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-175)

  Источник: [bsequence.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-174) · [liquid.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10597) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d9c4bd6555d4662).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10598 (liquid_dsp: bsequence_circshift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10598) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510)

- [`audio\dsp\bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L5506)

  Сопоставьте две двоичные последовательности вместе

  **Форма вызова [`bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L5506):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_correlate(input__bs1 input__bs2)
  ```

  **Реализация C:** [bsequence.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-186)

  Источник: [bsequence.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-185) · [liquid.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10600) · [Адаптер LMX: audio.lm2:5496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5496)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1cf2ae0af5169bd1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10601 (liquid_dsp: bsequence_correlate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10601) · [Адаптер LMX: audio.lm2:5496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5496)

- [`audio\dsp\bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L33669)

  Создайте двоичную последовательность определенной длины (количества bit)

  **Форма вызова [`bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L33669):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_create(input_num_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте двоичную последовательность определенной длины

  </details>

  **Реализация C:** [bsequence.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-46)

  Источник: [bsequence.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-45) · [liquid.h:10577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10577) · [Адаптер LMX: audio.lm2:33663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33663)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2aca2d24ad77ce1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10578 (liquid_dsp: bsequence_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10578) · [Адаптер LMX: audio.lm2:33663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33663)

- [`audio\dsp\bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L5464)

  Дополнительные коды

  **Форма вызова [`bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L5464):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_create_ccodes(input__a input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать две последовательности дополнительными кодами.  последовательности должны иметь длину не менее 8 и степень 2 (например, 8, 16, 32, 64,...)

  инициализировать две последовательности дополняющими кодами. Последовательности должны иметь длину не менее 8 и степень 2 (например, 8, 16, 32, 64,...))

  </details>

  **Реализация C:** [bsequence.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-293)

  Источник: [bsequence.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-291) · [liquid.h:10618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10618) · [Адаптер LMX: audio.lm2:5456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5456)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be62df859125b8d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10624 (liquid_dsp: bsequence_create_ccodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10624) · [Адаптер LMX: audio.lm2:5456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5456)

- [`audio\dsp\bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5524)

  Свободная memory в двоичной последовательности

  **Форма вызова [`bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5524):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_destroy(input__bs)
  ```

  **Реализация C:** [bsequence.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-82)

  Источник: [bsequence.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-81) · [liquid.h:10580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10580) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4da9587544a653fa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10581 (liquid_dsp: bsequence_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10581) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510)

- [`audio\dsp\bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5556)

  Длина гена object двоичной последовательности (количество bit)

  **Форма вызова [`bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5556):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_get_length(input__bs)
  ```

  <a id="worked-capi_4c69b4b0a0cd079b"></a>
  **Пример на LMX · `bsequence_get_length`**

  Сравним результат `bsequence_get_length` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\bsequence_get_length(_bs)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть количество единиц в последовательности

  </details>

  **Реализация C:** [bsequence.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-269)

  Источник: [bsequence.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-268) · [liquid.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10612) · [Адаптер LMX: audio.lm2:5542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5542)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c69b4b0a0cd079b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10613 (liquid_dsp: bsequence_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10613) · [Адаптер LMX: audio.lm2:5542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5542)

- [`audio\dsp\bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L11602)

  Значение bit Gen двоичной последовательности, индексированной определенным bit

  **Форма вызова [`bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L11602):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_index(input__bs input__i)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть i-й bit последовательности

  </details>

  **Реализация C:** [bsequence.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-275)

  Источник: [bsequence.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-274) · [liquid.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10615) · [Адаптер LMX: audio.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11593)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2418e77c616362a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10616 (liquid_dsp: bsequence_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10616) · [Адаптер LMX: audio.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11593)

- [`audio\dsp\bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L11575)

  инициализировать последовательность во внешнем array

  **Форма вызова [`bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L11575):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_init(input__bs input__v)
  ```

  **Реализация C:** [bsequence.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-96)

  Источник: [bsequence.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-95) · [liquid.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10586) · [Адаптер LMX: audio.lm2:11566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11566)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_345b1fcda6e4e9b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10587 (liquid_dsp: bsequence_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10587) · [Адаптер LMX: audio.lm2:11566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11566)

- [`audio\dsp\bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L11561)

  Инициализировать object bsequence на object msequence

  **Форма вызова [`bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L11561):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_init_msequence(input__bs input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать object bsequence для object msequence

  </details>

  **Реализация C:** [msequence.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-201)

  Источник: [msequence.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-198) · [liquid.h:10701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10701) · [Адаптер LMX: audio.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11553)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae8a9119ba2c2c25).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10704 (liquid_dsp: bsequence_init_msequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10704) · [Адаптер LMX: audio.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11553)

- [`audio\dsp\bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L5492)

  вычислить двоичное умножение двух битовых последовательностей

  **Форма вызова [`bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L5492):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_mul(input__bs1 input__bs2 input__bs3)
  ```

  **Реализация C:** [bsequence.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-235)

  Источник: [bsequence.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-234) · [liquid.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10606) · [Адаптер LMX: audio.lm2:5468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb80916913c4eecd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10607 (liquid_dsp: bsequence_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10607) · [Адаптер LMX: audio.lm2:5468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5468)

- [`audio\dsp\bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L5531)

  Вывести последовательность на экран

  **Форма вызова [`bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L5531):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_print(input__bs)
  ```

  **Реализация C:** [bsequence.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-117)

  Источник: [bsequence.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-116) · [liquid.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10590) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a942f614e417184).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10591 (liquid_dsp: bsequence_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10591) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510)

- [`audio\dsp\bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L11589)

  Вставить bit в конец двоичной последовательности

  **Форма вызова [`bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L11589):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_push(input__bs input__bit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вставить bit справа

  </details>

  **Реализация C:** [bsequence.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-147)

  Источник: [bsequence.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-146) · [liquid.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10593) · [Адаптер LMX: audio.lm2:11580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_872e375916b77270).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10594 (liquid_dsp: bsequence_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10594) · [Адаптер LMX: audio.lm2:11580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11580)

- [`audio\dsp\bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L5538)

  Очистить двоичную последовательность (установить 0)

  **Форма вызова [`bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L5538):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_reset(input__bs)
  ```

  **Реализация C:** [bsequence.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-89)

  Источник: [liquid.h:10583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10583) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510) · [liquid.h:10584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10584) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a50047106dfe1819).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10584 (liquid_dsp: bsequence_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10584) · [Адаптер LMX: audio.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5510)

- [`audio\dsp\msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L28647)

  Продвижение m-последовательности в сдвиговом регистре, возврат выходного bit

  **Форма вызова [`msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L28647):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_advance(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  продвижение mпоследовательности в сдвиговом регистре, возврат выходного bit

  </details>

  **Реализация C:** [msequence.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-163)

  Источник: [msequence.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-162) · [liquid.h:10688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10688) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d9f9b25fed9cc90).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10689 (liquid_dsp: msequence_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10689) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

- [`audio\dsp\msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L28687)

  Скопировать object последовательности максимальной длины (m-последовательности)

  **Форма вызова [`msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L28687):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_copy(input_q_orig)
  ```

  **Реализация C:** [msequence.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-75)

  Источник: [msequence.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-74) · [liquid.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10673) · [Адаптер LMX: audio.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28681)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb072beb04219c47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10674 (liquid_dsp: msequence_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10674) · [Адаптер LMX: audio.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28681)

- [`audio\dsp\msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L33054)

  Создайте object последовательности максимальной длины (m-последовательность) с длиной внутреннего сдвигового регистра _m bit.

  **Форма вызова [`msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L33054):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create(input__m input__g input__a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создайте object последовательности максимальной длины (m-последовательность) с длиной внутреннего сдвигового регистра _m bit.

  </details>

  **Реализация C:** [msequence.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-51)

  Источник: [msequence.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-46) · [liquid.h:10664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10664) · [Адаптер LMX: audio.lm2:33044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_edd1ed5da4836521).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10669 (liquid_dsp: msequence_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10669) · [Адаптер LMX: audio.lm2:33044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33044)

- [`audio\dsp\msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33101)

  Создает последовательность максимальной длины по умолчанию.

  **Форма вызова [`msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33101):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create_default(input__m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создает последовательность максимальной длины по умолчанию

  </details>

  **Реализация C:** [msequence.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-105)

  Источник: [msequence.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-104) · [liquid.h:10679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10679) · [Адаптер LMX: audio.lm2:33094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33094)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b96ab5786b33c45).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10680 (liquid_dsp: msequence_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10680) · [Адаптер LMX: audio.lm2:33094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33094)

- [`audio\dsp\msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L32797)

  создать object последовательности максимальной длины (m-последовательности) из полинома генератора

  **Форма вызова [`msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L32797):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create_genpoly(input__g)
  ```

  **Реализация C:** [msequence.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-88)

  Источник: [msequence.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-87) · [liquid.h:10676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10676) · [Адаптер LMX: audio.lm2:32791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32791)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ca85b03af5b2cc32).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10677 (liquid_dsp: msequence_create_genpoly)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10677) · [Адаптер LMX: audio.lm2:32791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32791)

- [`audio\dsp\msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28621)

  Уничтожить object msequence, освободив всю внутреннюю memory.

  **Форма вызова [`msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28621):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_destroy(input__m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object msequence, освободив всю внутреннюю memory

  </details>

  **Реализация C:** [msequence.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-148)

  Источник: [msequence.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-147) · [liquid.h:10682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10682) · [Адаптер LMX: audio.lm2:28615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8903546f590f25e0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10683 (liquid_dsp: msequence_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10683) · [Адаптер LMX: audio.lm2:28615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28615)

- [`audio\dsp\msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L18154)

  Сгенерируйте псевдослучайный символ из сдвигового регистра, увеличивая bit _bps и возвращая сжатый символ.

  **Форма вызова [`msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L18154):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_generate_symbol(input__ms input__bps)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  генерировать псевдослучайный символ из сдвигового регистра

  </details>

  **Реализация C:** [msequence.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-179)

  Источник: [msequence.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-176) · [liquid.h:10691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10691) · [Адаптер LMX: audio.lm2:18146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18146)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_60a99df51a6d3bcc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10695 (liquid_dsp: msequence_generate_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10695) · [Адаптер LMX: audio.lm2:18146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18146)

- [`audio\dsp\msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L32751)

  Измерьте период полинома генератора

  **Форма вызова [`msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L32751):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_genpoly_period(input__g)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  измерить период генераторного полинома

  </details>

  **Реализация C:** [msequence.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-268)

  Источник: [msequence.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-267) · [liquid.h:10726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10726) · [Адаптер LMX: audio.lm2:32745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5fccf46c449a3b08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10727 (liquid_dsp: msequence_genpoly_period)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10727) · [Адаптер LMX: audio.lm2:32745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32745)

- [`audio\dsp\msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L28653)

  Получите полином генератора, g

  **Форма вызова [`msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L28653):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_genpoly(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить полином генератора, g

  </details>

  **Реализация C:** [msequence.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-226)

  Источник: [msequence.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-225) · [liquid.h:10713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10713) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_570c540fcc44253b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10714 (liquid_dsp: msequence_get_genpoly)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10714) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

- [`audio\dsp\msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L28659)

  Получить длину образующего полинома, г (м)

  **Форма вызова [`msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L28659):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_genpoly_length(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину образующего полинома, г (м)

  </details>

  **Реализация C:** [msequence.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-214)

  Источник: [msequence.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-213) · [liquid.h:10707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10707) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4329d30780ada9e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10708 (liquid_dsp: msequence_get_genpoly_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10708) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

- [`audio\dsp\msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L28665)

  Получить длину последовательности (n=2^m-1)

  **Форма вызова [`msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L28665):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_length(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину последовательности

  </details>

  **Реализация C:** [msequence.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-220)

  Источник: [msequence.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-219) · [liquid.h:10710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10710) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f524f7873d76bcd2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10711 (liquid_dsp: msequence_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10711) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

- [`audio\dsp\msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L28671)

  Получить внутреннее состояние последовательности

  **Форма вызова [`msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L28671):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_state(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить внутреннее состояние последовательности

  </details>

  **Реализация C:** [msequence.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-232)

  Источник: [msequence.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-231) · [liquid.h:10716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10716) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d2dd82ce96e4b584).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10717 (liquid_dsp: msequence_get_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10717) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

- [`audio\dsp\msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L28677)

  Измерьте период сдвигового регистра (должен быть 2^m-1 с правильным полиномом генератора)

  **Форма вызова [`msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L28677):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_measure_period(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  измерьте период сдвигового регистра (должен быть 2^m-1 с правильным полиномом генератора)

  </details>

  **Реализация C:** [msequence.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-249)

  Источник: [msequence.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-248) · [liquid.h:10723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10723) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e96d58c59441ebd2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10724 (liquid_dsp: msequence_measure_period)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10724) · [Адаптер LMX: audio.lm2:28641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28641)

- [`audio\dsp\msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L28627)

  Выводит внутреннее состояние последовательности на экран.

  **Форма вызова [`msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L28627):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_print(input__m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выводит внутреннее состояние последовательности на экран

  </details>

  **Реализация C:** [msequence.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-155)

  Источник: [msequence.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-154) · [liquid.h:10685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10685) · [Адаптер LMX: audio.lm2:28615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98f515fdcce012d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10686 (liquid_dsp: msequence_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10686) · [Адаптер LMX: audio.lm2:28615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28615)

- [`audio\dsp\msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L28637)

  Сброс регистра сдвига мпоследовательности в исходное состояние, обычно '1'.

  **Форма вызова [`msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L28637):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_reset(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить сдвиговый регистр msequence в исходное состояние, обычно '1'

  </details>

  **Реализация C:** [msequence.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-192)

  Источник: [msequence.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-191) · [liquid.h:10698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10698) · [Адаптер LMX: audio.lm2:28631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b415475fe461694).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10699 (liquid_dsp: msequence_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10699) · [Адаптер LMX: audio.lm2:28631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28631)

- [`audio\dsp\msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L18142)

  Установите внутреннее состояние последовательности

  **Форма вызова [`msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L18142):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_set_state(input__ms input__a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить внутреннее состояние последовательности

  </details>

  **Реализация C:** [msequence.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-238)

  Источник: [msequence.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-237) · [liquid.h:10719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10719) · [Адаптер LMX: audio.lm2:18134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f7936029a06b6e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10720 (liquid_dsp: msequence_set_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10720) · [Адаптер LMX: audio.lm2:18134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18134)

<a id="purpose-windows"></a>
## Оконные функции

Оконная функция задаёт вес отсчёта внутри конечного блока. Перед спектральным анализом эти веса умножаются на отсчёты выбранного окна.

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_i`, `_wlen` | Индекс отсчёта окна и полная длина окна в отсчётах. |
| `_beta`, `_as`, `_t`, `_dt`, `_arg`, `_type` | Параметры выбранного окна: форма, подавление в dB или дробное смещение; `_type` выбирает семейство окна. |
| `_v`, `_n` | Для объекта `window` — добавляемые отсчёты и их число; чтение возвращает текущий непрерывный участок окна. |

- [`audio\dsp\blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32850)

  **Форма вызова [`blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32850):**

  ```lm2
  audio\dsp\liquid_dsp\blackmanharris(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-383)

  Источник: [liquid.h:7979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7979) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843) · [windows.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-383)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb3a8fb5c02aba7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7979 (liquid_dsp: blackmanharris)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7979) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

- [`audio\dsp\blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32856)

  **Форма вызова [`blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32856):**

  ```lm2
  audio\dsp\liquid_dsp\blackmanharris7(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-386)

  Источник: [liquid.h:7980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7980) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843) · [windows.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-386)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3bf9eb5810615c0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7980 (liquid_dsp: blackmanharris7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7980) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

- [`audio\dsp\flattop`](../../docs/core_catalog/bindings/audio.lm2#L32862)

  **Форма вызова [`flattop`](../../docs/core_catalog/bindings/audio.lm2#L32862):**

  ```lm2
  audio\dsp\liquid_dsp\flattop(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-389)

  Источник: [liquid.h:7981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7981) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843) · [windows.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d69d076b56c60874).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7981 (liquid_dsp: flattop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7981) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

- [`audio\dsp\hann`](../../docs/core_catalog/bindings/audio.lm2#L32874)

  **Форма вызова [`hann`](../../docs/core_catalog/bindings/audio.lm2#L32874):**

  ```lm2
  audio\dsp\liquid_dsp\hann(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-380)

  Источник: [liquid.h:7978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7978) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843) · [windows.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-380)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8311e57dfc27fa6a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7978 (liquid_dsp: hann)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7978) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

- [`audio\dsp\kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27467)

  shim для поддержки устаревших API (обратно совместим с 1.3.2)

  **Форма вызова [`kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27467):**

  ```lm2
  audio\dsp\liquid_dsp\kaiser(input__i input__wlen input__beta input__dt)
  ```

  **Реализация C:** [windows.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-374)

  Источник: [windows.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-372) · [liquid.h:7975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7975) · [Адаптер LMX: audio.lm2:27454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27454)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e41c2983bac8fae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7976 (liquid_dsp: kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7976) · [Адаптер LMX: audio.lm2:27454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27454)

- [`audio\dsp\kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L8614)

  возвращает бета-коэффициент окна Кайзера, давая целевое затухание в полосе задерживания фильтра (As) [Vaidyanathan:1993]

  **Форма вызова [`kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L8614):**

  ```lm2
  audio\dsp\liquid_dsp\kaiser_beta_As(input__as)
  ```

  <a id="worked-capi_313e5472dee0cf67"></a>
  **Пример на LMX · `kaiser_beta_As`**

  Измерим отклонение результата `kaiser_beta_As` от опорного значения `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\kaiser_beta_As(_as)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает бета-коэффициент окна Кайзера, давая целевое затухание в полосе задерживания фильтра (_as) [Vaidyanathan:1993]

  </details>

  **Реализация C:** [firdes.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-248)

  Источник: [firdes.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-245) · [liquid.h:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2646) · [Адаптер LMX: audio.lm2:8608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8608)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_313e5472dee0cf67).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:2649 (liquid_dsp: kaiser_beta_As)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2649) · [Адаптер LMX: audio.lm2:8608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8608)

- [`audio\dsp\kbd`](../../docs/core_catalog/bindings/audio.lm2#L27261)

  **Форма вызова [`kbd`](../../docs/core_catalog/bindings/audio.lm2#L27261):**

  ```lm2
  audio\dsp\liquid_dsp\kbd(input__i input__wlen input__beta)
  ```

  **Реализация C:** [windows.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-398)

  Источник: [liquid.h:7984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7984) · [Адаптер LMX: audio.lm2:27252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27252) · [windows.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3dce0343f807f168).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7984 (liquid_dsp: kbd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7984) · [Адаптер LMX: audio.lm2:27252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27252)

- [`audio\dsp\kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26290)

  **Форма вызова [`kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26290):**

  ```lm2
  audio\dsp\liquid_dsp\kbd_window(input__wlen input__beta input__w)
  ```

  **Реализация C:** [windows.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-401)

  Источник: [liquid.h:7985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7985) · [Адаптер LMX: audio.lm2:26281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26281) · [windows.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_005937bc3daca490).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7985 (liquid_dsp: kbd_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7985) · [Адаптер LMX: audio.lm2:26281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26281)

- [`audio\dsp\liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32881)

  Окно Блэкмана-Харриса

  **Форма вызова [`liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32881):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_blackmanharris(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно Блэкмана-Харриса [harris:1978]

  </details>

  **Реализация C:** [windows.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-262)

  Источник: [windows.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-261) · [liquid.h:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7925) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7b89ee57c14b8326).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7928 (liquid_dsp: liquid_blackmanharris)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7928) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

- [`audio\dsp\liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32888)

  Окно Блэкмана-Харриса 7-го порядка.

  **Форма вызова [`liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32888):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_blackmanharris7(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно Блэкмана-Харриса 7-го порядка

  </details>

  **Реализация C:** [windows.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-283)

  Источник: [windows.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-282) · [liquid.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7931) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e3018c00f2f56e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7934 (liquid_dsp: liquid_blackmanharris7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7934) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

- [`audio\dsp\liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L32895)

  Окно с плоской верхушкой

  **Форма вызова [`liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L32895):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_flattop(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно с плоской верхушкой

  </details>

  **Реализация C:** [windows.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-306)

  Источник: [windows.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-305) · [liquid.h:7937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7937) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3ac2f5c0bd0fdbfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7940 (liquid_dsp: liquid_flattop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7940) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

- [`audio\dsp\liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L32909)

  окно Ханна

  **Форма вызова [`liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L32909):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_hann(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  окно Ханна

  </details>

  **Реализация C:** [windows.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-247)

  Источник: [windows.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-246) · [liquid.h:7919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7919) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66ff91e28b43f5fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7922 (liquid_dsp: liquid_hann)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7922) · [Адаптер LMX: audio.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32843)

- [`audio\dsp\liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27269)

  Окно Кайзера

  **Форма вызова [`liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27269):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kaiser(input__i input__wlen input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно Кайзера [Kaiser:1980]

  </details>

  **Реализация C:** [windows.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-212)

  Источник: [windows.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-208) · [liquid.h:7905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7905) · [Адаптер LMX: audio.lm2:27252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27252)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_28ed69cd01c37fa4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7909 (liquid_dsp: liquid_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7909) · [Адаптер LMX: audio.lm2:27252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27252)

- [`audio\dsp\liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L27277)

  Окно, полученное Кайзером-Бесселем (одна выборка)

  **Форма вызова [`liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L27277):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kbd(input__i input__wlen input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Производное окно Кайзера-Бесселя TODO добавить ссылку

  </details>

  **Реализация C:** [windows.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-128)

  Источник: [windows.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-126) · [liquid.h:7959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7959) · [Адаптер LMX: audio.lm2:27252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27252)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ea969a4b633a897a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7963 (liquid_dsp: liquid_kbd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7963) · [Адаптер LMX: audio.lm2:27252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27252)

- [`audio\dsp\liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26298)

  Производное окно Кайзера-Бесселя (полное окно)

  **Форма вызова [`liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26298):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kbd_window(input__wlen input__beta input__w)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Производное окно Кайзера-Бесселя (function полного окна) TODO добавить ссылку

  </details>

  **Реализация C:** [windows.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-168)

  Источник: [windows.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-166) · [liquid.h:7967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7967) · [Адаптер LMX: audio.lm2:26281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26281)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce3d526a88122cc1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7971 (liquid_dsp: liquid_kbd_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7971) · [Адаптер LMX: audio.lm2:26281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26281)

- [`audio\dsp\liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L32832)

  окно с приподнятым косинусом

  **Форма вызова [`liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L32832):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rcostaper_window(input__i input__wlen input__t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  окно с приподнятым косинусом

  </details>

  **Реализация C:** [windows.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-351)

  Источник: [windows.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-347) · [liquid.h:7951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7951) · [Адаптер LMX: audio.lm2:32822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32822)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9fe5ac896236178b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7955 (liquid_dsp: liquid_rcostaper_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7955) · [Адаптер LMX: audio.lm2:32822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32822)

- [`audio\dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L32839)

  **Форма вызова [`liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L32839):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rcostaper_windowf(input__i input__wlen input__t)
  ```

  **Реализация C:** [windows.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-395)

  Источник: [liquid.h:7983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7983) · [Адаптер LMX: audio.lm2:32822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32822) · [windows.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a73a7a2079c2249d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7983 (liquid_dsp: liquid_rcostaper_windowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7983) · [Адаптер LMX: audio.lm2:32822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32822)

- [`audio\dsp\liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L17973)

  универсальная оконная function заданного type

  **Форма вызова [`liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L17973):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_windowf(input__type input__i input__wlen input__arg)
  ```

  **Реализация C:** [windows.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-104)

  Источник: [windows.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-99) · [liquid.h:7895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7895) · [Адаптер LMX: audio.lm2:17961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17961)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c16c9b23c32b919b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7900 (liquid_dsp: liquid_windowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7900) · [Адаптер LMX: audio.lm2:17961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17961)

- [`audio\dsp\windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33873)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33873):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_copy(input__q)
  ```

  **Реализация C:** [window.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-111)

  Источник: [liquid.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1016) · [Адаптер LMX: audio.lm2:33867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33867) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33867)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_465eb8ef106cadda).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33867)

- [`audio\dsp\windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33297)

  Создайте object оконного buffer фиксированной длины. Выборки могут быть помещены в buffer, в котором хранятся самые последние \(n\) выборок.

  **Форма вызова [`windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33297):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_create(input__n)
  ```

  **Реализация C:** [window.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-45)

  Источник: [liquid.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1000) · [Адаптер LMX: audio.lm2:33290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33290) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33290)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d4c55e1092d3d54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33290)

- [`audio\dsp\windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33883)

  Распечатать object окна на стандартный вывод (с дополнительной информацией)

  **Форма вызова [`windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33883):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_debug_print(input__q)
  ```

  **Реализация C:** [window.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-155)

  Источник: [liquid.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1025) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0f654a821973ae2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877)

- [`audio\dsp\windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33889)

  Уничтожить object окна, освободив всю внутреннюю memory

  **Форма вызова [`windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33889):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_destroy(input__q)
  ```

  **Реализация C:** [window.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-129)

  Источник: [liquid.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1019) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5c9844e148632a8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877)

- [`audio\dsp\windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L28295)

  Индексировать отдельный элемент в buffer по определенному index. При этом извлекается образец \(i^{th}\) в окне, сохраняя выходное значение в _v. Это эквивалентно первому вызову read() и последующей индексации результирующего pointer; однако результат получается гораздо быстрее. Поэтому установка index 0 возвращает самое старое значение в окне.

  **Форма вызова [`windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L28295):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_index(input__q input__i input__v)
  ```

  **Реализация C:** [window.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-203)

  Источник: [liquid.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1042) · [Адаптер LMX: audio.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28283) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28283)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_107158e809a9f75b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28283)

- [`audio\dsp\windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L33895)

  Распечатать object окна на стандартный вывод

  **Форма вызова [`windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L33895):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_print(input__q)
  ```

  **Реализация C:** [window.proto.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-140)

  Источник: [liquid.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1022) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59cb0ce8ea06dd1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877)

- [`audio\dsp\windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L28230)

  Смещает один сэмпл в правую часть окна, выталкивая самый старый (самый левый) сэмпл из конца. В отличие от stack, object окна не имеет эквивалентного method "pop", поскольку значения сохраняются в memory до тех пор, пока не будут перезаписаны.

  **Форма вызова [`windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L28230):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_push(input__q input__v)
  ```

  **Реализация C:** [window.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-219)

  Источник: [liquid.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1056) · [Адаптер LMX: audio.lm2:28220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28220) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e6f3374e4880e8eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28220)

- [`audio\dsp\windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L28262)

  Прочитайте содержимое окна, вернув pointer на выровненный array внутренней memory. Этот method гарантирует линеаризацию элементов. Этот method следует использовать только для чтения; запись значений в buffer имеет неопределенные результаты. Обратите внимание, что возвращаемый pointer действителен только до тех пор, пока с object оконного buffer не будет выполнена другая операция.

  **Форма вызова [`windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L28262):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_read(input__q input__v)
  ```

  **Реализация C:** [window.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-192)

  Источник: [liquid.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1031) · [Адаптер LMX: audio.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28251) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28251)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd69544e334406be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28251)

- [`audio\dsp\windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28278)

  Воссоздать object оконного buffer с новой длиной. Это расширяет размер существующего окна, аналогично realloc() стандартной библиотеки C, до n образцов. Если размер нового окна больше старого, самые новые значения сохраняются в начале buffer, а самые старые значения усекаются. Если размер нового окна меньше старого, самые старые значения обрезаются.

  **Форма вызова [`windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28278):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_recreate(input__q input__n)
  ```

  **Реализация C:** [window.proto.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-77)

  Источник: [liquid.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1005) · [Адаптер LMX: audio.lm2:28267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28267) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe0d37441b360750).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28267)

- [`audio\dsp\windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33901)

  Сбросить object окна (инициализировать нулями)

  **Форма вызова [`windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33901):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_reset(input__q)
  ```

  **Реализация C:** [window.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-179)

  Источник: [liquid.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1028) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb6c9513d35cef7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33877)

- [`audio\dsp\windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L28246)

  Запись array элементов в оконный buffer. По сути, это эквивалентно передаче каждого образца по одному, но выполняется гораздо быстрее.

  **Форма вызова [`windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L28246):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_write(input__q input__v input__n)
  ```

  **Реализация C:** [window.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-240)

  Источник: [liquid.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1065) · [Адаптер LMX: audio.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28235) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28235)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b7e1592a8081c4ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1077 (liquid_dsp: windowcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [Адаптер LMX: audio.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28235)

- [`audio\dsp\windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33922)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33922):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_copy(input__q)
  ```

  **Реализация C:** [window.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-111)

  Источник: [liquid.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1016) · [Адаптер LMX: audio.lm2:33916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33916) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33916)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7307e5747981c38).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33916)

- [`audio\dsp\windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L33308)

  Создайте object оконного buffer фиксированной длины. Выборки могут быть помещены в buffer, в котором хранятся самые последние \(n\) выборок.

  **Форма вызова [`windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L33308):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_create(input__n)
  ```

  **Реализация C:** [window.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-45)

  Источник: [liquid.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1000) · [Адаптер LMX: audio.lm2:33301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33301) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33301)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2c253cdcfb146c30).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33301)

- [`audio\dsp\windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33932)

  Распечатать object окна на стандартный вывод (с дополнительной информацией)

  **Форма вызова [`windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33932):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_debug_print(input__q)
  ```

  **Реализация C:** [window.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-155)

  Источник: [liquid.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1025) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ada47e1d15eec0a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926)

- [`audio\dsp\windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33938)

  Уничтожить object окна, освободив всю внутреннюю memory

  **Форма вызова [`windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33938):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_destroy(input__q)
  ```

  **Реализация C:** [window.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-129)

  Источник: [liquid.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1019) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6390e58f362d99a1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926)

- [`audio\dsp\windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L28375)

  Индексировать отдельный элемент в buffer по определенному index. При этом извлекается образец \(i^{th}\) в окне, сохраняя выходное значение в _v. Это эквивалентно первому вызову read() и последующей индексации результирующего pointer; однако результат получается гораздо быстрее. Поэтому установка index 0 возвращает самое старое значение в окне.

  **Форма вызова [`windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L28375):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_index(input__q input__i input__v)
  ```

  **Реализация C:** [window.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-203)

  Источник: [liquid.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1042) · [Адаптер LMX: audio.lm2:28363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28363) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_493792db2ce4af84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28363)

- [`audio\dsp\windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L33944)

  Распечатать object окна на стандартный вывод

  **Форма вызова [`windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L33944):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_print(input__q)
  ```

  **Реализация C:** [window.proto.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-140)

  Источник: [liquid.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1022) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a55d5aa1f273a090).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926)

- [`audio\dsp\windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L28310)

  Смещает один сэмпл в правую часть окна, выталкивая самый старый (самый левый) сэмпл из конца. В отличие от stack, object окна не имеет эквивалентного method "pop", поскольку значения сохраняются в memory до тех пор, пока не будут перезаписаны.

  **Форма вызова [`windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L28310):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_push(input__q input__v)
  ```

  **Реализация C:** [window.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-219)

  Источник: [liquid.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1056) · [Адаптер LMX: audio.lm2:28300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28300) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28300)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_34b07a4ff4ddc440).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28300)

- [`audio\dsp\windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L28342)

  Прочитайте содержимое окна, вернув pointer на выровненный array внутренней memory. Этот method гарантирует линеаризацию элементов. Этот method следует использовать только для чтения; запись значений в buffer имеет неопределенные результаты. Обратите внимание, что возвращаемый pointer действителен только до тех пор, пока с object оконного buffer не будет выполнена другая операция.

  **Форма вызова [`windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L28342):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_read(input__q input__v)
  ```

  **Реализация C:** [window.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-192)

  Источник: [liquid.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1031) · [Адаптер LMX: audio.lm2:28331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28331) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28331)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_132c602f7695bac3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28331)

- [`audio\dsp\windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28358)

  Воссоздать object оконного buffer с новой длиной. Это расширяет размер существующего окна, аналогично realloc() стандартной библиотеки C, до n образцов. Если размер нового окна больше старого, самые новые значения сохраняются в начале buffer, а самые старые значения усекаются. Если размер нового окна меньше старого, самые старые значения обрезаются.

  **Форма вызова [`windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28358):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_recreate(input__q input__n)
  ```

  **Реализация C:** [window.proto.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-77)

  Источник: [liquid.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1005) · [Адаптер LMX: audio.lm2:28347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28347) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28347)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aeac64505bcaefac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28347)

- [`audio\dsp\windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33950)

  Сбросить object окна (инициализировать нулями)

  **Форма вызова [`windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33950):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_reset(input__q)
  ```

  **Реализация C:** [window.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-179)

  Источник: [liquid.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1028) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94b8a8c999e12f17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:33926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33926)

- [`audio\dsp\windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L28326)

  Запись array элементов в оконный buffer. По сути, это эквивалентно передаче каждого образца по одному, но выполняется гораздо быстрее.

  **Форма вызова [`windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L28326):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_write(input__q input__v input__n)
  ```

  **Реализация C:** [window.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-240)

  Источник: [liquid.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1065) · [Адаптер LMX: audio.lm2:28315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28315) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28315)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8898e9e6d7be45d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1076 (liquid_dsp: windowf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [Адаптер LMX: audio.lm2:28315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28315)

<a id="purpose-quantization"></a>
## Квантование и преобразование отсчётов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ctype`, `_num_bits` | Вид compander и число битов одного квантованного отсчёта. |
| `_x`, `_s` | В `execute_adc` `_x` — входной отсчёт, `_s` — выходной код; в `execute_dac` направление обратное. |
| `_data`, `_audio`, `_audio_sample`, `_bit` | Данные/аудиоотсчёт или бит для указанного преобразования квантованного сигнала. |

- [`audio\dsp\cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L26082)

  Создайте object cvsd для кодирования/декодирования аудиосигнала.

  **Форма вызова [`cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L26082):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_create(input__num_bits input__zeta input__alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте object cvsd для кодирования/декодирования аудиосигнала.

  Примечание: _alpha должен находиться в [0,1]

  создать object cvsd
  примечание: _alpha должен находиться в [0,1]

  </details>

  **Реализация C:** [cvsd.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-59)

  Источник: [cvsd.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-54) · [liquid.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-846) · [Адаптер LMX: audio.lm2:26072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26072)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b44d065e87b4a16e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:851 (liquid_dsp: cvsd_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-851) · [Адаптер LMX: audio.lm2:26072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26072)

- [`audio\dsp\cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L12086)

  Декодируйте одну выборку из входного bit, возвращая значение выходной выборки.

  **Форма вызова [`cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L12086):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_decode(input__q input__bit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  декодировать одиночный образец

  </details>

  **Реализация C:** [cvsd.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-164)

  Источник: [cvsd.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-163) · [liquid.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-864) · [Адаптер LMX: audio.lm2:12078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12078)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a785fd842ae5a578).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:865 (liquid_dsp: cvsd_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-865) · [Адаптер LMX: audio.lm2:12078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12078)

- [`audio\dsp\cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L12101)

  Декодируйте восемь образцов одновременно

  **Форма вызова [`cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L12101):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_decode8(input__q input__data input__audio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  декодировать образцы 8

  </details>

  **Реализация C:** [cvsd.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-218)

  Источник: [cvsd.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-217) · [liquid.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-875) · [Адаптер LMX: audio.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12091)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_64b630ffb16e784b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:879 (liquid_dsp: cvsd_decode8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-879) · [Адаптер LMX: audio.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12091)

- [`audio\dsp\cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6217)

  Уничтожить object cvsd, освободив всю внутреннюю memory.

  **Форма вызова [`cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6217):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object cvsd

  </details>

  **Реализация C:** [cvsd.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-99)

  Источник: [cvsd.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-98) · [liquid.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-855) · [Адаптер LMX: audio.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b0c728c7b968a08).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:856 (liquid_dsp: cvsd_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-856) · [Адаптер LMX: audio.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6211)

- [`audio\dsp\cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L12058)

  Кодируйте один образец, возвращая один bit для кодирования.

  **Форма вызова [`cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L12058):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_encode(input__q input__audio_sample)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  кодировать один образец

  </details>

  **Реализация C:** [cvsd.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-124)

  Источник: [cvsd.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-123) · [liquid.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-861) · [Адаптер LMX: audio.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12050)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aff1a61fdb8195de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:862 (liquid_dsp: cvsd_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-862) · [Адаптер LMX: audio.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12050)

- [`audio\dsp\cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L12073)

  Кодируйте восемь выборок одновременно

  **Форма вызова [`cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L12073):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_encode8(input__q input__audio input__data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  кодировать образцы 8

  </details>

  **Реализация C:** [cvsd.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-201)

  Источник: [cvsd.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-200) · [liquid.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-867) · [Адаптер LMX: audio.lm2:12063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12063)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae2e097d106efa5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:871 (liquid_dsp: cvsd_encode8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-871) · [Адаптер LMX: audio.lm2:12063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12063)

- [`audio\dsp\cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L6223)

  Распечатать parameter object cvsd на стандартный вывод

  **Форма вызова [`cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L6223):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_print(input__q)
  ```

  <a id="worked-capi_5138e99ac123546b"></a>
  **Пример на LMX · `cvsd_print`**

  Сверим ответ `cvsd_print` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\cvsd_print(_q)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать parameter object CVSD

  </details>

  **Реализация C:** [cvsd.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-113)

  Источник: [cvsd.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-112) · [liquid.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-858) · [Адаптер LMX: audio.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5138e99ac123546b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:859 (liquid_dsp: cvsd_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-859) · [Адаптер LMX: audio.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6211)

- [`audio\dsp\quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L15345)

  float compress_alaw(float _x, float _a); float expand_alaw(float _x, float _a);

  **Форма вызова [`quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L15345):**

  ```lm2
  audio\dsp\liquid_dsp\quantize_adc(input__x input__num_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  встроенный квантователь: сигнал 'analog' в [-1, 1]

  Inline квантователь: сигнал 'analog' в [-1, 1]]

  </details>

  **Реализация C:** [quantizer.inline.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=ru#line-38)

  Источник: [quantizer.inline.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=ru#line-36) · [liquid.h:10411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10411) · [Адаптер LMX: audio.lm2:15337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_792b1eb71ed21003).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10415 (liquid_dsp: quantize_adc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10415) · [Адаптер LMX: audio.lm2:15337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15337)

- [`audio\dsp\quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L33558)

  **Форма вызова [`quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L33558):**

  ```lm2
  audio\dsp\liquid_dsp\quantize_dac(input__s input__num_bits)
  ```

  **Реализация C:** [quantizer.inline.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=ru#line-68)

  Источник: [liquid.h:10416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10416) · [Адаптер LMX: audio.lm2:33551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_78a28ca27cfd2593).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10416 (liquid_dsp: quantize_dac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10416) · [Адаптер LMX: audio.lm2:33551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33551)

- [`audio\dsp\quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L17605)

  Создайте object квантователя с учетом type компандера, входного диапазона и количества bit для представления вывода.

  **Форма вызова [`quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L17605):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_create(input__ctype input__range input__num_bits)
  ```

  **Реализация C:** [quantizer.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-40)

  Источник: [liquid.h:10438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10438) · [Адаптер LMX: audio.lm2:17595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17595) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:17595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17595)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2bb665c353985e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10473 (liquid_dsp: quantizercf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:17595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17595)

- [`audio\dsp\quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30426)

  Уничтожить object, освободив всю внутренне выделенную memory.

  **Форма вызова [`quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30426):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_destroy(input__q)
  ```

  **Реализация C:** [quantizer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-59)

  Источник: [liquid.h:10447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10447) · [Адаптер LMX: audio.lm2:30420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30420) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:30420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad196a9c5e68be53).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10473 (liquid_dsp: quantizercf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:30420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30420)

- [`audio\dsp\quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19580)

  Выполнить квантователь как аналого-цифровой преобразователь, принимающий входную выборку и возвращающий оцифрованные выходные bit.

  **Форма вызова [`quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19580):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_execute_adc(input__q input__x input__s)
  ```

  **Реализация C:** [quantizer.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-82)

  Источник: [liquid.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10454) · [Адаптер LMX: audio.lm2:19570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19570) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:19570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19570)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d8e4c27b4efff8e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10473 (liquid_dsp: quantizercf_execute_adc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:19570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19570)

- [`audio\dsp\quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19596)

  Выполнить квантователь как цифро-аналоговый преобразователь, принимающий входные bit и возвращающий представление исходной входной выборки.

  **Форма вызова [`quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19596):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_execute_dac(input__q input__s input__x)
  ```

  **Реализация C:** [quantizer.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-93)

  Источник: [liquid.h:10463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10463) · [Адаптер LMX: audio.lm2:19585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19585) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:19585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19585)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40b04d00627a0058).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10473 (liquid_dsp: quantizercf_execute_dac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:19585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19585)

- [`audio\dsp\quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L30432)

  Вывод свойств object в стандартный вывод, включая type компандера и количество bit на выборку.

  **Форма вызова [`quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L30432):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_print(input__q)
  ```

  **Реализация C:** [quantizer.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-66)

  Источник: [liquid.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10450) · [Адаптер LMX: audio.lm2:30420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30420) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:30420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cf6c0486f243a75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10473 (liquid_dsp: quantizercf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [Адаптер LMX: audio.lm2:30420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30420)

- [`audio\dsp\quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L17619)

  Создайте object квантователя с учетом type компандера, входного диапазона и количества bit для представления вывода.

  **Форма вызова [`quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L17619):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_create(input__ctype input__range input__num_bits)
  ```

  **Реализация C:** [quantizer.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-40)

  Источник: [liquid.h:10438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10438) · [Адаптер LMX: audio.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17609) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17609)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7c180848f4fb88d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10472 (liquid_dsp: quantizerf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17609)

- [`audio\dsp\quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30453)

  Уничтожить object, освободив всю внутренне выделенную memory.

  **Форма вызова [`quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30453):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_destroy(input__q)
  ```

  **Реализация C:** [quantizer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-59)

  Источник: [liquid.h:10447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10447) · [Адаптер LMX: audio.lm2:30447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30447) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:30447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30447)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dab0ec4179bf2509).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10472 (liquid_dsp: quantizerf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:30447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30447)

- [`audio\dsp\quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19611)

  Выполнить квантователь как аналого-цифровой преобразователь, принимающий входную выборку и возвращающий оцифрованные выходные bit.

  **Форма вызова [`quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19611):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_execute_adc(input__q input__x input__s)
  ```

  **Реализация C:** [quantizer.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-82)

  Источник: [liquid.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10454) · [Адаптер LMX: audio.lm2:19601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19601) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:19601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19601)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ca7d321d948976e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10472 (liquid_dsp: quantizerf_execute_adc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:19601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19601)

- [`audio\dsp\quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19627)

  Выполнить квантователь как цифро-аналоговый преобразователь, принимающий входные bit и возвращающий представление исходной входной выборки.

  **Форма вызова [`quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19627):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_execute_dac(input__q input__s input__x)
  ```

  **Реализация C:** [quantizer.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-93)

  Источник: [liquid.h:10463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10463) · [Адаптер LMX: audio.lm2:19616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19616) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:19616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19616)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9df16c71d21087d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10472 (liquid_dsp: quantizerf_execute_dac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:19616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19616)

- [`audio\dsp\quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L30459)

  Вывод свойств object в стандартный вывод, включая type компандера и количество bit на выборку.

  **Форма вызова [`quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L30459):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_print(input__q)
  ```

  **Реализация C:** [quantizer.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-66)

  Источник: [liquid.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10450) · [Адаптер LMX: audio.lm2:30447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30447) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:30447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30447)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa0bcb9aaef519e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10472 (liquid_dsp: quantizerf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [Адаптер LMX: audio.lm2:30447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30447)

<a id="purpose-utilities"></a>
## Параметры, память и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_str`, `_type`, `_impl` | Текстовое имя для выбора типа или реализации операции. |
| `_size`, `_alignment`, `_p` | Размер выделяемой памяти в байтах, выравнивание и освобождаемый указатель. |
| `_code`, `_file`, `_line`, `_format`, `varargs` | Код диагностики, исходная позиция и формат сообщения с аргументами. |

- [`audio\dsp\liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L31322)

  переносимое выровненное распределение memory

  **Форма вызова [`liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L31322):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_aligned_alloc(input__alignment input__size)
  ```

  **Реализация C:** [memory.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-43)

  Источник: [memory.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-40) · [liquid.h:10740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10740) · [Адаптер LMX: audio.lm2:31314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31314)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29fd1e2eec982197).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10743 (liquid_dsp: liquid_aligned_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10743) · [Адаптер LMX: audio.lm2:31314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31314)

- [`audio\dsp\liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L30470)

  портативный выровненный бесплатно

  **Форма вызова [`liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L30470):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_aligned_free(input__p)
  ```

  **Реализация C:** [memory.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-56)

  Источник: [memory.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-55) · [liquid.h:10745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10745) · [Адаптер LMX: audio.lm2:30464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30464)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04aa5d8e0cf8611b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10746 (liquid_dsp: liquid_aligned_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10746) · [Адаптер LMX: audio.lm2:30464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30464)

- [`audio\dsp\liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L29328)

  распечатать информацию о сборке

  **Форма вызова [`liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L29328):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_build_info_print()
  ```

  **Реализация C:** [libliquid.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=ru#line-99)

  Источник: [liquid.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-181) · [Адаптер LMX: audio.lm2:29322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29322) · [liquid.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-182) · [Адаптер LMX: audio.lm2:29322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29322)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f548c4c9e6f2b416).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:182 (liquid_dsp: liquid_build_info_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-182) · [Адаптер LMX: audio.lm2:29322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29322)

- [`audio\dsp\liquid_error_config_fl`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8936449879d684b)

  сообщить об ошибке специально для недопустимой конфигурации object

  **Форма вызова `liquid_error_config_fl`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=ru#line-68)

  Источник: [liquid.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-229) · [Описание LMX: acoustic_liquid_dsp.lmx:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1630) · [liquid.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-230) · [Описание LMX: acoustic_liquid_dsp.lmx:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1630)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8936449879d684b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:230 (liquid_dsp: liquid_error_config_fl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-230) · [Описание LMX: acoustic_liquid_dsp.lmx:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1630)

- [`audio\dsp\liquid_error_fl`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffe894e6a5086b0d)

  сообщить об ошибке

  **Форма вызова `liquid_error_fl`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=ru#line-41)

  Источник: [liquid.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-226) · [Описание LMX: acoustic_liquid_dsp.lmx:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1631) · [liquid.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-227) · [Описание LMX: acoustic_liquid_dsp.lmx:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ffe894e6a5086b0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:227 (liquid_dsp: liquid_error_fl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-227) · [Описание LMX: acoustic_liquid_dsp.lmx:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1631)

- [`audio\dsp\liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L10522)

  получить string ошибки по заданному коду

  **Форма вызова [`liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L10522):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_error_info(input__code)
  ```

  **Реализация C:** [error.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=ru#line-111)

  Источник: [error.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=ru#line-110) · [liquid.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-304) · [Адаптер LMX: audio.lm2:10516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10516)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5176a04e68d7e141).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:304 (liquid_dsp: liquid_error_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-304) · [Адаптер LMX: audio.lm2:10516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10516)

- [`audio\dsp\liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L10491)

  проверьте, какие расширения инструкций поддерживаются в этой системе

  **Форма вызова [`liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L10491):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_get_cpuinfo(input__cpu)
  ```

  **Реализация C:** [runtime.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-173)

  Источник: [runtime.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-172) · [liquid.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-126) · [Адаптер LMX: audio.lm2:10485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10485)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e6fd8e4f83909686).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:127 (liquid_dsp: liquid_get_cpuinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-127) · [Адаптер LMX: audio.lm2:10485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10485)

- [`audio\dsp\liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L5942)

  возвращает crc_scheme на основе входной string

  **Форма вызова [`liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L5942):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2crc(input__str)
  ```

  **Реализация C:** [crc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-82)

  Источник: [liquid.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1714) · [Адаптер LMX: audio.lm2:5936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5936) · [liquid.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1715) · [Адаптер LMX: audio.lm2:5936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5936)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06f6879c86d27293).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1715 (liquid_dsp: liquid_getopt_str2crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1715) · [Адаптер LMX: audio.lm2:5936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5936)

- [`audio\dsp\liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L5952)

  возвращает fec_scheme на основе входной string

  **Форма вызова [`liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L5952):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2fec(input__str)
  ```

  **Реализация C:** [fec.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-96)

  Источник: [liquid.h:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1805) · [Адаптер LMX: audio.lm2:5946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5946) · [liquid.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1806) · [Адаптер LMX: audio.lm2:5946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5946)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_374a0fbe4225cd5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1806 (liquid_dsp: liquid_getopt_str2fec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1806) · [Адаптер LMX: audio.lm2:5946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5946)

- [`audio\dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L5962)

  возвращает type фильтра на основе входной string

  **Форма вызова [`liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L5962):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2firfilt(input__str)
  ```

  **Реализация C:** [firdes.c:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-719)

  Источник: [firdes.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-718) · [liquid.h:2624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2624) · [Адаптер LMX: audio.lm2:5956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5956)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93ff9a21a6c7f69b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр с конечной импульсной характеристикой](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D1%81_%D0%BA%D0%BE%D0%BD%D0%B5%D1%87%D0%BD%D0%BE%D0%B9_%D0%B8%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE%D0%B9_%D1%85%D0%B0%D1%80%D0%B0%D0%BA%D1%82%D0%B5%D1%80%D0%B8%D1%81%D1%82%D0%B8%D0%BA%D0%BE%D0%B9) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:2625 (liquid_dsp: liquid_getopt_str2firfilt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2625) · [Адаптер LMX: audio.lm2:5956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5956)

- [`audio\dsp\liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L5982)

  возвращает modulation_scheme на основе входной string

  **Форма вызова [`liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L5982):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2mod(input__str)
  ```

  **Реализация C:** [modem_utilities.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-109)

  Источник: [liquid.h:8804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8804) · [Адаптер LMX: audio.lm2:5976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5976) · [liquid.h:8805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8805) · [Адаптер LMX: audio.lm2:5976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5976)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e0ffe68b567a356).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8805 (liquid_dsp: liquid_getopt_str2mod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8805) · [Адаптер LMX: audio.lm2:5976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5976)

- [`audio\dsp\liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L5972)

  возвращает type окна на основе входной string

  **Форма вызова [`liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L5972):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2window(input__str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает modulation_scheme на основе входной string

  </details>

  **Реализация C:** [windows.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-85)

  Источник: [windows.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-84) · [liquid.h:7892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7892) · [Адаптер LMX: audio.lm2:5966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab01adc107849e19).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7893 (liquid_dsp: liquid_getopt_str2window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7893) · [Адаптер LMX: audio.lm2:5966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5966)

- [`audio\dsp\liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L5932)

  определить, присутствуют ли все запрошенные ключевые слова в существующих ключевых словах, возвращает true, если каждое непустое ключевое слово в _requested также появляется в _existing как точное совпадение token, разделенного запятыми; пустой _requested считается подмножеством любого _existing (возвращает true)

  **Форма вызова [`liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L5932):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_keywords_subset(input__existing input__requested)
  ```

  **Реализация C:** [utility.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-81)

  Источник: [utility.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-75) · [liquid.h:11008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11008) · [Адаптер LMX: audio.lm2:5922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5922)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_144760aa3d4c9f93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11014 (liquid_dsp: liquid_keywords_subset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11014) · [Адаптер LMX: audio.lm2:5922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5922)

- [`audio\dsp\liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L29274)

  **Форма вызова [`liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L29274):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_libversion()
  ```

  <a id="worked-capi_9fc631ae4c8fdf35"></a>
  **Пример на LMX · `liquid_libversion`**

  Сохраним адрес, возвращённый `liquid_libversion`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := audio\dsp\liquid_dsp\liquid_libversion()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [libliquid.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=ru#line-37)

  Источник: [liquid.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-86) · [Адаптер LMX: audio.lm2:29269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29269)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9fc631ae4c8fdf35).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:86 (liquid_dsp: liquid_libversion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-86) · [Адаптер LMX: audio.lm2:29269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29269)

- [`audio\dsp\liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L29341)

  **Форма вызова [`liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L29341):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_libversion_number()
  ```

  **Реализация C:** [libliquid.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=ru#line-42)

  Источник: [liquid.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-87) · [Адаптер LMX: audio.lm2:29322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29322)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_39a0f53f6dcd0327).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:87 (liquid_dsp: liquid_libversion_number)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-87) · [Адаптер LMX: audio.lm2:29322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29322)

- [`audio\dsp\liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L19720)

  MODULE : утилита

  **Форма вызова [`liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L19720):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_malloc_copy(input__orig input__num input__size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выделить memory и скопировать из исходного места

  выделить memory и скопировать из исходного места

  </details>

  **Реализация C:** [memory.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-31)

  Источник: [memory.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-27) · [liquid.h:10730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10730) · [Адаптер LMX: audio.lm2:19710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19710)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_920efc106c646f53).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10738 (liquid_dsp: liquid_malloc_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10738) · [Адаптер LMX: audio.lm2:19710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19710)

- [`audio\dsp\liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L33647)

  Вывести string bit на стандартный вывод

  **Форма вызова [`liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L33647):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_print_bitstring(input__x input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вывести string bit на стандартный вывод

  </details>

  **Реализация C:** [byte_utilities.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-151)

  Источник: [byte_utilities.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-150) · [liquid.h:10981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10981) · [Адаптер LMX: audio.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33639)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d8fc3344c86ae3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10982 (liquid_dsp: liquid_print_bitstring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10982) · [Адаптер LMX: audio.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33639)

- [`audio\dsp\liquid_print_crc_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97f9520b3698b835)

  Распечатать компактный список существующих и доступных схем CRC.

  **Форма вызова `liquid_print_crc_schemes`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [crc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-59)

  Источник: [liquid.h:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1711) · [Описание LMX: acoustic_liquid_dsp.lmx:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1742) · [liquid.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1712) · [Описание LMX: acoustic_liquid_dsp.lmx:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1742)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97f9520b3698b835).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1712 (liquid_dsp: liquid_print_crc_schemes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1712) · [Описание LMX: acoustic_liquid_dsp.lmx:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1742)

- [`audio\dsp\liquid_print_fec_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b43fe4f35a5fc51d)

  Распечатать компактный список существующих и доступных схем FEC.

  **Форма вызова `liquid_print_fec_schemes`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [fec.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-68)

  Источник: [liquid.h:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1802) · [Описание LMX: acoustic_liquid_dsp.lmx:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1743) · [liquid.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1803) · [Описание LMX: acoustic_liquid_dsp.lmx:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1743)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b43fe4f35a5fc51d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1803 (liquid_dsp: liquid_print_fec_schemes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1803) · [Описание LMX: acoustic_liquid_dsp.lmx:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1743)

- [`audio\dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9fbf0659f08df5b)

  Распечатать компактный список существующих и доступных схем модуляции.

  **Форма вызова `liquid_print_modulation_schemes`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [modem_utilities.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-122)

  Источник: [liquid.h:8801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8801) · [Описание LMX: acoustic_liquid_dsp.lmx:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1744) · [liquid.h:8802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8802) · [Описание LMX: acoustic_liquid_dsp.lmx:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9fbf0659f08df5b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8802 (liquid_dsp: liquid_print_modulation_schemes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8802) · [Описание LMX: acoustic_liquid_dsp.lmx:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1744)

- [`audio\dsp\liquid_print_windows`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03b36de7089a5633)

  Распечатать компактный список существующих и доступных оконных function.

  **Форма вызова `liquid_print_windows`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [windows.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-61)

  Источник: [liquid.h:7889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7889) · [Описание LMX: acoustic_liquid_dsp.lmx:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1745) · [liquid.h:7890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7890) · [Описание LMX: acoustic_liquid_dsp.lmx:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03b36de7089a5633).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Окно (весовая функция)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B2%D0%B5%D1%81%D0%BE%D0%B2%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F%29) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7890 (liquid_dsp: liquid_print_windows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7890) · [Описание LMX: acoustic_liquid_dsp.lmx:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1745)

- [`audio\dsp\liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L30628)

  определить лучший режим аппаратного ускорения во время выполнения до NULL для общей версии времени сборки. Например, CPU может поддерживать AVX2, но алгоритм может не иметь реализации для AVX2, и в этом случае liquid_runtime_detect() вернет следующий лучший вариант.

  **Форма вызова [`liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L30628):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_runtime_detect(input__impl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определить лучший режим аппаратного ускорения во время выполнения

  </details>

  **Реализация C:** [runtime.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-221)

  Источник: [runtime.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-220) · [liquid.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-217) · [Адаптер LMX: audio.lm2:30618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30618)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0e9746d1f39795c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:223 (liquid_dsp: liquid_runtime_detect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-223) · [Адаптер LMX: audio.lm2:30618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30618)

- [`audio\dsp\liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L10765)

  проверьте, какие расширения инструкций поддерживаются в этой системе

  **Форма вызова [`liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L10765):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_runtime_supported(input__q)
  ```

  **Реализация C:** [runtime.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-209)

  Источник: [runtime.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-208) · [liquid.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-141) · [Адаптер LMX: audio.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10759)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e358a2814e932dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:142 (liquid_dsp: liquid_runtime_supported)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-142) · [Адаптер LMX: audio.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10759)

- [`audio\dsp\liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L29350)

  компактный: создать и запустить таймер

  **Форма вызова [`liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L29350):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_tic()
  ```

  **Реализация C:** [timer.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-118)

  Источник: [liquid.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-615) · [Адаптер LMX: audio.lm2:29344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29344) · [liquid.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-616) · [Адаптер LMX: audio.lm2:29344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29344)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fb045e148ee9af88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:616 (liquid_dsp: liquid_tic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-616) · [Адаптер LMX: audio.lm2:29344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29344)

- [`audio\dsp\liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L10413)

  создать и запустить таймер

  **Форма вызова [`liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L10413):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_create(input__type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object liquid_timer

  </details>

  **Реализация C:** [timer.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-45)

  Источник: [timer.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-44) · [liquid.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-602) · [Адаптер LMX: audio.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ac6bae01b813280).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:603 (liquid_dsp: liquid_timer_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-603) · [Адаптер LMX: audio.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10406)

- [`audio\dsp\liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10802)

  уничтожить таймер

  **Форма вызова [`liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10802):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object liquid_timer

  </details>

  **Реализация C:** [timer.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-68)

  Источник: [timer.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-67) · [liquid.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-605) · [Адаптер LMX: audio.lm2:10796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10796)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b14c62558156b08).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:606 (liquid_dsp: liquid_timer_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-606) · [Адаптер LMX: audio.lm2:10796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10796)

- [`audio\dsp\liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L10808)

  сброс таймера

  **Форма вызова [`liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L10808):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_tic(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object liquid_timer

  </details>

  **Реализация C:** [timer.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-75)

  Источник: [timer.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-74) · [liquid.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-608) · [Адаптер LMX: audio.lm2:10796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10796)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_efa312288cbc95f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:609 (liquid_dsp: liquid_timer_tic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-609) · [Адаптер LMX: audio.lm2:10796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10796)

- [`audio\dsp\liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L10786)

  получить время выполнения в секундах с момента последнего тика

  **Форма вызова [`liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L10786):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_toc(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить время, прошедшее с момента 'tic' в секундах

  </details>

  **Реализация C:** [timer.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-89)

  Источник: [timer.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-88) · [liquid.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-611) · [Адаптер LMX: audio.lm2:10780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10780)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9ba38850d22c294).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:612 (liquid_dsp: liquid_timer_toc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-612) · [Адаптер LMX: audio.lm2:10780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10780)

- [`audio\dsp\liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L10792)

  компактный: уничтожить таймер и получить время выполнения за секунды

  **Форма вызова [`liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L10792):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_toc(input__q)
  ```

  **Реализация C:** [timer.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-124)

  Источник: [timer.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-123) · [liquid.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-618) · [Адаптер LMX: audio.lm2:10780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10780)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1c6b3882aa7736e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:619 (liquid_dsp: liquid_toc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-619) · [Адаптер LMX: audio.lm2:10780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10780)

<a id="example-capi_39a0f53f6dcd0327"></a>
### Пример на LMX · `liquid_libversion_number`

Версия liquid-dsp состоит из трёх чисел. В записи `0x010803` каждому из них отведён байт.

```lm2
LiquidMajorVersion:
    return: int
    run:
        int: version := audio\dsp\liquid_dsp\liquid_libversion_number()
        return: version >> 16
```

Сдвиг на 16 разрядов оставляет старший номер 1. Так можно сравнивать выпуски 1.x, независимо от двух младших номеров.

[`liquid_libversion_number`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_39a0f53f6dcd0327) · [Исходные данные](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2#L41) · [Проверка вызова](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2#L53)

**Практические примеры**

- [Сглаживание тремя коэффициентами](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#scenario-more_science_three_tap_smoothing)
