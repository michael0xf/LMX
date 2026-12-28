# Спектральные преобразования

Спектральные преобразования — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

FFT переводит блок между временным и частотным представлениями. Анализаторы спектра накапливают оценки по последовательным блокам; спектрограмма и waterfall дополнительно связывают спектр со временем.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-transforms"></a>
## Спектральные преобразования

Преобразование сигналов и оценка их спектральных характеристик.


<a id="family-dsp-asgram"></a>
### Текстовое представление спектра

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft` | Число частотных отсчётов спектра и ширина строки ASCII. |
| `_x`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_ascii`, `_peakval`, `_peakfreq` | Выходная строка и значения пика: уровень в dB и нормированная частота. |
| `_ref`, `_div` | Опорный уровень и шаг шкалы ASCII в dB. |

- [`audio.dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5226)

  Отключить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5226):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_autoscale_disable(input__q)
  ```

  **Реализация C:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-137)

  Источник: [liquid.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2377) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_428ca2c7d43b819d).

  <a id="reading-method-capi_428ca2c7d43b819d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5232)

  Включить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5232):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_autoscale_enable(input__q)
  ```

  **Реализация C:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-130)

  Источник: [liquid.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2374) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e87d8b230d85c91d).

  <a id="reading-method-capi_e87d8b230d85c91d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5216)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5216):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_copy(input__q)
  ```

  **Реализация C:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-85)

  Источник: [liquid.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2365) · [LMX adapter: audio.lm2:5210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5210) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b753a3c055cb6de2).

  <a id="reading-method-capi_b753a3c055cb6de2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31026)

  Создайте object asgram размером _nfft.

  **Форма вызова [`asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31026):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_create(input__nfft)
  ```

  **Реализация C:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-54)

  Источник: [liquid.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2361) · [LMX adapter: audio.lm2:31020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31020) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:31020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31020)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f08c4af111f090c8).

  <a id="reading-method-capi_f08c4af111f090c8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5238)

  Уничтожить object asgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5238):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_destroy(input__q)
  ```

  **Реализация C:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-109)

  Источник: [liquid.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2368) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e80207c2cf98e1d9).

  <a id="reading-method-capi_e80207c2cf98e1d9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10065)

  Вычислить выходные данные спектральной периодограммы из текущего содержимого buffer и вернуть string символов ascii для отображения вместе с пиковым значением и его местоположением на частоте.

  **Форма вызова [`asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10065):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  **Реализация C:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-209)

  Источник: [liquid.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2412) · [LMX adapter: audio.lm2:10053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10053) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10053)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7fb065d737ce9a81).

  <a id="reading-method-capi_7fb065d737ce9a81"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5244)

  Вычислить выходные данные спектральной периодограммы на основе текущего содержимого buffer и вывести стандартный format на стандартный вывод.

  **Форма вызова [`asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5244):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_print(input__q)
  ```

  **Реализация C:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-279)

  Источник: [liquid.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2424) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3eefc1b52e9dd21d).

  <a id="reading-method-capi_3eefc1b52e9dd21d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L10048)

  Поместите один образец в object аграммы, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L10048):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_push(input__q input__x)
  ```

  **Реализация C:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-185)

  Источник: [liquid.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2396) · [LMX adapter: audio.lm2:10040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10040) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10040)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d98526aa7228682).

  <a id="reading-method-capi_5d98526aa7228682"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5250)

  Сброс внутреннего состояния object аграммы

  **Форма вызова [`asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5250):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_reset(input__q)
  ```

  **Реализация C:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-124)

  Источник: [liquid.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2371) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b7304ebb311c7b6).

  <a id="reading-method-capi_2b7304ebb311c7b6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10021)

  Установите символы дисплея 10 для выходной string, начиная с самого слабого и заканчивая самым сильным.

  **Форма вызова [`asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10021):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_set_display(input__q input__ascii)
  ```

  **Реализация C:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-166)

  Источник: [liquid.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2389) · [LMX adapter: audio.lm2:10013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10013) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10013)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5ea3bd5455f81e3).

  <a id="reading-method-capi_c5ea3bd5455f81e3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10035)

  Установите масштаб и offset спектрограммы в формате dB для целей отображения.

  **Форма вызова [`asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10035):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_set_scale(input__q input__ref input__div)
  ```

  **Реализация C:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-147)

  Источник: [liquid.h:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2380) · [LMX adapter: audio.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10026) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10026)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8fa44d6ad9781d3).

  <a id="reading-method-capi_f8fa44d6ad9781d3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L10080)

  Запишите блок образцов в object asgram, выполняя внутренние преобразования по мере необходимости.

  **Форма вызова [`asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L10080):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-196)

  Источник: [liquid.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2403) · [LMX adapter: audio.lm2:10070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10070) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10070)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d6c880f55645ce2).

  <a id="reading-method-capi_0d6c880f55645ce2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5271)

  Отключить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5271):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_autoscale_disable(input__q)
  ```

  **Реализация C:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-137)

  Источник: [liquid.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2377) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1dbb708d3c61d4ad).

  <a id="reading-method-capi_1dbb708d3c61d4ad"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5277)

  Включить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5277):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_autoscale_enable(input__q)
  ```

  **Реализация C:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-130)

  Источник: [liquid.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2374) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa0ea775c6fbf8b8).

  <a id="reading-method-capi_aa0ea775c6fbf8b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5261)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5261):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_copy(input__q)
  ```

  <a id="worked-capi_e7d30974669dabfa"></a>
  **Пример на LMX · `asgramf_copy`**

  Соберём входные данные для `asgramf_copy` в одном описании метода.

  ```lm2
  ReadAsgramfCopy:
      _q :audio.dsp\liquid_dsp\asgramf
      return: audio.dsp\liquid_dsp\asgramf
      run:
          return: audio.dsp\liquid_dsp\asgramf_copy(_q)
  ```

  При вызове `run` получим значение типа `asgramf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-85)

  Источник: [liquid.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2365) · [LMX adapter: audio.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5255) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5255)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7d30974669dabfa).

  <a id="reading-method-capi_e7d30974669dabfa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L31036)

  Создайте object asgram размером _nfft.

  **Форма вызова [`asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L31036):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_create(input__nfft)
  ```

  **Реализация C:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-54)

  Источник: [liquid.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2361) · [LMX adapter: audio.lm2:31030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31030) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:31030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31030)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41d6a48860aaa795).

  <a id="reading-method-capi_41d6a48860aaa795"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5283)

  Уничтожить object asgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5283):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_destroy(input__q)
  ```

  **Реализация C:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-109)

  Источник: [liquid.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2368) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33693d269813584e).

  <a id="reading-method-capi_33693d269813584e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10137)

  Вычислить выходные данные спектральной периодограммы из текущего содержимого buffer и вернуть string символов ascii для отображения вместе с пиковым значением и его местоположением на частоте.

  **Форма вызова [`asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10137):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  **Реализация C:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-209)

  Источник: [liquid.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2412) · [LMX adapter: audio.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10125) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71b362e6ab8bc7bf).

  <a id="reading-method-capi_71b362e6ab8bc7bf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5289)

  Вычислить выходные данные спектральной периодограммы на основе текущего содержимого buffer и вывести стандартный format на стандартный вывод.

  **Форма вызова [`asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5289):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_print(input__q)
  ```

  **Реализация C:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-279)

  Источник: [liquid.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2424) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55d8a1a693c52e28).

  <a id="reading-method-capi_55d8a1a693c52e28"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L10106)

  Поместите один образец в object аграммы, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L10106):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_push(input__q input__x)
  ```

  **Реализация C:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-185)

  Источник: [liquid.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2396) · [LMX adapter: audio.lm2:10098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10098) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10098)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac7ae770b40a648c).

  <a id="reading-method-capi_ac7ae770b40a648c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5295)

  Сброс внутреннего состояния object аграммы

  **Форма вызова [`asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5295):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_reset(input__q)
  ```

  **Реализация C:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-124)

  Источник: [liquid.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2371) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5265)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a0b89ff3962357b).

  <a id="reading-method-capi_9a0b89ff3962357b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10093)

  Установите символы дисплея 10 для выходной string, начиная с самого слабого и заканчивая самым сильным.

  **Форма вызова [`asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10093):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_set_display(input__q input__ascii)
  ```

  **Реализация C:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-166)

  Источник: [liquid.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2389) · [LMX adapter: audio.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10085) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10085)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_105a320a62faabf4).

  <a id="reading-method-capi_105a320a62faabf4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10120)

  Установите масштаб и offset спектрограммы в формате dB для целей отображения.

  **Форма вызова [`asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10120):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_set_scale(input__q input__ref input__div)
  ```

  **Реализация C:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-147)

  Источник: [liquid.h:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2380) · [LMX adapter: audio.lm2:10111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10111) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10111)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7b565ca63f1608c0).

  <a id="reading-method-capi_7b565ca63f1608c0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L10152)

  Запишите блок образцов в object asgram, выполняя внутренние преобразования по мере необходимости.

  **Форма вызова [`asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L10152):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_write(input__q input__x input__n)
  ```

  **Реализация C:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-196)

  Источник: [liquid.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2403) · [LMX adapter: audio.lm2:10142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10142) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10142)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50bb99f50c28e0e2).

  <a id="reading-method-capi_50bb99f50c28e0e2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-fft"></a>
### Преобразование Fourier

| Аргументы | Назначение и использование |
| --- | --- |
| `_p` | Подготовленный план FFT, сохраняемый между вычислениями. |
| `_n`, `_x`, `_y` | Длина преобразования и входной/выходной массивы соответствующего типа. |
| `_dir`, `_type`, `_flags` | Направление FFT либо тип вещественного преобразования и флаги планирования. |

- [`audio.dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L25378)

  **Форма вызова [`fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L25378):**

  ```lm2
  audio.dsp\liquid_dsp\fft_create_plan(input__n input__x input__y input__dir input__flags)
  ```

  **Реализация C:** [fft_common.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-123)

  Источник: [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:25366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25366)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2513b37350325117).

  <a id="reading-method-capi_2513b37350325117"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L25112)

  **Форма вызова [`fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L25112):**

  ```lm2
  audio.dsp\liquid_dsp\fft_create_plan_r2r_1d(input__n input__x input__y input__type input__flags)
  ```

  **Реализация C:** [fft_r2r_1d.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_r2r_1d.proto.c&lang=ru#line-38)

  Источник: [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:25100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25100)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_422888000bf8748f).

  <a id="reading-method-capi_422888000bf8748f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L6971)

  Уничтожить преобразование и освободить всю внутренне выделенную memory.

  **Форма вызова [`fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L6971):**

  ```lm2
  audio.dsp\liquid_dsp\fft_destroy_plan(input__p)
  ```

  **Реализация C:** [fft_common.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2112) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6965) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bee5b53a0ec3e23).

  <a id="reading-method-capi_5bee5b53a0ec3e23"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L6977)

  Запустите преобразование в назначенном input buffer и запишите результат в назначенный output buffer.

  **Форма вызова [`fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L6977):**

  ```lm2
  audio.dsp\liquid_dsp\fft_execute(input__p)
  ```

  <a id="worked-capi_7f706b2572b7504a"></a>
  **Пример на LMX · `fft_execute`**

  Сверим ответ `fft_execute` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\fft_execute(_p), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [fft_common.proto.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-291)

  Источник: [liquid.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2120) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6965) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f706b2572b7504a).

  <a id="reading-method-capi_7f706b2572b7504a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L28456)

  Освободите одномерный array, выделенный fft_malloc.

  **Форма вызова [`fft_free`](../../docs/core_catalog/bindings/audio.lm2#L28456):**

  ```lm2
  audio.dsp\liquid_dsp\fft_free(input__x)
  ```

  **Реализация C:** [fft_common.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-112)

  Источник: [liquid.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2084) · [LMX adapter: audio.lm2:28451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28451) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:28451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28451)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d0d630a56837f614).

  <a id="reading-method-capi_d0d630a56837f614"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30972)

  Выделите одномерный array, аналогичный обычному malloc. Реализация может внутренне выравнивать выделенную memory для поддержки некоторых оптимизаций. Используйте результат в качестве argument входного или выходного array для одного из method fft_create*. Как и в случае с обычным malloc, результат должен быть приведен к правильному type. memory, выделенная этой function, должна быть освобождена fft_free, а не обычным свободным.

  **Форма вызова [`fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30972):**

  ```lm2
  audio.dsp\liquid_dsp\fft_malloc(input__n)
  ```

  **Реализация C:** [fft_common.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-105)

  Источник: [liquid.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2074) · [LMX adapter: audio.lm2:30964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30964) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:30964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30964)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f7374fe37ea5957).

  <a id="reading-method-capi_5f7374fe37ea5957"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L6984)

  Вывести план преобразования и внутреннюю стратегию на стандартный вывод. Сюда входит информация о стратегии вычисления больших преобразований со многими простыми множителями или с большими простыми множителями.

  **Форма вызова [`fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L6984):**

  ```lm2
  audio.dsp\liquid_dsp\fft_print_plan(input__p)
  ```

  **Реализация C:** [fft_common.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-203)

  Источник: [liquid.h:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2115) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6965) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0035b709d6aa36fb).

  <a id="reading-method-capi_0035b709d6aa36fb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L25128)

  Выполнить n-точечный реальный одномерный план распределения FFT внутри _nfft : размер fft

  **Форма вызова [`fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L25128):**

  ```lm2
  audio.dsp\liquid_dsp\fft_r2r_1d_run(input__n input__x input__y input__type input__flags)
  ```

  **Реализация C:** [fft_common.proto.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-326)

  Источник: [liquid.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2136) · [LMX adapter: audio.lm2:25116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25116) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:25116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25116)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d72c5790164a3ce9).

  <a id="reading-method-capi_d72c5790164a3ce9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L25394)

  Выполнить внутренний план распределения n-точек FFT _nfft : размер fft

  **Форма вызова [`fft_run`](../../docs/core_catalog/bindings/audio.lm2#L25394):**

  ```lm2
  audio.dsp\liquid_dsp\fft_run(input__n input__x input__y input__dir input__flags)
  ```

  **Реализация C:** [fft_common.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-303)

  Источник: [liquid.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2124) · [LMX adapter: audio.lm2:25382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25382) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:25382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25382)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50517e5f08d2ce7b).

  <a id="reading-method-capi_50517e5f08d2ce7b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L21105)

  Выполните сдвиг _n-точки FFT за время O(n) и memory O(1).

  **Форма вызова [`fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L21105):**

  ```lm2
  audio.dsp\liquid_dsp\fft_shift(input__x input__n)
  ```

  **Реализация C:** [fft_common.proto.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-344)

  Источник: [liquid.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2148) · [LMX adapter: audio.lm2:21097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21097) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:21097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21097)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03287751a1c2f0f6).

  <a id="reading-method-capi_03287751a1c2f0f6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L27503)

  Если вы используете библиотеку fftw (и не переопределены в конфигурации), очистите постоянные данные планировщика. Это необходимо делать вне каких-либо method, поскольку fftw использует *статическую memory* в своем планировщике, которую невозможно очистить, если какая-либо другая function или method в вызывающем процессе создает или использует план fftw.

  **Форма вызова [`liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L27503):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_fftwf_cleanup_wrapper()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  очистить memory статического плана fftw

  </details>

  **Реализация C:** [fft_utilities.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=ru#line-34)

  Источник: [fft_utilities.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=ru#line-33) · [liquid.h:2157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2157) · [LMX adapter: audio.lm2:27489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27489)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7068feb76556d86d).

  <a id="reading-method-capi_7068feb76556d86d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-fftfilt"></a>
### Блочная фильтрация через FFT

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_x`, `_y`, `_n` | Блоки входа и выхода по `_n` отсчётов; `_n` выбирается при создании FFT-фильтра. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio.dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6842)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6842):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_copy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-101)

  Источник: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3830) · [LMX adapter: audio.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6836) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6836)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e693d1b0bd2e33e).

  <a id="reading-method-capi_0e693d1b0bd2e33e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21494)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21494):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_create(input__h input__h_len input__n)
  ```

  **Реализация C:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-53)

  Источник: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3822) · [LMX adapter: audio.lm2:21485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21485) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:21485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21485)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ff90db47df193bc).

  <a id="reading-method-capi_1ff90db47df193bc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6852)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6852):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_destroy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3833) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6846) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22adffb204c33061).

  <a id="reading-method-capi_22adffb204c33061"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12201)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12201):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-194)

  Источник: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3850) · [LMX adapter: audio.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12191) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12191)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d748158db96e3c69).

  <a id="reading-method-capi_d748158db96e3c69"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6874)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6874):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_e3b5ffac48ce8642"></a>
  **Пример на LMX · `fftfilt_cccf_get_length`**

  Сравним результат `fftfilt_cccf_get_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\fftfilt_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-257)

  Источник: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3860) · [LMX adapter: audio.lm2:6868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6868) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e3b5ffac48ce8642).

  <a id="reading-method-capi_e3b5ffac48ce8642"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12186)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12186):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3846) · [LMX adapter: audio.lm2:12178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12178) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:12178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_02c6d247dd9c2064).

  <a id="reading-method-capi_02c6d247dd9c2064"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6858)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6858):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_print(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-161)

  Источник: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3839) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6846) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb0c7d6ffa5bad38).

  <a id="reading-method-capi_bb0c7d6ffa5bad38"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6864)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6864):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_reset(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-150)

  Источник: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3836) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6846) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f22d6884c775a3f3).

  <a id="reading-method-capi_f22d6884c775a3f3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12173)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12173):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3842) · [LMX adapter: audio.lm2:12165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12165) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:12165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12165)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4edc6f91eeb8cc7).

  <a id="reading-method-capi_f4edc6f91eeb8cc7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6885)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6885):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_copy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-101)

  Источник: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3830) · [LMX adapter: audio.lm2:6879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6879) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6879)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_191644aafb0dd948).

  <a id="reading-method-capi_191644aafb0dd948"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19795)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19795):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_create(input__h input__h_len input__n)
  ```

  **Реализация C:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-53)

  Источник: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3822) · [LMX adapter: audio.lm2:19786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19786) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:19786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19786)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38c0ac07bf77ac4c).

  <a id="reading-method-capi_38c0ac07bf77ac4c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6895)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6895):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_destroy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3833) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6889) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6889)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c6f76b87cf4c0f5).

  <a id="reading-method-capi_5c6f76b87cf4c0f5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12242)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12242):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-194)

  Источник: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3850) · [LMX adapter: audio.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12232) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12232)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29e05594493185c1).

  <a id="reading-method-capi_29e05594493185c1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6917)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6917):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_get_length(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-257)

  Источник: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3860) · [LMX adapter: audio.lm2:6911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6911) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6911)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8cf413be09735cc9).

  <a id="reading-method-capi_8cf413be09735cc9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12227)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12227):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3846) · [LMX adapter: audio.lm2:12219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12219) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:12219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12219)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e480641e0979e526).

  <a id="reading-method-capi_e480641e0979e526"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6901)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6901):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_print(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-161)

  Источник: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3839) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6889) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6889)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e05f5eaf7360bc8b).

  <a id="reading-method-capi_e05f5eaf7360bc8b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6907)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6907):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_reset(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-150)

  Источник: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3836) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6889) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6889)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_52218d85651defdb).

  <a id="reading-method-capi_52218d85651defdb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12214)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12214):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3842) · [LMX adapter: audio.lm2:12206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12206) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:12206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12206)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5b20502e0dca4f85).

  <a id="reading-method-capi_5b20502e0dca4f85"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6928)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6928):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_copy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-101)

  Источник: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3830) · [LMX adapter: audio.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6922) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6922)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f6b286de282662a).

  <a id="reading-method-capi_7f6b286de282662a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19808)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19808):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_create(input__h input__h_len input__n)
  ```

  **Реализация C:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-53)

  Источник: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3822) · [LMX adapter: audio.lm2:19799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19799) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:19799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19799)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b1a715e55c4b3205).

  <a id="reading-method-capi_b1a715e55c4b3205"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6938)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6938):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_destroy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3833) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6932) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6932)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ff0d2e679deab40).

  <a id="reading-method-capi_9ff0d2e679deab40"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12283)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12283):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-194)

  Источник: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3850) · [LMX adapter: audio.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12273) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12273)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d7c095d63f01d121).

  <a id="reading-method-capi_d7c095d63f01d121"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6960)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6960):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_get_length(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-257)

  Источник: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3860) · [LMX adapter: audio.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6954) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6954)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46dfce3a324c4bdc).

  <a id="reading-method-capi_46dfce3a324c4bdc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12268)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12268):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3846) · [LMX adapter: audio.lm2:12260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12260) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:12260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12260)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d78d57271357559d).

  <a id="reading-method-capi_d78d57271357559d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6944)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6944):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_print(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-161)

  Источник: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3839) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6932) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6932)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87d0d504389c96c5).

  <a id="reading-method-capi_87d0d504389c96c5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6950)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6950):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_reset(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-150)

  Источник: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3836) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6932) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6932)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc2ca9a46b1c7709).

  <a id="reading-method-capi_cc2ca9a46b1c7709"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12255)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12255):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3842) · [LMX adapter: audio.lm2:12247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12247) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:12247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12247)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c19a843cd2173d8f).

  <a id="reading-method-capi_c19a843cd2173d8f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-spgram"></a>
### Оценка спектра

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | Размер FFT, длина окна, шаг между спектрами в отсчётах и тип окна. |
| `_x`, `_n` | Входные отсчёты и число отсчётов блока. |
| `_psd` | Массив из `_nfft` значений спектральной плотности; `get_psd` выдаёт dB, `get_psd_mag` — линейные значения. |
| `_alpha` | Коэффициент накопления/сглаживания спектральной оценки. |
| `_freq`, `_rate` | Центральная частота и частота дискретизации для подписей шкалы. |
| `_filename` | Параметры вывода спектрограммы: имя файла, команды оформления, размер изображения и число сохраняемых временных срезов. |

- [`audio.dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29401)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29401):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_clear(input__q)
  ```

  **Реализация C:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-230)

  Источник: [liquid.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2215) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01d57ca092fc6f0e).

  <a id="reading-method-capi_01d57ca092fc6f0e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29379)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29379):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_copy(input__q)
  ```

  **Реализация C:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-172)

  Источник: [liquid.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2209) · [LMX adapter: audio.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29372) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3db74b34e02afc3).

  <a id="reading-method-capi_c3db74b34e02afc3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24856)

  Создать object spgram, полностью определенный

  **Форма вызова [`spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24856):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  **Реализация C:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-80)

  Источник: [liquid.h:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2193) · [LMX adapter: audio.lm2:24845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24845) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:24845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24845)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dea34966cf4c1cf8).

  <a id="reading-method-capi_dea34966cf4c1cf8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31047)

  Создайте object программы по умолчанию определенного размера преобразования, используя окно Кайзера-Бесселя (LIQUID_WINDOW_KAISER), длину окна, равную _nfft/2, и задержку _nfft/4.

  **Форма вызова [`spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31047):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_create_default(input__nfft)
  ```

  **Реализация C:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2203) · [LMX adapter: audio.lm2:31040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31040) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:31040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31040)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce1b2f962390313e).

  <a id="reading-method-capi_ce1b2f962390313e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29408)

  Уничтожить object spgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29408):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_destroy(input__q)
  ```

  **Реализация C:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-210)

  Источник: [liquid.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2212) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8532e3db225085b8).

  <a id="reading-method-capi_8532e3db225085b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25486)

  Оцените спектр входного сигнала (для удобства создайте временный object).

  **Форма вызова [`spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25486):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  **Реализация C:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-545)

  Источник: [liquid.h:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2322) · [LMX adapter: audio.lm2:25474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25474) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:25474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25474)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d980392f7cd8ddf1).

  <a id="reading-method-capi_d980392f7cd8ddf1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23343)

  Экспортировать отдельный файл gnuplot для построения выходного спектра, возвращая 0 в случае успеха и все, кроме 0 в случае неудачи.

  **Форма вызова [`spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23343):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_export_gnuplot(input__q input__filename)
  ```

  **Реализация C:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-486)

  Источник: [liquid.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2315) · [LMX adapter: audio.lm2:23334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23334) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23334)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72dc37234e9c51ce).

  <a id="reading-method-capi_72dc37234e9c51ce"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29390)

  Получите полосу пропускания фильтра для накопления независимых выходных значений квадрата величины преобразования.

  **Форма вызова [`spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29390):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_alpha(input__q)
  ```

  **Реализация C:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-363)

  Источник: [liquid.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2243) · [LMX adapter: audio.lm2:29383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29383) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29383)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71e4e72d4346e5a4).

  <a id="reading-method-capi_71e4e72d4346e5a4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29441)

  Получить задержку между преобразованиями

  **Форма вызова [`spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29441):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_delay(input__q)
  ```

  **Реализация C:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-327)

  Источник: [liquid.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2267) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29434) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_105a9e4bfe694543).

  <a id="reading-method-capi_105a9e4bfe694543"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29448)

  Получить размер преобразования (FFT)

  **Форма вызова [`spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29448):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_nfft(input__q)
  ```

  **Реализация C:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-315)

  Источник: [liquid.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2261) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29434) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac8b3f0fbd33c658).

  <a id="reading-method-capi_ac8b3f0fbd33c658"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29466)

  Получить количество образцов, обработанных с момента сброса

  **Форма вызова [`spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29466):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_samples(input__q)
  ```

  **Реализация C:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-339)

  Источник: [liquid.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2273) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29459) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29459)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3ca41acb082e711).

  <a id="reading-method-capi_c3ca41acb082e711"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29473)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29473):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_samples_total(input__q)
  ```

  **Реализация C:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-345)

  Источник: [liquid.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2276) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29459) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29459)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d2bfac8ac4004515).

  <a id="reading-method-capi_d2bfac8ac4004515"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29480)

  Получить количество преобразований, обработанных с момента сброса

  **Форма вызова [`spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29480):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_transforms(input__q)
  ```

  **Реализация C:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-351)

  Источник: [liquid.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2279) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29459) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29459)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_738742fffe75dc10).

  <a id="reading-method-capi_738742fffe75dc10"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29487)

  Получить количество преобразований, обработанных с момента создания object.

  **Форма вызова [`spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29487):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_transforms_total(input__q)
  ```

  **Реализация C:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-357)

  Источник: [liquid.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2282) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29459) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29459)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06d58b8ae5e4f00c).

  <a id="reading-method-capi_06d58b8ae5e4f00c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23411)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT в dB) из текущего содержимого buffer

  **Форма вызова [`spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23411):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_psd(input__q input__psd)
  ```

  **Реализация C:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-468)

  Источник: [liquid.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2308) · [LMX adapter: audio.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23403) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebf4d6bb821cb066).

  <a id="reading-method-capi_ebf4d6bb821cb066"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23418)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT, линейные) из текущего содержимого buffer

  **Форма вызова [`spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23418):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_psd_mag(input__q input__psd)
  ```

  **Реализация C:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-448)

  Источник: [liquid.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2301) · [LMX adapter: audio.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23403) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21e764c6d4d6474c).

  <a id="reading-method-capi_21e764c6d4d6474c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29455)

  Получить длину входного окна сужения

  **Форма вызова [`spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29455):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_window_len(input__q)
  ```

  **Реализация C:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-321)

  Источник: [liquid.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2264) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29434) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c61636140911f9d2).

  <a id="reading-method-capi_c61636140911f9d2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29415)

  Получите type окна, используемый для спектральной оценки

  **Форма вызова [`spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29415):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_wtype(input__q)
  ```

  **Реализация C:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-333)

  Источник: [liquid.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2270) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d232447288faaee).

  <a id="reading-method-capi_5d232447288faaee"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29422)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29422):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_print(input__q)
  ```

  **Реализация C:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-264)

  Источник: [liquid.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2222) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e77db3457087312).

  <a id="reading-method-capi_8e77db3457087312"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23398)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23398):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_push(input__q input__x)
  ```

  **Реализация C:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-371)

  Источник: [liquid.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2285) · [LMX adapter: audio.lm2:23390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23390) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70773bad459c7c97).

  <a id="reading-method-capi_70773bad459c7c97"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29430)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29430):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_reset(input__q)
  ```

  **Реализация C:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-249)

  Источник: [liquid.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2218) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3c15f587737a1bb).

  <a id="reading-method-capi_d3c15f587737a1bb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23359)

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины.

  **Форма вызова [`spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23359):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_alpha(input__q input__alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины. Это используется для вычисления средней по времени выходной спектральной плотности мощности. Значение _alpha определяет, как оценка спектра мощности накапливается при преобразованиях, и может варьироваться от 0 до 1, а в особом случае -1 накапливается бесконечно. Установка для _alpha значения 0 минимизирует пропускную способность, и оценка PSD никогда не будет обновляться. Установка _alpha в 1 заставляет object всегда использовать самую последнюю спектральную оценку. Установка _alpha на -1 — это особый случай, позволяющий включить бесконечное спектральное накопление.

  </details>

  **Реализация C:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-272)

  Источник: [liquid.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2225) · [LMX adapter: audio.lm2:23348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23348) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23348)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3a778247cd285bf).

  <a id="reading-method-capi_c3a778247cd285bf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23372)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23372):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_freq(input__q input__freq)
  ```

  **Реализация C:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-295)

  Источник: [liquid.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2247) · [LMX adapter: audio.lm2:23363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23363) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c365f3b5274c71ef).

  <a id="reading-method-capi_c365f3b5274c71ef"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23385)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23385):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-303)

  Источник: [liquid.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2254) · [LMX adapter: audio.lm2:23376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23376) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23376)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eefc709c9c0c327a).

  <a id="reading-method-capi_eefc709c9c0c327a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23433)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23433):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-396)

  Источник: [liquid.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2292) · [LMX adapter: audio.lm2:23423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23423) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23423)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66e9ab499b3a4d64).

  <a id="reading-method-capi_66e9ab499b3a4d64"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29521)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29521):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_clear(input__q)
  ```

  **Реализация C:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-230)

  Источник: [liquid.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2215) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_53d1cdeaef07da21).

  <a id="reading-method-capi_53d1cdeaef07da21"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29499)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29499):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_copy(input__q)
  ```

  **Реализация C:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-172)

  Источник: [liquid.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2209) · [LMX adapter: audio.lm2:29492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29492) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29492)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b1256c0474952b6).

  <a id="reading-method-capi_1b1256c0474952b6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L24871)

  Создать object spgram, полностью определенный

  **Форма вызова [`spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L24871):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  **Реализация C:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-80)

  Источник: [liquid.h:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2193) · [LMX adapter: audio.lm2:24860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24860) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:24860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24860)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6acc08ab12bbddf9).

  <a id="reading-method-capi_6acc08ab12bbddf9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31058)

  Создайте object программы по умолчанию определенного размера преобразования, используя окно Кайзера-Бесселя (LIQUID_WINDOW_KAISER), длину окна, равную _nfft/2, и задержку _nfft/4.

  **Форма вызова [`spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31058):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_create_default(input__nfft)
  ```

  **Реализация C:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2203) · [LMX adapter: audio.lm2:31051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31051) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:31051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31051)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a684c954ce9e4092).

  <a id="reading-method-capi_a684c954ce9e4092"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29528)

  Уничтожить object spgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29528):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_destroy(input__q)
  ```

  **Реализация C:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-210)

  Источник: [liquid.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2212) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb214a5523814c2b).

  <a id="reading-method-capi_cb214a5523814c2b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25236)

  Оцените спектр входного сигнала (для удобства создайте временный object).

  **Форма вызова [`spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25236):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  **Реализация C:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-545)

  Источник: [liquid.h:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2322) · [LMX adapter: audio.lm2:25224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25224) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:25224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25224)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_91f2271cdd6c93ce).

  <a id="reading-method-capi_91f2271cdd6c93ce"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23447)

  Экспортировать отдельный файл gnuplot для построения выходного спектра, возвращая 0 в случае успеха и все, кроме 0 в случае неудачи.

  **Форма вызова [`spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23447):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_export_gnuplot(input__q input__filename)
  ```

  **Реализация C:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-486)

  Источник: [liquid.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2315) · [LMX adapter: audio.lm2:23438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23438) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23438)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_459277fc7615c63f).

  <a id="reading-method-capi_459277fc7615c63f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29510)

  Получите полосу пропускания фильтра для накопления независимых выходных значений квадрата величины преобразования.

  **Форма вызова [`spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29510):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_alpha(input__q)
  ```

  **Реализация C:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-363)

  Источник: [liquid.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2243) · [LMX adapter: audio.lm2:29503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29503) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29503)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9283bb64ec8399eb).

  <a id="reading-method-capi_9283bb64ec8399eb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29561)

  Получить задержку между преобразованиями

  **Форма вызова [`spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29561):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_delay(input__q)
  ```

  **Реализация C:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-327)

  Источник: [liquid.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2267) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29554) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29554)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c6d9e893d51a0dd5).

  <a id="reading-method-capi_c6d9e893d51a0dd5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29568)

  Получить размер преобразования (FFT)

  **Форма вызова [`spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29568):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_nfft(input__q)
  ```

  **Реализация C:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-315)

  Источник: [liquid.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2261) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29554) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29554)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5814761dd73f879d).

  <a id="reading-method-capi_5814761dd73f879d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29586)

  Получить количество образцов, обработанных с момента сброса

  **Форма вызова [`spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29586):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_samples(input__q)
  ```

  **Реализация C:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-339)

  Источник: [liquid.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2273) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29579) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29579)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_294db714bd6a5ab8).

  <a id="reading-method-capi_294db714bd6a5ab8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29593)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29593):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_samples_total(input__q)
  ```

  **Реализация C:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-345)

  Источник: [liquid.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2276) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29579) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29579)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f8918569d6a5d42).

  <a id="reading-method-capi_3f8918569d6a5d42"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29600)

  Получить количество преобразований, обработанных с момента сброса

  **Форма вызова [`spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29600):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_transforms(input__q)
  ```

  **Реализация C:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-351)

  Источник: [liquid.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2279) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29579) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29579)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_336cdba750ba0491).

  <a id="reading-method-capi_336cdba750ba0491"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29607)

  Получить количество преобразований, обработанных с момента создания object.

  **Форма вызова [`spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29607):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_transforms_total(input__q)
  ```

  **Реализация C:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-357)

  Источник: [liquid.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2282) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29579) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29579)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf5488adb2045ef0).

  <a id="reading-method-capi_bf5488adb2045ef0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23514)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT в dB) из текущего содержимого buffer

  **Форма вызова [`spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23514):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_psd(input__q input__psd)
  ```

  **Реализация C:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-468)

  Источник: [liquid.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2308) · [LMX adapter: audio.lm2:23506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23506) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23506)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da20570aab48b5b7).

  <a id="reading-method-capi_da20570aab48b5b7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23521)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT, линейные) из текущего содержимого buffer

  **Форма вызова [`spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23521):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_psd_mag(input__q input__psd)
  ```

  **Реализация C:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-448)

  Источник: [liquid.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2301) · [LMX adapter: audio.lm2:23506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23506) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23506)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a255ad34aef6236b).

  <a id="reading-method-capi_a255ad34aef6236b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29575)

  Получить длину входного окна сужения

  **Форма вызова [`spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29575):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_window_len(input__q)
  ```

  <a id="worked-capi_38f904b866f1a039"></a>
  **Пример на LMX · `spgramf_get_window_len`**

  Сравним результат `spgramf_get_window_len` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\spgramf_get_window_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-321)

  Источник: [liquid.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2264) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29554) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29554)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38f904b866f1a039).

  <a id="reading-method-capi_38f904b866f1a039"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29535)

  Получите type окна, используемый для спектральной оценки

  **Форма вызова [`spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29535):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_wtype(input__q)
  ```

  **Реализация C:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-333)

  Источник: [liquid.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2270) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2cc43138e901210).

  <a id="reading-method-capi_a2cc43138e901210"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L29542)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L29542):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_print(input__q)
  ```

  **Реализация C:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-264)

  Источник: [liquid.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2222) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d811b1361521ba0b).

  <a id="reading-method-capi_d811b1361521ba0b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L23501)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L23501):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_push(input__q input__x)
  ```

  **Реализация C:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-371)

  Источник: [liquid.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2285) · [LMX adapter: audio.lm2:23493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23493) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23493)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_404d8977051f863e).

  <a id="reading-method-capi_404d8977051f863e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29550)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29550):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_reset(input__q)
  ```

  **Реализация C:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-249)

  Источник: [liquid.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2218) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29514)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f38accd45df14b92).

  <a id="reading-method-capi_f38accd45df14b92"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23463)

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины.

  **Форма вызова [`spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23463):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_alpha(input__q input__alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины. Это используется для вычисления средней по времени выходной спектральной плотности мощности. Значение _alpha определяет, как оценка спектра мощности накапливается при преобразованиях, и может варьироваться от 0 до 1, а в особом случае -1 накапливается бесконечно. Установка для _alpha значения 0 минимизирует пропускную способность, и оценка PSD никогда не будет обновляться. Установка _alpha в 1 заставляет object всегда использовать самую последнюю спектральную оценку. Установка _alpha на -1 — это особый случай, позволяющий включить бесконечное спектральное накопление.

  </details>

  **Реализация C:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-272)

  Источник: [liquid.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2225) · [LMX adapter: audio.lm2:23452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23452) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23452)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72c7d99a481faf59).

  <a id="reading-method-capi_72c7d99a481faf59"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23476)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23476):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_freq(input__q input__freq)
  ```

  **Реализация C:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-295)

  Источник: [liquid.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2247) · [LMX adapter: audio.lm2:23467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23467) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23467)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff9e4e38d4ea72a1).

  <a id="reading-method-capi_ff9e4e38d4ea72a1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23489)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23489):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-303)

  Источник: [liquid.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2254) · [LMX adapter: audio.lm2:23480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23480) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23480)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b8a2ca2345f2cf1).

  <a id="reading-method-capi_3b8a2ca2345f2cf1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L23536)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L23536):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_write(input__q input__x input__n)
  ```

  **Реализация C:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-396)

  Источник: [liquid.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2292) · [LMX adapter: audio.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23526) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23526)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_00b87f64af54de08).

  <a id="reading-method-capi_00b87f64af54de08"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-spwaterfall"></a>
### Спектр во времени

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | Размер FFT, длина окна, шаг между спектрами в отсчётах и тип окна. |
| `_x`, `_n` | Входные отсчёты и число отсчётов блока. |
| `_freq`, `_rate` | Центральная частота и частота дискретизации для подписей шкалы. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Параметры вывода спектрограммы: имя файла, команды оформления, размер изображения и число сохраняемых временных срезов. |

- [`audio.dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29638)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29638):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_clear(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-178)

  Источник: [liquid.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2480) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa695aa70faf842e).

  <a id="reading-method-capi_aa695aa70faf842e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29618)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29618):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_copy(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-134)

  Источник: [liquid.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2474) · [LMX adapter: audio.lm2:29612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29612) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29612)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db966a30738ee074).

  <a id="reading-method-capi_db966a30738ee074"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24888)

  Создать object spwaterfall, полностью определенный

  **Форма вызова [`spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24888):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  **Реализация C:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-73)

  Источник: [liquid.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2456) · [LMX adapter: audio.lm2:24876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24876) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:24876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24876)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe1ba1d2fa0d30f1).

  <a id="reading-method-capi_fe1ba1d2fa0d30f1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31005)

  Создать object spwaterfall по умолчанию (окно Кайзера-Бесселя)

  **Форма вызова [`spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31005):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_create_default(input__nfft input__time)
  ```

  **Реализация C:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-122)

  Источник: [liquid.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2468) · [LMX adapter: audio.lm2:30998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30998) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:30998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30998)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a9451a6cc887e07).

  <a id="reading-method-capi_0a9451a6cc887e07"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29644)

  Уничтожить object spwaterfall, освободив всю внутренне выделенную memory.

  **Форма вызова [`spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29644):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_destroy(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2477) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df5458cd22320585).

  <a id="reading-method-capi_df5458cd22320585"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L23549)

  Экспорт набора файлов для печати

  **Форма вызова [`spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L23549):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_export(input__q input__base)
  ```

  **Реализация C:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-331)

  Источник: [liquid.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2556) · [LMX adapter: audio.lm2:23541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23541) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23541)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8302632e9739349).

  <a id="reading-method-capi_f8302632e9739349"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29673)

  Получите задержку между преобразованиями, используемыми в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29673):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_delay(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-227)

  Источник: [liquid.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2502) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29667) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29667)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bccf116635d7b23).

  <a id="reading-method-capi_5bccf116635d7b23"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29679)

  Получить размер FFT (столбцы в выходных данных PSD)

  **Форма вызова [`spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29679):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_freq(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-209)

  Источник: [liquid.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2493) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29667) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29667)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_214b82c6796f8fc6).

  <a id="reading-method-capi_214b82c6796f8fc6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29701)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29701):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_samples_total(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-203)

  Источник: [liquid.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2490) · [LMX adapter: audio.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29695) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29695)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_45f4c7fb46b5b621).

  <a id="reading-method-capi_45f4c7fb46b5b621"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29685)

  Получить количество накопленных FFT (строки в выводе PSD)

  **Форма вызова [`spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29685):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_time(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-215)

  Источник: [liquid.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2496) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29667) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29667)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ff4b52f349bbe3f).

  <a id="reading-method-capi_2ff4b52f349bbe3f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29628)

  Получите спектральную плотность мощности (PSD), размер: nfft x time.

  **Форма вызова [`spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29628):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_psd(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-239)

  Источник: [liquid.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2508) · [LMX adapter: audio.lm2:29622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29622) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29622)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_25b128b1b174af49).

  <a id="reading-method-capi_25b128b1b174af49"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29691)

  Получите длину окна, используемую в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29691):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_window_len(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-221)

  Источник: [liquid.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2499) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29667) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29667)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a23fc6ae1c0ed948).

  <a id="reading-method-capi_a23fc6ae1c0ed948"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29650)

  Получить type окна, используемый в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29650):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_wtype(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-233)

  Источник: [liquid.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2505) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bfb3946a6e919f71).

  <a id="reading-method-capi_bfb3946a6e919f71"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29656)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29656):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_print(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-196)

  Источник: [liquid.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2487) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab556dbfac7d0e64).

  <a id="reading-method-capi_ab556dbfac7d0e64"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23601)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23601):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_push(input__q input__x)
  ```

  **Реализация C:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-302)

  Источник: [liquid.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2540) · [LMX adapter: audio.lm2:23593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23593) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23593)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_597a80c52dbf4348).

  <a id="reading-method-capi_597a80c52dbf4348"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29663)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29663):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_reset(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-187)

  Источник: [liquid.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2483) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a702741dc04d2a8a).

  <a id="reading-method-capi_a702741dc04d2a8a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23561)

  Установите команды для выполнения непосредственно перед оператором 'plot'.

  **Форма вызова [`spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23561):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_commands(input__q input__commands)
  ```

  **Реализация C:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-275)

  Источник: [liquid.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2534) · [LMX adapter: audio.lm2:23553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23553) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23553)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5bd0548b7b31bd3).

  <a id="reading-method-capi_d5bd0548b7b31bd3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23630)

  Установите размер холста. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23630):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_dims(input__q input__width input__height)
  ```

  **Реализация C:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-265)

  Источник: [liquid.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2525) · [LMX adapter: audio.lm2:23621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23621) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23621)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3184edecb43f0192).

  <a id="reading-method-capi_3184edecb43f0192"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23575)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23575):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_freq(input__q input__freq)
  ```

  **Реализация C:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-245)

  Источник: [liquid.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2511) · [LMX adapter: audio.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23566) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23566)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1418d7612d579519).

  <a id="reading-method-capi_1418d7612d579519"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23588)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23588):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-253)

  Источник: [liquid.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2518) · [LMX adapter: audio.lm2:23579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23579) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23579)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3d035ff1c452fab).

  <a id="reading-method-capi_c3d035ff1c452fab"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23616)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23616):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-317)

  Источник: [liquid.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2547) · [LMX adapter: audio.lm2:23606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23606) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23606)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90c997c5d9dc5835).

  <a id="reading-method-capi_90c997c5d9dc5835"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29732)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29732):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_clear(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-178)

  Источник: [liquid.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2480) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eaf57cd9984a5bd7).

  <a id="reading-method-capi_eaf57cd9984a5bd7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29712)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29712):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_copy(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-134)

  Источник: [liquid.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2474) · [LMX adapter: audio.lm2:29706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29706) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29706)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07e32b6cd61376d8).

  <a id="reading-method-capi_07e32b6cd61376d8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L24904)

  Создать object spwaterfall, полностью определенный

  **Форма вызова [`spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L24904):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  **Реализация C:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-73)

  Источник: [liquid.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2456) · [LMX adapter: audio.lm2:24892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24892) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:24892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24892)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65971249dcc76731).

  <a id="reading-method-capi_65971249dcc76731"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31016)

  Создать object spwaterfall по умолчанию (окно Кайзера-Бесселя)

  **Форма вызова [`spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31016):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_create_default(input__nfft input__time)
  ```

  **Реализация C:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-122)

  Источник: [liquid.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2468) · [LMX adapter: audio.lm2:31009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31009) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:31009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_354a93103c6175f2).

  <a id="reading-method-capi_354a93103c6175f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29738)

  Уничтожить object spwaterfall, освободив всю внутренне выделенную memory.

  **Форма вызова [`spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29738):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_destroy(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2477) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c45ca892b61a4c38).

  <a id="reading-method-capi_c45ca892b61a4c38"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L23643)

  Экспорт набора файлов для печати

  **Форма вызова [`spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L23643):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_export(input__q input__base)
  ```

  **Реализация C:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-331)

  Источник: [liquid.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2556) · [LMX adapter: audio.lm2:23635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23635) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23635)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1826826a9e04553).

  <a id="reading-method-capi_d1826826a9e04553"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29767)

  Получите задержку между преобразованиями, используемыми в спектральной оценке

  **Форма вызова [`spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29767):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_delay(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-227)

  Источник: [liquid.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2502) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29761) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29761)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ad83922a0057e6d).

  <a id="reading-method-capi_2ad83922a0057e6d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29773)

  Получить размер FFT (столбцы в выходных данных PSD)

  **Форма вызова [`spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29773):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_num_freq(input__q)
  ```

  <a id="worked-capi_b0db5670f139b53f"></a>
  **Пример на LMX · `spwaterfallf_get_num_freq`**

  Сравним результат `spwaterfallf_get_num_freq` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\spwaterfallf_get_num_freq(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-209)

  Источник: [liquid.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2493) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29761) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29761)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0db5670f139b53f).

  <a id="reading-method-capi_b0db5670f139b53f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29795)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29795):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_num_samples_total(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-203)

  Источник: [liquid.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2490) · [LMX adapter: audio.lm2:29789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29789) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29789)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_09bce4a3982425ab).

  <a id="reading-method-capi_09bce4a3982425ab"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29779)

  Получить количество накопленных FFT (строки в выводе PSD)

  **Форма вызова [`spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29779):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_num_time(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-215)

  Источник: [liquid.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2496) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29761) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29761)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6da609505bda31e1).

  <a id="reading-method-capi_6da609505bda31e1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29722)

  Получите спектральную плотность мощности (PSD), размер: nfft x time.

  **Форма вызова [`spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29722):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_psd(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-239)

  Источник: [liquid.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2508) · [LMX adapter: audio.lm2:29716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29716) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29716)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cdf5b58ceaea65d).

  <a id="reading-method-capi_2cdf5b58ceaea65d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29785)

  Получите длину окна, используемую в спектральной оценке

  **Форма вызова [`spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29785):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_window_len(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-221)

  Источник: [liquid.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2499) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29761) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29761)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ab6cd14982b15cd).

  <a id="reading-method-capi_6ab6cd14982b15cd"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29744)

  Получить type окна, используемый в спектральной оценке

  **Форма вызова [`spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29744):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_wtype(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-233)

  Источник: [liquid.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2505) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2f5c75a3f6bc867).

  <a id="reading-method-capi_f2f5c75a3f6bc867"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L29750)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L29750):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_print(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-196)

  Источник: [liquid.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2487) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2067373f1d8bf1ba).

  <a id="reading-method-capi_2067373f1d8bf1ba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L23694)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L23694):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_push(input__q input__x)
  ```

  **Реализация C:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-302)

  Источник: [liquid.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2540) · [LMX adapter: audio.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23686) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23686)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94193981ade9ddcf).

  <a id="reading-method-capi_94193981ade9ddcf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29757)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29757):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_reset(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-187)

  Источник: [liquid.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2483) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29726)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_992f9b298fbb7144).

  <a id="reading-method-capi_992f9b298fbb7144"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23655)

  Установите команды для выполнения непосредственно перед оператором 'plot'.

  **Форма вызова [`spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23655):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_commands(input__q input__commands)
  ```

  **Реализация C:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-275)

  Источник: [liquid.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2534) · [LMX adapter: audio.lm2:23647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23647) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23647)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac940a2fcb0c658c).

  <a id="reading-method-capi_ac940a2fcb0c658c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23723)

  Установите размер холста. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23723):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_dims(input__q input__width input__height)
  ```

  **Реализация C:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-265)

  Источник: [liquid.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2525) · [LMX adapter: audio.lm2:23714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23714) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_849244f5dd243a73).

  <a id="reading-method-capi_849244f5dd243a73"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23669)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23669):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_freq(input__q input__freq)
  ```

  **Реализация C:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-245)

  Источник: [liquid.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2511) · [LMX adapter: audio.lm2:23660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23660) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e29a38e6b1fefab0).

  <a id="reading-method-capi_e29a38e6b1fefab0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23682)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23682):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-253)

  Источник: [liquid.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2518) · [LMX adapter: audio.lm2:23673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23673) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c632846911db041).

  <a id="reading-method-capi_5c632846911db041"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L23709)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L23709):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_write(input__q input__x input__n)
  ```

  **Реализация C:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-317)

  Источник: [liquid.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2547) · [LMX adapter: audio.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23699) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_44c9f9f77d924e18).

  <a id="reading-method-capi_44c9f9f77d924e18"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
