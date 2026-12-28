# Обработка сигналов

Обработка сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

Потоковая обработка работает с последовательностью отсчётов. Объект фильтра, синхронизатора или генератора хранит состояние между вызовами; подготовка, обработка блоков, сброс и освобождение образуют его обычный цикл работы.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio.dsp\autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L31239)

  Создайте object автокоррелятора с определенной длиной окна и задержкой.

  **Форма вызова [`autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L31239):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_create(input__window_size input__delay)
  ```

  **Реализация C:** [autocorr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-56)

  Источник: [liquid.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3226) · [LMX adapter: audio.lm2:31232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31232) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:31232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31232)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d55af417e4557818).

  <a id="reading-method-capi_d55af417e4557818"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5316)

  Уничтожить object автокоррелятора, освободив внутреннюю memory

  **Форма вызова [`autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5316):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_destroy(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-81)

  Источник: [liquid.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3233) · [LMX adapter: audio.lm2:5310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5310) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:5310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5310)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b120c337118e6120).

  <a id="reading-method-capi_b120c337118e6120"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10178)

  Вычислите одиночный выходной сигнал автокорреляции

  **Форма вызова [`autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10178):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_execute(input__q input__rxx)
  ```

  **Реализация C:** [autocorr.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-149)

  Источник: [liquid.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3256) · [LMX adapter: audio.lm2:10170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10170) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:10170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10170)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6524f7186e3b7eef).

  <a id="reading-method-capi_6524f7186e3b7eef"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10210)

  Вычислить автокорреляцию на блоке выборок; входной и выходной array могут иметь один и тот же pointer

  **Форма вызова [`autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10210):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_execute_block(input__q input__x input__n input__rxx)
  ```

  **Реализация C:** [autocorr.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-170)

  Источник: [liquid.h:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3262) · [LMX adapter: audio.lm2:10198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10198) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:10198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10198)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_234b03e7d24bdb49).

  <a id="reading-method-capi_234b03e7d24bdb49"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5306)

  вернуть сумму квадратов буферизованных выборок

  **Форма вызова [`autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5306):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_get_energy(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-187)

  Источник: [liquid.h:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3273) · [LMX adapter: audio.lm2:5300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5300) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:5300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5300)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7067d3fce0a8a074).

  <a id="reading-method-capi_7067d3fce0a8a074"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5322)

  Вывести parameter автокоррелятора на стандартный вывод

  **Форма вызова [`autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5322):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_print(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-112)

  Источник: [liquid.h:3239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3239) · [LMX adapter: audio.lm2:5310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5310) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:5310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5310)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c23cf02aca7f329d).

  <a id="reading-method-capi_c23cf02aca7f329d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L10165)

  Вставьте образец в object автокоррелятора

  **Форма вызова [`autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L10165):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_push(input__q input__x)
  ```

  **Реализация C:** [autocorr.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-119)

  Источник: [liquid.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3242) · [LMX adapter: audio.lm2:10157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10157) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:10157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10157)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eed4bfcc20f5648b).

  <a id="reading-method-capi_eed4bfcc20f5648b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5328)

  Сбросить внутренние параметры object автокоррелятора

  **Форма вызова [`autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5328):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_reset(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-96)

  Источник: [liquid.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3236) · [LMX adapter: audio.lm2:5310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5310) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:5310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5310)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e5c39def9669700).

  <a id="reading-method-capi_4e5c39def9669700"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L10193)

  Записать блок выборок в object автокоррелятора

  **Форма вызова [`autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L10193):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_cccf_write(input__q input__x input__n)
  ```

  **Реализация C:** [autocorr.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-138)

  Источник: [liquid.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3248) · [LMX adapter: audio.lm2:10183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10183) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3276) · [LMX adapter: audio.lm2:10183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10183)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_27b8b85d9de0d87c).

  <a id="reading-method-capi_27b8b85d9de0d87c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L31250)

  Создайте object автокоррелятора с определенной длиной окна и задержкой.

  **Форма вызова [`autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L31250):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_create(input__window_size input__delay)
  ```

  **Реализация C:** [autocorr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-56)

  Источник: [liquid.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3226) · [LMX adapter: audio.lm2:31243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31243) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:31243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31243)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_00b0cd878bb9aab1).

  <a id="reading-method-capi_00b0cd878bb9aab1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5349)

  Уничтожить object автокоррелятора, освободив внутреннюю memory

  **Форма вызова [`autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5349):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_destroy(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-81)

  Источник: [liquid.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3233) · [LMX adapter: audio.lm2:5343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5343) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:5343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5343)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eed3c43798e7a742).

  <a id="reading-method-capi_eed3c43798e7a742"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10236)

  Вычислите одиночный выходной сигнал автокорреляции

  **Форма вызова [`autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10236):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_execute(input__q input__rxx)
  ```

  **Реализация C:** [autocorr.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-149)

  Источник: [liquid.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3256) · [LMX adapter: audio.lm2:10228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10228) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:10228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33eaee734354cb88).

  <a id="reading-method-capi_33eaee734354cb88"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10268)

  Вычислить автокорреляцию на блоке выборок; входной и выходной array могут иметь один и тот же pointer

  **Форма вызова [`autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10268):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_execute_block(input__q input__x input__n input__rxx)
  ```

  **Реализация C:** [autocorr.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-170)

  Источник: [liquid.h:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3262) · [LMX adapter: audio.lm2:10256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10256) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:10256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10256)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b72bf5697079140).

  <a id="reading-method-capi_0b72bf5697079140"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5339)

  вернуть сумму квадратов буферизованных выборок

  **Форма вызова [`autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5339):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_get_energy(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-187)

  Источник: [liquid.h:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3273) · [LMX adapter: audio.lm2:5333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5333) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:5333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3bc5fc55847bba6e).

  <a id="reading-method-capi_3bc5fc55847bba6e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5355)

  Вывести parameter автокоррелятора на стандартный вывод

  **Форма вызова [`autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5355):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_print(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-112)

  Источник: [liquid.h:3239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3239) · [LMX adapter: audio.lm2:5343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5343) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:5343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5343)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e44e108269145a5).

  <a id="reading-method-capi_6e44e108269145a5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L10223)

  Вставьте образец в object автокоррелятора

  **Форма вызова [`autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L10223):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [autocorr.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-119)

  Источник: [liquid.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3242) · [LMX adapter: audio.lm2:10215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10215) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:10215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10215)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3a5b9737394cfe9d).

  <a id="reading-method-capi_3a5b9737394cfe9d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5361)

  Сбросить внутренние параметры object автокоррелятора

  **Форма вызова [`autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5361):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_reset(input__q)
  ```

  **Реализация C:** [autocorr.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-96)

  Источник: [liquid.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3236) · [LMX adapter: audio.lm2:5343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5343) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:5343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5343)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9df71cbca23bbdac).

  <a id="reading-method-capi_9df71cbca23bbdac"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L10251)

  Записать блок выборок в object автокоррелятора

  **Форма вызова [`autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L10251):**

  ```lm2
  audio.dsp\liquid_dsp\autocorr_rrrf_write(input__q input__x input__n)
  ```

  **Реализация C:** [autocorr.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=ru#line-138)

  Источник: [liquid.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3248) · [LMX adapter: audio.lm2:10241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10241) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3281) · [LMX adapter: audio.lm2:10241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10241)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83ac4a5f7a8d6fc4).

  <a id="reading-method-capi_83ac4a5f7a8d6fc4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L5527)

  накапливать 1 в двоичной последовательности

  **Форма вызова [`bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L5527):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_accumulate(input__bs)
  ```

  **Реализация C:** [bsequence.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-257)

  Источник: [bsequence.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-256) · [liquid.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10609) · [LMX adapter: audio.lm2:5520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5520)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1c554187fecd9f2).

  <a id="reading-method-capi_e1c554187fecd9f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L5460)

  вычислить двоичное сложение двух битовых последовательностей

  **Форма вызова [`bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L5460):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_add(input__bs1 input__bs2 input__bs3)
  ```

  **Реализация C:** [bsequence.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-213)

  Источник: [bsequence.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-212) · [liquid.h:10603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10603) · [LMX adapter: audio.lm2:5449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5449)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c4cfb909ca1d41ea).

  <a id="reading-method-capi_c4cfb909ca1d41ea"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L5495)

  круговой сдвиг (влево)

  **Форма вызова [`bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L5495):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_circshift(input__bs)
  ```

  **Реализация C:** [bsequence.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-175)

  Источник: [bsequence.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-174) · [liquid.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10597) · [LMX adapter: audio.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5488)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d9c4bd6555d4662).

  <a id="reading-method-capi_5d9c4bd6555d4662"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L5484)

  Сопоставьте две двоичные последовательности вместе

  **Форма вызова [`bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L5484):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_correlate(input__bs1 input__bs2)
  ```

  **Реализация C:** [bsequence.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-186)

  Источник: [bsequence.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-185) · [liquid.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10600) · [LMX adapter: audio.lm2:5475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5475)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1cf2ae0af5169bd1).

  <a id="reading-method-capi_1cf2ae0af5169bd1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L31335)

  Создайте двоичную последовательность определенной длины (количества bit)

  **Форма вызова [`bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L31335):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_create(input_num_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте двоичную последовательность определенной длины

  </details>

  **Реализация C:** [bsequence.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-46)

  Источник: [bsequence.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-45) · [liquid.h:10577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10577) · [LMX adapter: audio.lm2:31329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31329)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2aca2d24ad77ce1).

  <a id="reading-method-capi_a2aca2d24ad77ce1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L5445)

  Дополнительные коды

  **Форма вызова [`bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L5445):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_create_ccodes(input__a input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать две последовательности дополнительными кодами.  последовательности должны иметь длину не менее 8 и степень 2 (например, 8, 16, 32, 64,...)

  инициализировать две последовательности дополняющими кодами. Последовательности должны иметь длину не менее 8 и степень 2 (например, 8, 16, 32, 64,...))

  </details>

  **Реализация C:** [bsequence.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-293)

  Источник: [bsequence.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-291) · [liquid.h:10618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10618) · [LMX adapter: audio.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5438)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be62df859125b8d3).

  <a id="reading-method-capi_be62df859125b8d3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5502)

  Свободная memory в двоичной последовательности

  **Форма вызова [`bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5502):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_destroy(input__bs)
  ```

  **Реализация C:** [bsequence.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-82)

  Источник: [bsequence.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-81) · [liquid.h:10580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10580) · [LMX adapter: audio.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5488)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4da9587544a653fa).

  <a id="reading-method-capi_4da9587544a653fa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5534)

  Длина гена object двоичной последовательности (количество bit)

  **Форма вызова [`bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5534):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_get_length(input__bs)
  ```

  <a id="worked-capi_4c69b4b0a0cd079b"></a>
  **Пример на LMX · `bsequence_get_length`**

  Сравним результат `bsequence_get_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\bsequence_get_length(_bs)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть количество единиц в последовательности

  </details>

  **Реализация C:** [bsequence.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-269)

  Источник: [bsequence.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-268) · [liquid.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10612) · [LMX adapter: audio.lm2:5520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5520)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c69b4b0a0cd079b).

  <a id="reading-method-capi_4c69b4b0a0cd079b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L10436)

  Значение bit Gen двоичной последовательности, индексированной определенным bit

  **Форма вызова [`bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L10436):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_index(input__bs input__i)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть i-й bit последовательности

  </details>

  **Реализация C:** [bsequence.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-275)

  Источник: [bsequence.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-274) · [liquid.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10615) · [LMX adapter: audio.lm2:10427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10427)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2418e77c616362a1).

  <a id="reading-method-capi_2418e77c616362a1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L10409)

  инициализировать последовательность во внешнем array

  **Форма вызова [`bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L10409):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_init(input__bs input__v)
  ```

  **Реализация C:** [bsequence.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-96)

  Источник: [bsequence.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-95) · [liquid.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10586) · [LMX adapter: audio.lm2:10400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10400)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_345b1fcda6e4e9b5).

  <a id="reading-method-capi_345b1fcda6e4e9b5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L10395)

  Инициализировать object bsequence на object msequence

  **Форма вызова [`bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L10395):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_init_msequence(input__bs input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать object bsequence для object msequence

  </details>

  **Реализация C:** [msequence.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-201)

  Источник: [msequence.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-198) · [liquid.h:10701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10701) · [LMX adapter: audio.lm2:10387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10387)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae8a9119ba2c2c25).

  <a id="reading-method-capi_ae8a9119ba2c2c25"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L5471)

  вычислить двоичное умножение двух битовых последовательностей

  **Форма вызова [`bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L5471):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_mul(input__bs1 input__bs2 input__bs3)
  ```

  **Реализация C:** [bsequence.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-235)

  Источник: [bsequence.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-234) · [liquid.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10606) · [LMX adapter: audio.lm2:5449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5449)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb80916913c4eecd).

  <a id="reading-method-capi_cb80916913c4eecd"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L5509)

  Вывести последовательность на экран

  **Форма вызова [`bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L5509):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_print(input__bs)
  ```

  **Реализация C:** [bsequence.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-117)

  Источник: [bsequence.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-116) · [liquid.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10590) · [LMX adapter: audio.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5488)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a942f614e417184).

  <a id="reading-method-capi_9a942f614e417184"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L10423)

  Вставить bit в конец двоичной последовательности

  **Форма вызова [`bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L10423):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_push(input__bs input__bit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вставить bit справа

  </details>

  **Реализация C:** [bsequence.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-147)

  Источник: [bsequence.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-146) · [liquid.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10593) · [LMX adapter: audio.lm2:10414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10414)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_872e375916b77270).

  <a id="reading-method-capi_872e375916b77270"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L5516)

  Очистить двоичную последовательность (установить 0)

  **Форма вызова [`bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L5516):**

  ```lm2
  audio.dsp\liquid_dsp\bsequence_reset(input__bs)
  ```

  **Реализация C:** [bsequence.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=ru#line-89)

  Источник: [liquid.h:10583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10583) · [LMX adapter: audio.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5488) · [liquid.h:10584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10584) · [LMX adapter: audio.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5488)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a50047106dfe1819).

  <a id="reading-method-capi_a50047106dfe1819"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L26904)

  Продвижение m-последовательности в сдвиговом регистре, возврат выходного bit

  **Форма вызова [`msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L26904):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_advance(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  продвижение mпоследовательности в сдвиговом регистре, возврат выходного bit

  </details>

  **Реализация C:** [msequence.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-163)

  Источник: [msequence.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-162) · [liquid.h:10688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10688) · [LMX adapter: audio.lm2:26898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26898)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d9f9b25fed9cc90).

  <a id="reading-method-capi_8d9f9b25fed9cc90"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L26944)

  Скопировать object последовательности максимальной длины (m-последовательности)

  **Форма вызова [`msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L26944):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_copy(input_q_orig)
  ```

  **Реализация C:** [msequence.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-75)

  Источник: [msequence.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-74) · [liquid.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10673) · [LMX adapter: audio.lm2:26938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26938)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb072beb04219c47).

  <a id="reading-method-capi_cb072beb04219c47"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L30747)

  Создайте object последовательности максимальной длины (m-последовательность) с длиной внутреннего сдвигового регистра _m bit.

  **Форма вызова [`msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L30747):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_create(input__m input__g input__a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создайте object последовательности максимальной длины (m-последовательность) с длиной внутреннего сдвигового регистра _m bit.

  </details>

  **Реализация C:** [msequence.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-51)

  Источник: [msequence.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-46) · [liquid.h:10664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10664) · [LMX adapter: audio.lm2:30739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30739)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_edd1ed5da4836521).

  <a id="reading-method-capi_edd1ed5da4836521"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30791)

  Создает последовательность максимальной длины по умолчанию.

  **Форма вызова [`msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30791):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_create_default(input__m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создает последовательность максимальной длины по умолчанию

  </details>

  **Реализация C:** [msequence.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-105)

  Источник: [msequence.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-104) · [liquid.h:10679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10679) · [LMX adapter: audio.lm2:30784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30784)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b96ab5786b33c45).

  <a id="reading-method-capi_2b96ab5786b33c45"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L30503)

  создать object последовательности максимальной длины (m-последовательности) из полинома генератора

  **Форма вызова [`msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L30503):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_create_genpoly(input__g)
  ```

  **Реализация C:** [msequence.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-88)

  Источник: [msequence.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-87) · [liquid.h:10676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10676) · [LMX adapter: audio.lm2:30497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30497)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ca85b03af5b2cc32).

  <a id="reading-method-capi_ca85b03af5b2cc32"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26878)

  Уничтожить object msequence, освободив всю внутреннюю memory.

  **Форма вызова [`msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26878):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_destroy(input__m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object msequence, освободив всю внутреннюю memory

  </details>

  **Реализация C:** [msequence.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-148)

  Источник: [msequence.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-147) · [liquid.h:10682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10682) · [LMX adapter: audio.lm2:26872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26872)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8903546f590f25e0).

  <a id="reading-method-capi_8903546f590f25e0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L16854)

  Сгенерируйте псевдослучайный символ из сдвигового регистра, увеличивая bit _bps и возвращая сжатый символ.

  **Форма вызова [`msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L16854):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_generate_symbol(input__ms input__bps)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  генерировать псевдослучайный символ из сдвигового регистра

  </details>

  **Реализация C:** [msequence.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-179)

  Источник: [msequence.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-176) · [liquid.h:10691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10691) · [LMX adapter: audio.lm2:16846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_60a99df51a6d3bcc).

  <a id="reading-method-capi_60a99df51a6d3bcc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L30460)

  Измерьте период полинома генератора

  **Форма вызова [`msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L30460):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_genpoly_period(input__g)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  измерить период генераторного полинома

  </details>

  **Реализация C:** [msequence.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-268)

  Источник: [msequence.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-267) · [liquid.h:10726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10726) · [LMX adapter: audio.lm2:30454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30454)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5fccf46c449a3b08).

  <a id="reading-method-capi_5fccf46c449a3b08"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L26910)

  Получите полином генератора, g

  **Форма вызова [`msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L26910):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_get_genpoly(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить полином генератора, g

  </details>

  **Реализация C:** [msequence.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-226)

  Источник: [msequence.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-225) · [liquid.h:10713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10713) · [LMX adapter: audio.lm2:26898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26898)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_570c540fcc44253b).

  <a id="reading-method-capi_570c540fcc44253b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L26916)

  Получить длину образующего полинома, г (м)

  **Форма вызова [`msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L26916):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_get_genpoly_length(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину образующего полинома, г (м)

  </details>

  **Реализация C:** [msequence.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-214)

  Источник: [msequence.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-213) · [liquid.h:10707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10707) · [LMX adapter: audio.lm2:26898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26898)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4329d30780ada9e5).

  <a id="reading-method-capi_4329d30780ada9e5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L26922)

  Получить длину последовательности (n=2^m-1)

  **Форма вызова [`msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L26922):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_get_length(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить длину последовательности

  </details>

  **Реализация C:** [msequence.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-220)

  Источник: [msequence.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-219) · [liquid.h:10710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10710) · [LMX adapter: audio.lm2:26898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26898)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f524f7873d76bcd2).

  <a id="reading-method-capi_f524f7873d76bcd2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L26928)

  Получить внутреннее состояние последовательности

  **Форма вызова [`msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L26928):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_get_state(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить внутреннее состояние последовательности

  </details>

  **Реализация C:** [msequence.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-232)

  Источник: [msequence.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-231) · [liquid.h:10716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10716) · [LMX adapter: audio.lm2:26898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26898)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d2dd82ce96e4b584).

  <a id="reading-method-capi_d2dd82ce96e4b584"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L26934)

  Измерьте период сдвигового регистра (должен быть 2^m-1 с правильным полиномом генератора)

  **Форма вызова [`msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L26934):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_measure_period(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  измерьте период сдвигового регистра (должен быть 2^m-1 с правильным полиномом генератора)

  </details>

  **Реализация C:** [msequence.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-249)

  Источник: [msequence.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-248) · [liquid.h:10723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10723) · [LMX adapter: audio.lm2:26898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26898)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e96d58c59441ebd2).

  <a id="reading-method-capi_e96d58c59441ebd2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L26884)

  Выводит внутреннее состояние последовательности на экран.

  **Форма вызова [`msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L26884):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_print(input__m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выводит внутреннее состояние последовательности на экран

  </details>

  **Реализация C:** [msequence.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-155)

  Источник: [msequence.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-154) · [liquid.h:10685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10685) · [LMX adapter: audio.lm2:26872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26872)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98f515fdcce012d6).

  <a id="reading-method-capi_98f515fdcce012d6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L26894)

  Сброс регистра сдвига мпоследовательности в исходное состояние, обычно '1'.

  **Форма вызова [`msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L26894):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_reset(input__ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сбросить сдвиговый регистр msequence в исходное состояние, обычно '1'

  </details>

  **Реализация C:** [msequence.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-192)

  Источник: [msequence.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-191) · [liquid.h:10698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10698) · [LMX adapter: audio.lm2:26888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26888)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b415475fe461694).

  <a id="reading-method-capi_2b415475fe461694"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L16842)

  Установите внутреннее состояние последовательности

  **Форма вызова [`msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L16842):**

  ```lm2
  audio.dsp\liquid_dsp\msequence_set_state(input__ms input__a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить внутреннее состояние последовательности

  </details>

  **Реализация C:** [msequence.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-238)

  Источник: [msequence.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=ru#line-237) · [liquid.h:10719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10719) · [LMX adapter: audio.lm2:16834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f7936029a06b6e5).

  <a id="reading-method-capi_2f7936029a06b6e5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="purpose-windows"></a>
## Оконные функции

Оконная функция задаёт вес отсчёта внутри конечного блока. Перед спектральным анализом эти веса умножаются на отсчёты выбранного окна.

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_i`, `_wlen` | Индекс отсчёта окна и полная длина окна в отсчётах. |
| `_beta`, `_as`, `_t`, `_dt`, `_arg`, `_type` | Параметры выбранного окна: форма, подавление в dB или дробное смещение; `_type` выбирает семейство окна. |
| `_v`, `_n` | Для объекта `window` — добавляемые отсчёты и их число; чтение возвращает текущий непрерывный участок окна. |

- [`audio.dsp\blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L30551)

  **Форма вызова [`blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L30551):**

  ```lm2
  audio.dsp\liquid_dsp\blackmanharris(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-383)

  Источник: [liquid.h:7979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7979) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545) · [windows.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-383)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb3a8fb5c02aba7f).

  <a id="reading-method-capi_eb3a8fb5c02aba7f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L30557)

  **Форма вызова [`blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L30557):**

  ```lm2
  audio.dsp\liquid_dsp\blackmanharris7(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-386)

  Источник: [liquid.h:7980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7980) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545) · [windows.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-386)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3bf9eb5810615c0d).

  <a id="reading-method-capi_3bf9eb5810615c0d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\flattop`](../../docs/core_catalog/bindings/audio.lm2#L30563)

  **Форма вызова [`flattop`](../../docs/core_catalog/bindings/audio.lm2#L30563):**

  ```lm2
  audio.dsp\liquid_dsp\flattop(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-389)

  Источник: [liquid.h:7981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7981) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545) · [windows.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d69d076b56c60874).

  <a id="reading-method-capi_d69d076b56c60874"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\hann`](../../docs/core_catalog/bindings/audio.lm2#L30575)

  **Форма вызова [`hann`](../../docs/core_catalog/bindings/audio.lm2#L30575):**

  ```lm2
  audio.dsp\liquid_dsp\hann(input__i input__wlen)
  ```

  **Реализация C:** [windows.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-380)

  Источник: [liquid.h:7978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7978) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545) · [windows.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-380)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8311e57dfc27fa6a).

  <a id="reading-method-capi_8311e57dfc27fa6a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25819)

  shim для поддержки устаревших API (обратно совместим с 1.3.2)

  **Форма вызова [`kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25819):**

  ```lm2
  audio.dsp\liquid_dsp\kaiser(input__i input__wlen input__beta input__dt)
  ```

  **Реализация C:** [windows.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-374)

  Источник: [windows.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-372) · [liquid.h:7975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7975) · [LMX adapter: audio.lm2:25808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25808)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e41c2983bac8fae).

  <a id="reading-method-capi_7e41c2983bac8fae"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L8014)

  возвращает бета-коэффициент окна Кайзера, давая целевое затухание в полосе задерживания фильтра (As) [Vaidyanathan:1993]

  **Форма вызова [`kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L8014):**

  ```lm2
  audio.dsp\liquid_dsp\kaiser_beta_As(input__as)
  ```

  <a id="worked-capi_313e5472dee0cf67"></a>
  **Пример на LMX · `kaiser_beta_As`**

  Измерим отклонение результата `kaiser_beta_As` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\kaiser_beta_As(_as)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает бета-коэффициент окна Кайзера, давая целевое затухание в полосе задерживания фильтра (_as) [Vaidyanathan:1993]

  </details>

  **Реализация C:** [firdes.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-248)

  Источник: [firdes.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-245) · [liquid.h:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2646) · [LMX adapter: audio.lm2:8008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8008)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_313e5472dee0cf67).

  <a id="reading-method-capi_313e5472dee0cf67"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\kbd`](../../docs/core_catalog/bindings/audio.lm2#L25629)

  **Форма вызова [`kbd`](../../docs/core_catalog/bindings/audio.lm2#L25629):**

  ```lm2
  audio.dsp\liquid_dsp\kbd(input__i input__wlen input__beta)
  ```

  **Реализация C:** [windows.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-398)

  Источник: [liquid.h:7984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7984) · [LMX adapter: audio.lm2:25621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25621) · [windows.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3dce0343f807f168).

  <a id="reading-method-capi_3dce0343f807f168"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L24712)

  **Форма вызова [`kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L24712):**

  ```lm2
  audio.dsp\liquid_dsp\kbd_window(input__wlen input__beta input__w)
  ```

  **Реализация C:** [windows.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-401)

  Источник: [liquid.h:7985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7985) · [LMX adapter: audio.lm2:24703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24703) · [windows.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-401)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_005937bc3daca490).

  <a id="reading-method-capi_005937bc3daca490"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L30582)

  Окно Блэкмана-Харриса

  **Форма вызова [`liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L30582):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_blackmanharris(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно Блэкмана-Харриса [harris:1978]

  </details>

  **Реализация C:** [windows.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-262)

  Источник: [windows.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-261) · [liquid.h:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7925) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7b89ee57c14b8326).

  <a id="reading-method-capi_7b89ee57c14b8326"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L30589)

  Окно Блэкмана-Харриса 7-го порядка.

  **Форма вызова [`liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L30589):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_blackmanharris7(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно Блэкмана-Харриса 7-го порядка

  </details>

  **Реализация C:** [windows.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-283)

  Источник: [windows.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-282) · [liquid.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7931) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e3018c00f2f56e4).

  <a id="reading-method-capi_2e3018c00f2f56e4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L30596)

  Окно с плоской верхушкой

  **Форма вызова [`liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L30596):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_flattop(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно с плоской верхушкой

  </details>

  **Реализация C:** [windows.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-306)

  Источник: [windows.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-305) · [liquid.h:7937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7937) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3ac2f5c0bd0fdbfa).

  <a id="reading-method-capi_3ac2f5c0bd0fdbfa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L30610)

  окно Ханна

  **Форма вызова [`liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L30610):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_hann(input__i input__wlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  окно Ханна

  </details>

  **Реализация C:** [windows.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-247)

  Источник: [windows.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-246) · [liquid.h:7919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7919) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30545)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66ff91e28b43f5fa).

  <a id="reading-method-capi_66ff91e28b43f5fa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25637)

  Окно Кайзера

  **Форма вызова [`liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25637):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_kaiser(input__i input__wlen input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно Кайзера [Kaiser:1980]

  </details>

  **Реализация C:** [windows.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-212)

  Источник: [windows.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-208) · [liquid.h:7905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7905) · [LMX adapter: audio.lm2:25621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25621)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_28ed69cd01c37fa4).

  <a id="reading-method-capi_28ed69cd01c37fa4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L25645)

  Окно, полученное Кайзером-Бесселем (одна выборка)

  **Форма вызова [`liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L25645):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_kbd(input__i input__wlen input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Производное окно Кайзера-Бесселя TODO добавить ссылку

  </details>

  **Реализация C:** [windows.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-128)

  Источник: [windows.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-126) · [liquid.h:7959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7959) · [LMX adapter: audio.lm2:25621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25621)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ea969a4b633a897a).

  <a id="reading-method-capi_ea969a4b633a897a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L24720)

  Производное окно Кайзера-Бесселя (полное окно)

  **Форма вызова [`liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L24720):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_kbd_window(input__wlen input__beta input__w)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Производное окно Кайзера-Бесселя (function полного окна) TODO добавить ссылку

  </details>

  **Реализация C:** [windows.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-168)

  Источник: [windows.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-166) · [liquid.h:7967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7967) · [LMX adapter: audio.lm2:24703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce3d526a88122cc1).

  <a id="reading-method-capi_ce3d526a88122cc1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L30534)

  окно с приподнятым косинусом

  **Форма вызова [`liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L30534):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rcostaper_window(input__i input__wlen input__t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  окно с приподнятым косинусом

  </details>

  **Реализация C:** [windows.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-351)

  Источник: [windows.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-347) · [liquid.h:7951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7951) · [LMX adapter: audio.lm2:30526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30526)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9fe5ac896236178b).

  <a id="reading-method-capi_9fe5ac896236178b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L30541)

  **Форма вызова [`liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L30541):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rcostaper_windowf(input__i input__wlen input__t)
  ```

  **Реализация C:** [windows.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-395)

  Источник: [liquid.h:7983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7983) · [LMX adapter: audio.lm2:30526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30526) · [windows.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a73a7a2079c2249d).

  <a id="reading-method-capi_a73a7a2079c2249d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L16673)

  универсальная оконная function заданного type

  **Форма вызова [`liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L16673):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_windowf(input__type input__i input__wlen input__arg)
  ```

  **Реализация C:** [windows.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-104)

  Источник: [windows.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-99) · [liquid.h:7895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7895) · [LMX adapter: audio.lm2:16662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16662)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c16c9b23c32b919b).

  <a id="reading-method-capi_c16c9b23c32b919b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31496)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31496):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_copy(input__q)
  ```

  **Реализация C:** [window.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-111)

  Источник: [liquid.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1016) · [LMX adapter: audio.lm2:31490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31490) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:31490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31490)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_465eb8ef106cadda).

  <a id="reading-method-capi_465eb8ef106cadda"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30983)

  Создайте object оконного buffer фиксированной длины. Выборки могут быть помещены в buffer, в котором хранятся самые последние \(n\) выборок.

  **Форма вызова [`windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30983):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_create(input__n)
  ```

  **Реализация C:** [window.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-45)

  Источник: [liquid.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1000) · [LMX adapter: audio.lm2:30976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30976) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:30976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30976)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d4c55e1092d3d54).

  <a id="reading-method-capi_2d4c55e1092d3d54"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L31506)

  Распечатать object окна на стандартный вывод (с дополнительной информацией)

  **Форма вызова [`windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L31506):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_debug_print(input__q)
  ```

  **Реализация C:** [window.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-155)

  Источник: [liquid.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1025) · [LMX adapter: audio.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31500) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31500)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0f654a821973ae2).

  <a id="reading-method-capi_b0f654a821973ae2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31512)

  Уничтожить object окна, освободив всю внутреннюю memory

  **Форма вызова [`windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31512):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_destroy(input__q)
  ```

  **Реализация C:** [window.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-129)

  Источник: [liquid.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1019) · [LMX adapter: audio.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31500) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31500)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5c9844e148632a8).

  <a id="reading-method-capi_f5c9844e148632a8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L26592)

  Индексировать отдельный элемент в buffer по определенному index. При этом извлекается образец \(i^{th}\) в окне, сохраняя выходное значение в _v. Это эквивалентно первому вызову read() и последующей индексации результирующего pointer; однако результат получается гораздо быстрее. Поэтому установка index 0 возвращает самое старое значение в окне.

  **Форма вызова [`windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L26592):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_index(input__q input__i input__v)
  ```

  **Реализация C:** [window.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-203)

  Источник: [liquid.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1042) · [LMX adapter: audio.lm2:26580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26580) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:26580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_107158e809a9f75b).

  <a id="reading-method-capi_107158e809a9f75b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L31518)

  Распечатать object окна на стандартный вывод

  **Форма вызова [`windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L31518):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_print(input__q)
  ```

  **Реализация C:** [window.proto.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-140)

  Источник: [liquid.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1022) · [LMX adapter: audio.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31500) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31500)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59cb0ce8ea06dd1b).

  <a id="reading-method-capi_59cb0ce8ea06dd1b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L26527)

  Смещает один сэмпл в правую часть окна, выталкивая самый старый (самый левый) сэмпл из конца. В отличие от stack, object окна не имеет эквивалентного method "pop", поскольку значения сохраняются в memory до тех пор, пока не будут перезаписаны.

  **Форма вызова [`windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L26527):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_push(input__q input__v)
  ```

  **Реализация C:** [window.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-219)

  Источник: [liquid.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1056) · [LMX adapter: audio.lm2:26517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26517) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:26517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26517)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e6f3374e4880e8eb).

  <a id="reading-method-capi_e6f3374e4880e8eb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L26559)

  Прочитайте содержимое окна, вернув pointer на выровненный array внутренней memory. Этот method гарантирует линеаризацию элементов. Этот method следует использовать только для чтения; запись значений в buffer имеет неопределенные результаты. Обратите внимание, что возвращаемый pointer действителен только до тех пор, пока с object оконного buffer не будет выполнена другая операция.

  **Форма вызова [`windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L26559):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_read(input__q input__v)
  ```

  **Реализация C:** [window.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-192)

  Источник: [liquid.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1031) · [LMX adapter: audio.lm2:26548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26548) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:26548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26548)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd69544e334406be).

  <a id="reading-method-capi_fd69544e334406be"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26575)

  Воссоздать object оконного buffer с новой длиной. Это расширяет размер существующего окна, аналогично realloc() стандартной библиотеки C, до n образцов. Если размер нового окна больше старого, самые новые значения сохраняются в начале buffer, а самые старые значения усекаются. Если размер нового окна меньше старого, самые старые значения обрезаются.

  **Форма вызова [`windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26575):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_recreate(input__q input__n)
  ```

  **Реализация C:** [window.proto.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-77)

  Источник: [liquid.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1005) · [LMX adapter: audio.lm2:26564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26564) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:26564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26564)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe0d37441b360750).

  <a id="reading-method-capi_fe0d37441b360750"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31524)

  Сбросить object окна (инициализировать нулями)

  **Форма вызова [`windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31524):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_reset(input__q)
  ```

  **Реализация C:** [window.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-179)

  Источник: [liquid.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1028) · [LMX adapter: audio.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31500) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31500)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb6c9513d35cef7a).

  <a id="reading-method-capi_eb6c9513d35cef7a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L26543)

  Запись array элементов в оконный buffer. По сути, это эквивалентно передаче каждого образца по одному, но выполняется гораздо быстрее.

  **Форма вызова [`windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L26543):**

  ```lm2
  audio.dsp\liquid_dsp\windowcf_write(input__q input__v input__n)
  ```

  **Реализация C:** [window.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-240)

  Источник: [liquid.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1065) · [LMX adapter: audio.lm2:26532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26532) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1077) · [LMX adapter: audio.lm2:26532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26532)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b7e1592a8081c4ce).

  <a id="reading-method-capi_b7e1592a8081c4ce"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31535)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31535):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_copy(input__q)
  ```

  **Реализация C:** [window.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-111)

  Источник: [liquid.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1016) · [LMX adapter: audio.lm2:31529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31529) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:31529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7307e5747981c38).

  <a id="reading-method-capi_f7307e5747981c38"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L30994)

  Создайте object оконного buffer фиксированной длины. Выборки могут быть помещены в buffer, в котором хранятся самые последние \(n\) выборок.

  **Форма вызова [`windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L30994):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_create(input__n)
  ```

  **Реализация C:** [window.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-45)

  Источник: [liquid.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1000) · [LMX adapter: audio.lm2:30987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30987) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:30987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2c253cdcfb146c30).

  <a id="reading-method-capi_2c253cdcfb146c30"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L31545)

  Распечатать object окна на стандартный вывод (с дополнительной информацией)

  **Форма вызова [`windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L31545):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_debug_print(input__q)
  ```

  **Реализация C:** [window.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-155)

  Источник: [liquid.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1025) · [LMX adapter: audio.lm2:31539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31539) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:31539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ada47e1d15eec0a1).

  <a id="reading-method-capi_ada47e1d15eec0a1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31551)

  Уничтожить object окна, освободив всю внутреннюю memory

  **Форма вызова [`windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31551):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_destroy(input__q)
  ```

  **Реализация C:** [window.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-129)

  Источник: [liquid.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1019) · [LMX adapter: audio.lm2:31539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31539) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:31539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6390e58f362d99a1).

  <a id="reading-method-capi_6390e58f362d99a1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L26672)

  Индексировать отдельный элемент в buffer по определенному index. При этом извлекается образец \(i^{th}\) в окне, сохраняя выходное значение в _v. Это эквивалентно первому вызову read() и последующей индексации результирующего pointer; однако результат получается гораздо быстрее. Поэтому установка index 0 возвращает самое старое значение в окне.

  **Форма вызова [`windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L26672):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_index(input__q input__i input__v)
  ```

  **Реализация C:** [window.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-203)

  Источник: [liquid.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1042) · [LMX adapter: audio.lm2:26660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26660) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:26660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_493792db2ce4af84).

  <a id="reading-method-capi_493792db2ce4af84"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L31557)

  Распечатать object окна на стандартный вывод

  **Форма вызова [`windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L31557):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_print(input__q)
  ```

  **Реализация C:** [window.proto.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-140)

  Источник: [liquid.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1022) · [LMX adapter: audio.lm2:31539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31539) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:31539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a55d5aa1f273a090).

  <a id="reading-method-capi_a55d5aa1f273a090"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L26607)

  Смещает один сэмпл в правую часть окна, выталкивая самый старый (самый левый) сэмпл из конца. В отличие от stack, object окна не имеет эквивалентного method "pop", поскольку значения сохраняются в memory до тех пор, пока не будут перезаписаны.

  **Форма вызова [`windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L26607):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_push(input__q input__v)
  ```

  **Реализация C:** [window.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-219)

  Источник: [liquid.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1056) · [LMX adapter: audio.lm2:26597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26597) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:26597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26597)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_34b07a4ff4ddc440).

  <a id="reading-method-capi_34b07a4ff4ddc440"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L26639)

  Прочитайте содержимое окна, вернув pointer на выровненный array внутренней memory. Этот method гарантирует линеаризацию элементов. Этот method следует использовать только для чтения; запись значений в buffer имеет неопределенные результаты. Обратите внимание, что возвращаемый pointer действителен только до тех пор, пока с object оконного buffer не будет выполнена другая операция.

  **Форма вызова [`windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L26639):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_read(input__q input__v)
  ```

  **Реализация C:** [window.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-192)

  Источник: [liquid.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1031) · [LMX adapter: audio.lm2:26628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26628) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:26628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26628)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_132c602f7695bac3).

  <a id="reading-method-capi_132c602f7695bac3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26655)

  Воссоздать object оконного buffer с новой длиной. Это расширяет размер существующего окна, аналогично realloc() стандартной библиотеки C, до n образцов. Если размер нового окна больше старого, самые новые значения сохраняются в начале buffer, а самые старые значения усекаются. Если размер нового окна меньше старого, самые старые значения обрезаются.

  **Форма вызова [`windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26655):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_recreate(input__q input__n)
  ```

  **Реализация C:** [window.proto.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-77)

  Источник: [liquid.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1005) · [LMX adapter: audio.lm2:26644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26644) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:26644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26644)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aeac64505bcaefac).

  <a id="reading-method-capi_aeac64505bcaefac"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31563)

  Сбросить object окна (инициализировать нулями)

  **Форма вызова [`windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31563):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_reset(input__q)
  ```

  **Реализация C:** [window.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-179)

  Источник: [liquid.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1028) · [LMX adapter: audio.lm2:31539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31539) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:31539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94b8a8c999e12f17).

  <a id="reading-method-capi_94b8a8c999e12f17"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L26623)

  Запись array элементов в оконный buffer. По сути, это эквивалентно передаче каждого образца по одному, но выполняется гораздо быстрее.

  **Форма вызова [`windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L26623):**

  ```lm2
  audio.dsp\liquid_dsp\windowf_write(input__q input__v input__n)
  ```

  **Реализация C:** [window.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=ru#line-240)

  Источник: [liquid.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1065) · [LMX adapter: audio.lm2:26612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26612) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1076) · [LMX adapter: audio.lm2:26612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26612)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8898e9e6d7be45d).

  <a id="reading-method-capi_e8898e9e6d7be45d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="purpose-quantization"></a>
## Квантование и преобразование отсчётов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ctype`, `_num_bits` | Вид compander и число битов одного квантованного отсчёта. |
| `_x`, `_s` | В `execute_adc` `_x` — входной отсчёт, `_s` — выходной код; в `execute_dac` направление обратное. |
| `_data`, `_audio`, `_audio_sample`, `_bit` | Данные/аудиоотсчёт или бит для указанного преобразования квантованного сигнала. |

- [`audio.dsp\cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L24521)

  Создайте object cvsd для кодирования/декодирования аудиосигнала.

  **Форма вызова [`cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L24521):**

  ```lm2
  audio.dsp\liquid_dsp\cvsd_create(input__num_bits input__zeta input__alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте object cvsd для кодирования/декодирования аудиосигнала.

  Примечание: _alpha должен находиться в [0,1]

  создать object cvsd
  примечание: _alpha должен находиться в [0,1]

  </details>

  **Реализация C:** [cvsd.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-59)

  Источник: [cvsd.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-54) · [liquid.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-846) · [LMX adapter: audio.lm2:24512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24512)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b44d065e87b4a16e).

  <a id="reading-method-capi_b44d065e87b4a16e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L10914)

  Декодируйте одну выборку из входного bit, возвращая значение выходной выборки.

  **Форма вызова [`cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L10914):**

  ```lm2
  audio.dsp\liquid_dsp\cvsd_decode(input__q input__bit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  декодировать одиночный образец

  </details>

  **Реализация C:** [cvsd.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-164)

  Источник: [cvsd.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-163) · [liquid.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-864) · [LMX adapter: audio.lm2:10906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10906)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a785fd842ae5a578).

  <a id="reading-method-capi_a785fd842ae5a578"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L10929)

  Декодируйте восемь образцов одновременно

  **Форма вызова [`cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L10929):**

  ```lm2
  audio.dsp\liquid_dsp\cvsd_decode8(input__q input__data input__audio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  декодировать образцы 8

  </details>

  **Реализация C:** [cvsd.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-218)

  Источник: [cvsd.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-217) · [liquid.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-875) · [LMX adapter: audio.lm2:10919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10919)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_64b630ffb16e784b).

  <a id="reading-method-capi_64b630ffb16e784b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6082)

  Уничтожить object cvsd, освободив всю внутреннюю memory.

  **Форма вызова [`cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6082):**

  ```lm2
  audio.dsp\liquid_dsp\cvsd_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object cvsd

  </details>

  **Реализация C:** [cvsd.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-99)

  Источник: [cvsd.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-98) · [liquid.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-855) · [LMX adapter: audio.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b0c728c7b968a08).

  <a id="reading-method-capi_4b0c728c7b968a08"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L10886)

  Кодируйте один образец, возвращая один bit для кодирования.

  **Форма вызова [`cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L10886):**

  ```lm2
  audio.dsp\liquid_dsp\cvsd_encode(input__q input__audio_sample)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  кодировать один образец

  </details>

  **Реализация C:** [cvsd.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-124)

  Источник: [cvsd.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-123) · [liquid.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-861) · [LMX adapter: audio.lm2:10878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10878)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aff1a61fdb8195de).

  <a id="reading-method-capi_aff1a61fdb8195de"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L10901)

  Кодируйте восемь выборок одновременно

  **Форма вызова [`cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L10901):**

  ```lm2
  audio.dsp\liquid_dsp\cvsd_encode8(input__q input__audio input__data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  кодировать образцы 8

  </details>

  **Реализация C:** [cvsd.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-201)

  Источник: [cvsd.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-200) · [liquid.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-867) · [LMX adapter: audio.lm2:10891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10891)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae2e097d106efa5f).

  <a id="reading-method-capi_ae2e097d106efa5f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L6088)

  Распечатать parameter object cvsd на стандартный вывод

  **Форма вызова [`cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L6088):**

  ```lm2
  audio.dsp\liquid_dsp\cvsd_print(input__q)
  ```

  <a id="worked-capi_5138e99ac123546b"></a>
  **Пример на LMX · `cvsd_print`**

  Сверим ответ `cvsd_print` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\cvsd_print(_q), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать parameter object CVSD

  </details>

  **Реализация C:** [cvsd.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-113)

  Источник: [cvsd.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=ru#line-112) · [liquid.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-858) · [LMX adapter: audio.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5138e99ac123546b).

  <a id="reading-method-capi_5138e99ac123546b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L14134)

  float compress_alaw(float _x, float _a); float expand_alaw(float _x, float _a);

  **Форма вызова [`quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L14134):**

  ```lm2
  audio.dsp\liquid_dsp\quantize_adc(input__x input__num_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  встроенный квантователь: сигнал 'analog' в [-1, 1]

  Inline квантователь: сигнал 'analog' в [-1, 1]]

  </details>

  **Реализация C:** [quantizer.inline.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=ru#line-38)

  Источник: [quantizer.inline.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=ru#line-36) · [liquid.h:10411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10411) · [LMX adapter: audio.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14126)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_792b1eb71ed21003).

  <a id="reading-method-capi_792b1eb71ed21003"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L31228)

  **Форма вызова [`quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L31228):**

  ```lm2
  audio.dsp\liquid_dsp\quantize_dac(input__s input__num_bits)
  ```

  **Реализация C:** [quantizer.inline.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=ru#line-68)

  Источник: [liquid.h:10416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10416) · [LMX adapter: audio.lm2:31222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31222)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_78a28ca27cfd2593).

  <a id="reading-method-capi_78a28ca27cfd2593"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L16323)

  Создайте object квантователя с учетом type компандера, входного диапазона и количества bit для представления вывода.

  **Форма вызова [`quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L16323):**

  ```lm2
  audio.dsp\liquid_dsp\quantizercf_create(input__ctype input__range input__num_bits)
  ```

  **Реализация C:** [quantizer.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-40)

  Источник: [liquid.h:10438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10438) · [LMX adapter: audio.lm2:16313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16313) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [LMX adapter: audio.lm2:16313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16313)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2bb665c353985e5).

  <a id="reading-method-capi_f2bb665c353985e5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28413)

  Уничтожить object, освободив всю внутренне выделенную memory.

  **Форма вызова [`quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28413):**

  ```lm2
  audio.dsp\liquid_dsp\quantizercf_destroy(input__q)
  ```

  **Реализация C:** [quantizer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-59)

  Источник: [liquid.h:10447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10447) · [LMX adapter: audio.lm2:28407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28407) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [LMX adapter: audio.lm2:28407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28407)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad196a9c5e68be53).

  <a id="reading-method-capi_ad196a9c5e68be53"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L18247)

  Выполнить квантователь как аналого-цифровой преобразователь, принимающий входную выборку и возвращающий оцифрованные выходные bit.

  **Форма вызова [`quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L18247):**

  ```lm2
  audio.dsp\liquid_dsp\quantizercf_execute_adc(input__q input__x input__s)
  ```

  **Реализация C:** [quantizer.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-82)

  Источник: [liquid.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10454) · [LMX adapter: audio.lm2:18237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18237) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [LMX adapter: audio.lm2:18237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18237)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d8e4c27b4efff8e5).

  <a id="reading-method-capi_d8e4c27b4efff8e5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L18263)

  Выполнить квантователь как цифро-аналоговый преобразователь, принимающий входные bit и возвращающий представление исходной входной выборки.

  **Форма вызова [`quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L18263):**

  ```lm2
  audio.dsp\liquid_dsp\quantizercf_execute_dac(input__q input__s input__x)
  ```

  **Реализация C:** [quantizer.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-93)

  Источник: [liquid.h:10463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10463) · [LMX adapter: audio.lm2:18252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18252) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [LMX adapter: audio.lm2:18252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18252)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40b04d00627a0058).

  <a id="reading-method-capi_40b04d00627a0058"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L28419)

  Вывод свойств object в стандартный вывод, включая type компандера и количество bit на выборку.

  **Форма вызова [`quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L28419):**

  ```lm2
  audio.dsp\liquid_dsp\quantizercf_print(input__q)
  ```

  **Реализация C:** [quantizer.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-66)

  Источник: [liquid.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10450) · [LMX adapter: audio.lm2:28407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28407) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10473) · [LMX adapter: audio.lm2:28407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28407)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cf6c0486f243a75).

  <a id="reading-method-capi_2cf6c0486f243a75"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L16337)

  Создайте object квантователя с учетом type компандера, входного диапазона и количества bit для представления вывода.

  **Форма вызова [`quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L16337):**

  ```lm2
  audio.dsp\liquid_dsp\quantizerf_create(input__ctype input__range input__num_bits)
  ```

  **Реализация C:** [quantizer.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-40)

  Источник: [liquid.h:10438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10438) · [LMX adapter: audio.lm2:16327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16327) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [LMX adapter: audio.lm2:16327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16327)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7c180848f4fb88d).

  <a id="reading-method-capi_a7c180848f4fb88d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28430)

  Уничтожить object, освободив всю внутренне выделенную memory.

  **Форма вызова [`quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28430):**

  ```lm2
  audio.dsp\liquid_dsp\quantizerf_destroy(input__q)
  ```

  **Реализация C:** [quantizer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-59)

  Источник: [liquid.h:10447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10447) · [LMX adapter: audio.lm2:28424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28424) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [LMX adapter: audio.lm2:28424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28424)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dab0ec4179bf2509).

  <a id="reading-method-capi_dab0ec4179bf2509"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L18278)

  Выполнить квантователь как аналого-цифровой преобразователь, принимающий входную выборку и возвращающий оцифрованные выходные bit.

  **Форма вызова [`quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L18278):**

  ```lm2
  audio.dsp\liquid_dsp\quantizerf_execute_adc(input__q input__x input__s)
  ```

  **Реализация C:** [quantizer.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-82)

  Источник: [liquid.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10454) · [LMX adapter: audio.lm2:18268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18268) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [LMX adapter: audio.lm2:18268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18268)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ca7d321d948976e).

  <a id="reading-method-capi_4ca7d321d948976e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L18294)

  Выполнить квантователь как цифро-аналоговый преобразователь, принимающий входные bit и возвращающий представление исходной входной выборки.

  **Форма вызова [`quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L18294):**

  ```lm2
  audio.dsp\liquid_dsp\quantizerf_execute_dac(input__q input__s input__x)
  ```

  **Реализация C:** [quantizer.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-93)

  Источник: [liquid.h:10463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10463) · [LMX adapter: audio.lm2:18283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18283) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [LMX adapter: audio.lm2:18283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18283)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9df16c71d21087d).

  <a id="reading-method-capi_b9df16c71d21087d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L28436)

  Вывод свойств object в стандартный вывод, включая type компандера и количество bit на выборку.

  **Форма вызова [`quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L28436):**

  ```lm2
  audio.dsp\liquid_dsp\quantizerf_print(input__q)
  ```

  **Реализация C:** [quantizer.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=ru#line-66)

  Источник: [liquid.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10450) · [LMX adapter: audio.lm2:28424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28424) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10472) · [LMX adapter: audio.lm2:28424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28424)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa0bcb9aaef519e5).

  <a id="reading-method-capi_aa0bcb9aaef519e5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="purpose-utilities"></a>
## Параметры, память и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_str`, `_type`, `_impl` | Текстовое имя для выбора типа или реализации операции. |
| `_size`, `_alignment`, `_p` | Размер выделяемой памяти в байтах, выравнивание и освобождаемый указатель. |
| `_code`, `_file`, `_line`, `_format`, `varargs` | Код диагностики, исходная позиция и формат сообщения с аргументами. |

- [`audio.dsp\liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L29205)

  переносимое выровненное распределение memory

  **Форма вызова [`liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L29205):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_aligned_alloc(input__alignment input__size)
  ```

  **Реализация C:** [memory.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-43)

  Источник: [memory.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-40) · [liquid.h:10740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10740) · [LMX adapter: audio.lm2:29198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29198)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29fd1e2eec982197).

  <a id="reading-method-capi_29fd1e2eec982197"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L28447)

  портативный выровненный бесплатно

  **Форма вызова [`liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L28447):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_aligned_free(input__p)
  ```

  **Реализация C:** [memory.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-56)

  Источник: [memory.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-55) · [liquid.h:10745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10745) · [LMX adapter: audio.lm2:28441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04aa5d8e0cf8611b).

  <a id="reading-method-capi_04aa5d8e0cf8611b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L27495)

  распечатать информацию о сборке

  **Форма вызова [`liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L27495):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_build_info_print()
  ```

  **Реализация C:** [libliquid.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=ru#line-99)

  Источник: [liquid.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-181) · [LMX adapter: audio.lm2:27489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27489) · [liquid.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-182) · [LMX adapter: audio.lm2:27489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27489)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f548c4c9e6f2b416).

  <a id="reading-method-capi_f548c4c9e6f2b416"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_error_config_fl`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8936449879d684b)

  сообщить об ошибке специально для недопустимой конфигурации object

  **Форма вызова `liquid_error_config_fl`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=ru#line-68)

  Источник: [liquid.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-229) · [Описание LMX: acoustic_liquid_dsp.lmx:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1630) · [liquid.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-230) · [Описание LMX: acoustic_liquid_dsp.lmx:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1630)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8936449879d684b).

  <a id="reading-method-capi_e8936449879d684b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_error_fl`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffe894e6a5086b0d)

  сообщить об ошибке

  **Форма вызова `liquid_error_fl`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=ru#line-41)

  Источник: [liquid.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-226) · [Описание LMX: acoustic_liquid_dsp.lmx:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1631) · [liquid.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-227) · [Описание LMX: acoustic_liquid_dsp.lmx:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ffe894e6a5086b0d).

  <a id="reading-method-capi_ffe894e6a5086b0d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L9524)

  получить string ошибки по заданному коду

  **Форма вызова [`liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L9524):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_error_info(input__code)
  ```

  **Реализация C:** [error.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=ru#line-111)

  Источник: [error.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=ru#line-110) · [liquid.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-304) · [LMX adapter: audio.lm2:9518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9518)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5176a04e68d7e141).

  <a id="reading-method-capi_5176a04e68d7e141"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L9513)

  проверьте, какие расширения инструкций поддерживаются в этой системе

  **Форма вызова [`liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L9513):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_get_cpuinfo(input__cpu)
  ```

  **Реализация C:** [runtime.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-173)

  Источник: [runtime.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-172) · [liquid.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-126) · [LMX adapter: audio.lm2:9507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e6fd8e4f83909686).

  <a id="reading-method-capi_e6fd8e4f83909686"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L5848)

  возвращает crc_scheme на основе входной string

  **Форма вызова [`liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L5848):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_getopt_str2crc(input__str)
  ```

  **Реализация C:** [crc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-82)

  Источник: [liquid.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1714) · [LMX adapter: audio.lm2:5842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5842) · [liquid.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1715) · [LMX adapter: audio.lm2:5842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5842)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06f6879c86d27293).

  <a id="reading-method-capi_06f6879c86d27293"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L5858)

  возвращает fec_scheme на основе входной string

  **Форма вызова [`liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L5858):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_getopt_str2fec(input__str)
  ```

  **Реализация C:** [fec.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-96)

  Источник: [liquid.h:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1805) · [LMX adapter: audio.lm2:5852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5852) · [liquid.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1806) · [LMX adapter: audio.lm2:5852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5852)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_374a0fbe4225cd5f).

  <a id="reading-method-capi_374a0fbe4225cd5f"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L5868)

  возвращает type фильтра на основе входной string

  **Форма вызова [`liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L5868):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_getopt_str2firfilt(input__str)
  ```

  **Реализация C:** [firdes.c:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-719)

  Источник: [firdes.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-718) · [liquid.h:2624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2624) · [LMX adapter: audio.lm2:5862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5862)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93ff9a21a6c7f69b).

  <a id="reading-method-capi_93ff9a21a6c7f69b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L5888)

  возвращает modulation_scheme на основе входной string

  **Форма вызова [`liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L5888):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_getopt_str2mod(input__str)
  ```

  **Реализация C:** [modem_utilities.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-109)

  Источник: [liquid.h:8804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8804) · [LMX adapter: audio.lm2:5882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5882) · [liquid.h:8805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8805) · [LMX adapter: audio.lm2:5882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5882)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e0ffe68b567a356).

  <a id="reading-method-capi_2e0ffe68b567a356"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L5878)

  возвращает type окна на основе входной string

  **Форма вызова [`liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L5878):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_getopt_str2window(input__str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает modulation_scheme на основе входной string

  </details>

  **Реализация C:** [windows.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-85)

  Источник: [windows.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-84) · [liquid.h:7892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7892) · [LMX adapter: audio.lm2:5872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5872)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab01adc107849e19).

  <a id="reading-method-capi_ab01adc107849e19"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L5838)

  определить, присутствуют ли все запрошенные ключевые слова в существующих ключевых словах, возвращает true, если каждое непустое ключевое слово в _requested также появляется в _existing как точное совпадение token, разделенного запятыми; пустой _requested считается подмножеством любого _existing (возвращает true)

  **Форма вызова [`liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L5838):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_keywords_subset(input__existing input__requested)
  ```

  **Реализация C:** [utility.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-81)

  Источник: [utility.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-75) · [liquid.h:11008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11008) · [LMX adapter: audio.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5829)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_144760aa3d4c9f93).

  <a id="reading-method-capi_144760aa3d4c9f93"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L27441)

  **Форма вызова [`liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L27441):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_libversion()
  ```

  <a id="worked-capi_9fc631ae4c8fdf35"></a>
  **Пример на LMX · `liquid_libversion`**

  Сохраним адрес, возвращённый `liquid_libversion`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char audio.dsp\liquid_dsp\liquid_libversion()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [libliquid.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=ru#line-37)

  Источник: [liquid.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-86) · [LMX adapter: audio.lm2:27436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27436)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9fc631ae4c8fdf35).

  <a id="reading-method-capi_9fc631ae4c8fdf35"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L27508)

  **Форма вызова [`liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L27508):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_libversion_number()
  ```

  **Реализация C:** [libliquid.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=ru#line-42)

  Источник: [liquid.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-87) · [LMX adapter: audio.lm2:27489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27489)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_39a0f53f6dcd0327).

  <a id="reading-method-capi_39a0f53f6dcd0327"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L18386)

  MODULE : утилита

  **Форма вызова [`liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L18386):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_malloc_copy(input__orig input__num input__size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выделить memory и скопировать из исходного места

  выделить memory и скопировать из исходного места

  </details>

  **Реализация C:** [memory.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-31)

  Источник: [memory.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=ru#line-27) · [liquid.h:10730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10730) · [LMX adapter: audio.lm2:18377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_920efc106c646f53).

  <a id="reading-method-capi_920efc106c646f53"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L31314)

  Вывести string bit на стандартный вывод

  **Форма вызова [`liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L31314):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_print_bitstring(input__x input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вывести string bit на стандартный вывод

  </details>

  **Реализация C:** [byte_utilities.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-151)

  Источник: [byte_utilities.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-150) · [liquid.h:10981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10981) · [LMX adapter: audio.lm2:31307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31307)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d8fc3344c86ae3e).

  <a id="reading-method-capi_2d8fc3344c86ae3e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_print_crc_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97f9520b3698b835)

  Распечатать компактный список существующих и доступных схем CRC.

  **Форма вызова `liquid_print_crc_schemes`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [crc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=ru#line-59)

  Источник: [liquid.h:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1711) · [Описание LMX: acoustic_liquid_dsp.lmx:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1742) · [liquid.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1712) · [Описание LMX: acoustic_liquid_dsp.lmx:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1742)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97f9520b3698b835).

  <a id="reading-method-capi_97f9520b3698b835"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\liquid_print_fec_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b43fe4f35a5fc51d)

  Распечатать компактный список существующих и доступных схем FEC.

  **Форма вызова `liquid_print_fec_schemes`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [fec.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=ru#line-68)

  Источник: [liquid.h:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1802) · [Описание LMX: acoustic_liquid_dsp.lmx:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1743) · [liquid.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1803) · [Описание LMX: acoustic_liquid_dsp.lmx:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1743)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b43fe4f35a5fc51d).

  <a id="reading-method-capi_b43fe4f35a5fc51d"></a>

  [По теме: Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

- [`audio.dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9fbf0659f08df5b)

  Распечатать компактный список существующих и доступных схем модуляции.

  **Форма вызова `liquid_print_modulation_schemes`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [modem_utilities.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=ru#line-122)

  Источник: [liquid.h:8801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8801) · [Описание LMX: acoustic_liquid_dsp.lmx:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1744) · [liquid.h:8802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8802) · [Описание LMX: acoustic_liquid_dsp.lmx:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9fbf0659f08df5b).

  <a id="reading-method-capi_b9fbf0659f08df5b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_print_windows`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03b36de7089a5633)

  Распечатать компактный список существующих и доступных оконных function.

  **Форма вызова `liquid_print_windows`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [windows.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-61)

  Источник: [liquid.h:7889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7889) · [Описание LMX: acoustic_liquid_dsp.lmx:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1745) · [liquid.h:7890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7890) · [Описание LMX: acoustic_liquid_dsp.lmx:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03b36de7089a5633).

  <a id="reading-method-capi_03b36de7089a5633"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L28602)

  определить лучший режим аппаратного ускорения во время выполнения до NULL для общей версии времени сборки. Например, CPU может поддерживать AVX2, но алгоритм может не иметь реализации для AVX2, и в этом случае liquid_runtime_detect() вернет следующий лучший вариант.

  **Форма вызова [`liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L28602):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_runtime_detect(input__impl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определить лучший режим аппаратного ускорения во время выполнения

  </details>

  **Реализация C:** [runtime.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-221)

  Источник: [runtime.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-220) · [liquid.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-217) · [LMX adapter: audio.lm2:28592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28592)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0e9746d1f39795c).

  <a id="reading-method-capi_f0e9746d1f39795c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L9637)

  проверьте, какие расширения инструкций поддерживаются в этой системе

  **Форма вызова [`liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L9637):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_runtime_supported(input__q)
  ```

  **Реализация C:** [runtime.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-209)

  Источник: [runtime.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=ru#line-208) · [liquid.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-141) · [LMX adapter: audio.lm2:9631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e358a2814e932dc).

  <a id="reading-method-capi_7e358a2814e932dc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L27517)

  компактный: создать и запустить таймер

  **Форма вызова [`liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L27517):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_tic()
  ```

  **Реализация C:** [timer.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-118)

  Источник: [liquid.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-615) · [LMX adapter: audio.lm2:27511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27511) · [liquid.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-616) · [LMX adapter: audio.lm2:27511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27511)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fb045e148ee9af88).

  <a id="reading-method-capi_fb045e148ee9af88"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L9475)

  создать и запустить таймер

  **Форма вызова [`liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L9475):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_timer_create(input__type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object liquid_timer

  </details>

  **Реализация C:** [timer.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-45)

  Источник: [timer.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-44) · [liquid.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-602) · [LMX adapter: audio.lm2:9468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ac6bae01b813280).

  <a id="reading-method-capi_9ac6bae01b813280"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9664)

  уничтожить таймер

  **Форма вызова [`liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9664):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_timer_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object liquid_timer

  </details>

  **Реализация C:** [timer.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-68)

  Источник: [timer.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-67) · [liquid.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-605) · [LMX adapter: audio.lm2:9658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9658)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b14c62558156b08).

  <a id="reading-method-capi_2b14c62558156b08"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L9670)

  сброс таймера

  **Форма вызова [`liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L9670):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_timer_tic(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object liquid_timer

  </details>

  **Реализация C:** [timer.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-75)

  Источник: [timer.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-74) · [liquid.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-608) · [LMX adapter: audio.lm2:9658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9658)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_efa312288cbc95f5).

  <a id="reading-method-capi_efa312288cbc95f5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L9648)

  получить время выполнения в секундах с момента последнего тика

  **Форма вызова [`liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L9648):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_timer_toc(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить время, прошедшее с момента 'tic' в секундах

  </details>

  **Реализация C:** [timer.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-89)

  Источник: [timer.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-88) · [liquid.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-611) · [LMX adapter: audio.lm2:9642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9642)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9ba38850d22c294).

  <a id="reading-method-capi_e9ba38850d22c294"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L9654)

  компактный: уничтожить таймер и получить время выполнения за секунды

  **Форма вызова [`liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L9654):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_toc(input__q)
  ```

  **Реализация C:** [timer.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-124)

  Источник: [timer.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=ru#line-123) · [liquid.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-618) · [LMX adapter: audio.lm2:9642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9642)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1c6b3882aa7736e0).

  <a id="reading-method-capi_1c6b3882aa7736e0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="example-capi_39a0f53f6dcd0327"></a>
### Пример на LMX · `liquid_libversion_number`

Версия liquid-dsp состоит из трёх чисел. В записи `0x010803` каждому из них отведён байт.

```lm2
LiquidMajorVersion:
    return: int
    run:
        version :int audio.dsp\liquid_dsp\liquid_libversion_number()
        return: version >> 16
```

Сдвиг на 16 разрядов оставляет старший номер 1. Так можно сравнивать выпуски 1.x, независимо от двух младших номеров.

[`liquid_libversion_number`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_39a0f53f6dcd0327) · [Исходные данные](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2#L41) · [Проверка вызова](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2#L53)

**Практические примеры**

- [Сглаживание тремя коэффициентами](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#scenario-more_science_three_tap_smoothing)
