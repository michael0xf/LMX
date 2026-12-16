# Спектральные преобразования

Спектральные преобразования — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

FFT переводит блок между временным и частотным представлениями. Анализаторы спектра накапливают оценки по последовательным блокам; спектрограмма и waterfall дополнительно связывают спектр со временем.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4720) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio.dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5227)

  Отключить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5227):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_autoscale_disable(input__q)
  ```

  **Реализация C:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-137)

  Источник: [liquid.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2377) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_428ca2c7d43b819d).

  <a id="reading-method-capi_428ca2c7d43b819d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5233)

  Включить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5233):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_autoscale_enable(input__q)
  ```

  **Реализация C:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-130)

  Источник: [liquid.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2374) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e87d8b230d85c91d).

  <a id="reading-method-capi_e87d8b230d85c91d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5217)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5217):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_copy(input__q)
  ```

  **Реализация C:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-85)

  Источник: [liquid.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2365) · [LMX adapter: audio.lm2:5211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5211) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b753a3c055cb6de2).

  <a id="reading-method-capi_b753a3c055cb6de2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31027)

  Создайте object asgram размером _nfft.

  **Форма вызова [`asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31027):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_create(input__nfft)
  ```

  **Реализация C:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-54)

  Источник: [liquid.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2361) · [LMX adapter: audio.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31021) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31021)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f08c4af111f090c8).

  <a id="reading-method-capi_f08c4af111f090c8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5239)

  Уничтожить object asgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5239):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_destroy(input__q)
  ```

  **Реализация C:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-109)

  Источник: [liquid.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2368) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e80207c2cf98e1d9).

  <a id="reading-method-capi_e80207c2cf98e1d9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10066)

  Вычислить выходные данные спектральной периодограммы из текущего содержимого buffer и вернуть string символов ascii для отображения вместе с пиковым значением и его местоположением на частоте.

  **Форма вызова [`asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10066):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  **Реализация C:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-209)

  Источник: [liquid.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2412) · [LMX adapter: audio.lm2:10054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10054) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10054)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7fb065d737ce9a81).

  <a id="reading-method-capi_7fb065d737ce9a81"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5245)

  Вычислить выходные данные спектральной периодограммы на основе текущего содержимого buffer и вывести стандартный format на стандартный вывод.

  **Форма вызова [`asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5245):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_print(input__q)
  ```

  **Реализация C:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-279)

  Источник: [liquid.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2424) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3eefc1b52e9dd21d).

  <a id="reading-method-capi_3eefc1b52e9dd21d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L10049)

  Поместите один образец в object аграммы, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L10049):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_push(input__q input__x)
  ```

  **Реализация C:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-185)

  Источник: [liquid.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2396) · [LMX adapter: audio.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10041) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10041)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d98526aa7228682).

  <a id="reading-method-capi_5d98526aa7228682"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5251)

  Сброс внутреннего состояния object аграммы

  **Форма вызова [`asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5251):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_reset(input__q)
  ```

  **Реализация C:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-124)

  Источник: [liquid.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2371) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5221)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b7304ebb311c7b6).

  <a id="reading-method-capi_2b7304ebb311c7b6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10022)

  Установите символы дисплея 10 для выходной string, начиная с самого слабого и заканчивая самым сильным.

  **Форма вызова [`asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10022):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_set_display(input__q input__ascii)
  ```

  **Реализация C:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-166)

  Источник: [liquid.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2389) · [LMX adapter: audio.lm2:10014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10014) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10014)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5ea3bd5455f81e3).

  <a id="reading-method-capi_c5ea3bd5455f81e3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10036)

  Установите масштаб и offset спектрограммы в формате dB для целей отображения.

  **Форма вызова [`asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10036):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_set_scale(input__q input__ref input__div)
  ```

  **Реализация C:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-147)

  Источник: [liquid.h:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2380) · [LMX adapter: audio.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10027) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10027)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8fa44d6ad9781d3).

  <a id="reading-method-capi_f8fa44d6ad9781d3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L10081)

  Запишите блок образцов в object asgram, выполняя внутренние преобразования по мере необходимости.

  **Форма вызова [`asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L10081):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-196)

  Источник: [liquid.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2403) · [LMX adapter: audio.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10071) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2428) · [LMX adapter: audio.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10071)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d6c880f55645ce2).

  <a id="reading-method-capi_0d6c880f55645ce2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5272)

  Отключить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5272):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_autoscale_disable(input__q)
  ```

  **Реализация C:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-137)

  Источник: [liquid.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2377) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1dbb708d3c61d4ad).

  <a id="reading-method-capi_1dbb708d3c61d4ad"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5278)

  Включить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5278):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_autoscale_enable(input__q)
  ```

  **Реализация C:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-130)

  Источник: [liquid.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2374) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa0ea775c6fbf8b8).

  <a id="reading-method-capi_aa0ea775c6fbf8b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5262)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5262):**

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

  Источник: [liquid.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2365) · [LMX adapter: audio.lm2:5256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5256) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5256)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7d30974669dabfa).

  <a id="reading-method-capi_e7d30974669dabfa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L31037)

  Создайте object asgram размером _nfft.

  **Форма вызова [`asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L31037):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_create(input__nfft)
  ```

  **Реализация C:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-54)

  Источник: [liquid.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2361) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31031) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31031)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41d6a48860aaa795).

  <a id="reading-method-capi_41d6a48860aaa795"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5284)

  Уничтожить object asgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5284):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_destroy(input__q)
  ```

  **Реализация C:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-109)

  Источник: [liquid.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2368) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33693d269813584e).

  <a id="reading-method-capi_33693d269813584e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10138)

  Вычислить выходные данные спектральной периодограммы из текущего содержимого buffer и вернуть string символов ascii для отображения вместе с пиковым значением и его местоположением на частоте.

  **Форма вызова [`asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10138):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  **Реализация C:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-209)

  Источник: [liquid.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2412) · [LMX adapter: audio.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10126) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10126)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71b362e6ab8bc7bf).

  <a id="reading-method-capi_71b362e6ab8bc7bf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5290)

  Вычислить выходные данные спектральной периодограммы на основе текущего содержимого buffer и вывести стандартный format на стандартный вывод.

  **Форма вызова [`asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5290):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_print(input__q)
  ```

  **Реализация C:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-279)

  Источник: [liquid.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2424) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55d8a1a693c52e28).

  <a id="reading-method-capi_55d8a1a693c52e28"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L10107)

  Поместите один образец в object аграммы, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L10107):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_push(input__q input__x)
  ```

  **Реализация C:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-185)

  Источник: [liquid.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2396) · [LMX adapter: audio.lm2:10099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10099) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10099)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac7ae770b40a648c).

  <a id="reading-method-capi_ac7ae770b40a648c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5296)

  Сброс внутреннего состояния object аграммы

  **Форма вызова [`asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5296):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_reset(input__q)
  ```

  **Реализация C:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-124)

  Источник: [liquid.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2371) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5266)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a0b89ff3962357b).

  <a id="reading-method-capi_9a0b89ff3962357b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10094)

  Установите символы дисплея 10 для выходной string, начиная с самого слабого и заканчивая самым сильным.

  **Форма вызова [`asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10094):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_set_display(input__q input__ascii)
  ```

  **Реализация C:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-166)

  Источник: [liquid.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2389) · [LMX adapter: audio.lm2:10086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10086) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10086)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_105a320a62faabf4).

  <a id="reading-method-capi_105a320a62faabf4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10121)

  Установите масштаб и offset спектрограммы в формате dB для целей отображения.

  **Форма вызова [`asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10121):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_set_scale(input__q input__ref input__div)
  ```

  **Реализация C:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-147)

  Источник: [liquid.h:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2380) · [LMX adapter: audio.lm2:10112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10112) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10112)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7b565ca63f1608c0).

  <a id="reading-method-capi_7b565ca63f1608c0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L10153)

  Запишите блок образцов в object asgram, выполняя внутренние преобразования по мере необходимости.

  **Форма вызова [`asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L10153):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_write(input__q input__x input__n)
  ```

  **Реализация C:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=ru#line-196)

  Источник: [liquid.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2403) · [LMX adapter: audio.lm2:10143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10143) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2433) · [LMX adapter: audio.lm2:10143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10143)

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

- [`audio.dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L25379)

  **Форма вызова [`fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L25379):**

  ```lm2
  audio.dsp\liquid_dsp\fft_create_plan(input__n input__x input__y input__dir input__flags)
  ```

  **Реализация C:** [fft_common.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-123)

  Источник: [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:25367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25367)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2513b37350325117).

  <a id="reading-method-capi_2513b37350325117"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L25113)

  **Форма вызова [`fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L25113):**

  ```lm2
  audio.dsp\liquid_dsp\fft_create_plan_r2r_1d(input__n input__x input__y input__type input__flags)
  ```

  **Реализация C:** [fft_r2r_1d.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_r2r_1d.proto.c&lang=ru#line-38)

  Источник: [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:25101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25101)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_422888000bf8748f).

  <a id="reading-method-capi_422888000bf8748f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L6972)

  Уничтожить преобразование и освободить всю внутренне выделенную memory.

  **Форма вызова [`fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L6972):**

  ```lm2
  audio.dsp\liquid_dsp\fft_destroy_plan(input__p)
  ```

  **Реализация C:** [fft_common.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2112) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6966) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bee5b53a0ec3e23).

  <a id="reading-method-capi_5bee5b53a0ec3e23"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L6978)

  Запустите преобразование в назначенном input buffer и запишите результат в назначенный output buffer.

  **Форма вызова [`fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L6978):**

  ```lm2
  audio.dsp\liquid_dsp\fft_execute(input__p)
  ```

  <a id="worked-capi_7f706b2572b7504a"></a>
  **Пример на LMX · `fft_execute`**

  Сверим ответ `fft_execute` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := audio.dsp\liquid_dsp\fft_execute(_p), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [fft_common.proto.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-291)

  Источник: [liquid.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2120) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6966) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f706b2572b7504a).

  <a id="reading-method-capi_7f706b2572b7504a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L28457)

  Освободите одномерный array, выделенный fft_malloc.

  **Форма вызова [`fft_free`](../../docs/core_catalog/bindings/audio.lm2#L28457):**

  ```lm2
  audio.dsp\liquid_dsp\fft_free(input__x)
  ```

  **Реализация C:** [fft_common.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-112)

  Источник: [liquid.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2084) · [LMX adapter: audio.lm2:28452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28452) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:28452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28452)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d0d630a56837f614).

  <a id="reading-method-capi_d0d630a56837f614"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30973)

  Выделите одномерный array, аналогичный обычному malloc. Реализация может внутренне выравнивать выделенную memory для поддержки некоторых оптимизаций. Используйте результат в качестве argument входного или выходного array для одного из method fft_create*. Как и в случае с обычным malloc, результат должен быть приведен к правильному type. memory, выделенная этой function, должна быть освобождена fft_free, а не обычным свободным.

  **Форма вызова [`fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30973):**

  ```lm2
  audio.dsp\liquid_dsp\fft_malloc(input__n)
  ```

  **Реализация C:** [fft_common.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-105)

  Источник: [liquid.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2074) · [LMX adapter: audio.lm2:30965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30965) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:30965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f7374fe37ea5957).

  <a id="reading-method-capi_5f7374fe37ea5957"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L6985)

  Вывести план преобразования и внутреннюю стратегию на стандартный вывод. Сюда входит информация о стратегии вычисления больших преобразований со многими простыми множителями или с большими простыми множителями.

  **Форма вызова [`fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L6985):**

  ```lm2
  audio.dsp\liquid_dsp\fft_print_plan(input__p)
  ```

  **Реализация C:** [fft_common.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-203)

  Источник: [liquid.h:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2115) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6966) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0035b709d6aa36fb).

  <a id="reading-method-capi_0035b709d6aa36fb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L25129)

  Выполнить n-точечный реальный одномерный план распределения FFT внутри _nfft : размер fft

  **Форма вызова [`fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L25129):**

  ```lm2
  audio.dsp\liquid_dsp\fft_r2r_1d_run(input__n input__x input__y input__type input__flags)
  ```

  **Реализация C:** [fft_common.proto.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-326)

  Источник: [liquid.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2136) · [LMX adapter: audio.lm2:25117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25117) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:25117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25117)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d72c5790164a3ce9).

  <a id="reading-method-capi_d72c5790164a3ce9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L25395)

  Выполнить внутренний план распределения n-точек FFT _nfft : размер fft

  **Форма вызова [`fft_run`](../../docs/core_catalog/bindings/audio.lm2#L25395):**

  ```lm2
  audio.dsp\liquid_dsp\fft_run(input__n input__x input__y input__dir input__flags)
  ```

  **Реализация C:** [fft_common.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-303)

  Источник: [liquid.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2124) · [LMX adapter: audio.lm2:25383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25383) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:25383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25383)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50517e5f08d2ce7b).

  <a id="reading-method-capi_50517e5f08d2ce7b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L21106)

  Выполните сдвиг _n-точки FFT за время O(n) и memory O(1).

  **Форма вызова [`fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L21106):**

  ```lm2
  audio.dsp\liquid_dsp\fft_shift(input__x input__n)
  ```

  **Реализация C:** [fft_common.proto.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=ru#line-344)

  Источник: [liquid.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2148) · [LMX adapter: audio.lm2:21098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21098) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2155) · [LMX adapter: audio.lm2:21098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21098)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03287751a1c2f0f6).

  <a id="reading-method-capi_03287751a1c2f0f6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L27504)

  Если вы используете библиотеку fftw (и не переопределены в конфигурации), очистите постоянные данные планировщика. Это необходимо делать вне каких-либо method, поскольку fftw использует *статическую memory* в своем планировщике, которую невозможно очистить, если какая-либо другая function или method в вызывающем процессе создает или использует план fftw.

  **Форма вызова [`liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L27504):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_fftwf_cleanup_wrapper()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  очистить memory статического плана fftw

  </details>

  **Реализация C:** [fft_utilities.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=ru#line-34)

  Источник: [fft_utilities.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=ru#line-33) · [liquid.h:2157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2157) · [LMX adapter: audio.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27490)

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

- [`audio.dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6843)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6843):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_copy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-101)

  Источник: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3830) · [LMX adapter: audio.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6837) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6837)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e693d1b0bd2e33e).

  <a id="reading-method-capi_0e693d1b0bd2e33e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21495)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21495):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_create(input__h input__h_len input__n)
  ```

  **Реализация C:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-53)

  Источник: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3822) · [LMX adapter: audio.lm2:21486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21486) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:21486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21486)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ff90db47df193bc).

  <a id="reading-method-capi_1ff90db47df193bc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6853)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6853):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_destroy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3833) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6847) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6847)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22adffb204c33061).

  <a id="reading-method-capi_22adffb204c33061"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12202)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12202):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-194)

  Источник: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3850) · [LMX adapter: audio.lm2:12192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12192) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:12192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12192)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d748158db96e3c69).

  <a id="reading-method-capi_d748158db96e3c69"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6875)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6875):**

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

  Источник: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3860) · [LMX adapter: audio.lm2:6869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6869) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6869)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e3b5ffac48ce8642).

  <a id="reading-method-capi_e3b5ffac48ce8642"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12187)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12187):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3846) · [LMX adapter: audio.lm2:12179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12179) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:12179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12179)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_02c6d247dd9c2064).

  <a id="reading-method-capi_02c6d247dd9c2064"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6859)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6859):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_print(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-161)

  Источник: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3839) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6847) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6847)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb0c7d6ffa5bad38).

  <a id="reading-method-capi_bb0c7d6ffa5bad38"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6865)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6865):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_reset(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-150)

  Источник: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3836) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6847) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6847)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f22d6884c775a3f3).

  <a id="reading-method-capi_f22d6884c775a3f3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12174)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12174):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3842) · [LMX adapter: audio.lm2:12166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12166) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3873) · [LMX adapter: audio.lm2:12166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12166)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4edc6f91eeb8cc7).

  <a id="reading-method-capi_f4edc6f91eeb8cc7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6886)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6886):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_copy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-101)

  Источник: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3830) · [LMX adapter: audio.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6880) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6880)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_191644aafb0dd948).

  <a id="reading-method-capi_191644aafb0dd948"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19796)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19796):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_create(input__h input__h_len input__n)
  ```

  **Реализация C:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-53)

  Источник: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3822) · [LMX adapter: audio.lm2:19787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19787) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:19787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19787)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38c0ac07bf77ac4c).

  <a id="reading-method-capi_38c0ac07bf77ac4c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6896)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6896):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_destroy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3833) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6890) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c6f76b87cf4c0f5).

  <a id="reading-method-capi_5c6f76b87cf4c0f5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12243)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12243):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-194)

  Источник: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3850) · [LMX adapter: audio.lm2:12233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12233) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:12233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12233)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29e05594493185c1).

  <a id="reading-method-capi_29e05594493185c1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6918)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6918):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_get_length(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-257)

  Источник: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3860) · [LMX adapter: audio.lm2:6912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6912) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6912)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8cf413be09735cc9).

  <a id="reading-method-capi_8cf413be09735cc9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12228)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12228):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3846) · [LMX adapter: audio.lm2:12220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12220) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:12220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e480641e0979e526).

  <a id="reading-method-capi_e480641e0979e526"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6902)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6902):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_print(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-161)

  Источник: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3839) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6890) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e05f5eaf7360bc8b).

  <a id="reading-method-capi_e05f5eaf7360bc8b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6908)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6908):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_reset(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-150)

  Источник: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3836) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6890) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_52218d85651defdb).

  <a id="reading-method-capi_52218d85651defdb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12215)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12215):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3842) · [LMX adapter: audio.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12207) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3868) · [LMX adapter: audio.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12207)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5b20502e0dca4f85).

  <a id="reading-method-capi_5b20502e0dca4f85"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6929)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6929):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_copy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-101)

  Источник: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3830) · [LMX adapter: audio.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6923) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6923)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f6b286de282662a).

  <a id="reading-method-capi_7f6b286de282662a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19809)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19809):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_create(input__h input__h_len input__n)
  ```

  **Реализация C:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-53)

  Источник: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3822) · [LMX adapter: audio.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19800) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b1a715e55c4b3205).

  <a id="reading-method-capi_b1a715e55c4b3205"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6939)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6939):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_destroy(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3833) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6933) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6933)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ff0d2e679deab40).

  <a id="reading-method-capi_9ff0d2e679deab40"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12284)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12284):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-194)

  Источник: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3850) · [LMX adapter: audio.lm2:12274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12274) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:12274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12274)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d7c095d63f01d121).

  <a id="reading-method-capi_d7c095d63f01d121"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6961)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6961):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_get_length(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-257)

  Источник: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3860) · [LMX adapter: audio.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6955) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6955)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46dfce3a324c4bdc).

  <a id="reading-method-capi_46dfce3a324c4bdc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12269)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12269):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3846) · [LMX adapter: audio.lm2:12261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12261) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:12261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12261)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d78d57271357559d).

  <a id="reading-method-capi_d78d57271357559d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6945)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6945):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_print(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-161)

  Источник: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3839) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6933) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6933)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87d0d504389c96c5).

  <a id="reading-method-capi_87d0d504389c96c5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6951)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6951):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_reset(input__q)
  ```

  **Реализация C:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-150)

  Источник: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3836) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6933) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6933)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc2ca9a46b1c7709).

  <a id="reading-method-capi_cc2ca9a46b1c7709"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12256)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12256):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3842) · [LMX adapter: audio.lm2:12248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12248) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3863) · [LMX adapter: audio.lm2:12248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12248)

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

- [`audio.dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29402)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29402):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_clear(input__q)
  ```

  **Реализация C:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-230)

  Источник: [liquid.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2215) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01d57ca092fc6f0e).

  <a id="reading-method-capi_01d57ca092fc6f0e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29380)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29380):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_copy(input__q)
  ```

  **Реализация C:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-172)

  Источник: [liquid.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2209) · [LMX adapter: audio.lm2:29373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29373) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29373)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3db74b34e02afc3).

  <a id="reading-method-capi_c3db74b34e02afc3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24857)

  Создать object spgram, полностью определенный

  **Форма вызова [`spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24857):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  **Реализация C:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-80)

  Источник: [liquid.h:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2193) · [LMX adapter: audio.lm2:24846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24846) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:24846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dea34966cf4c1cf8).

  <a id="reading-method-capi_dea34966cf4c1cf8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31048)

  Создайте object программы по умолчанию определенного размера преобразования, используя окно Кайзера-Бесселя (LIQUID_WINDOW_KAISER), длину окна, равную _nfft/2, и задержку _nfft/4.

  **Форма вызова [`spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31048):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_create_default(input__nfft)
  ```

  **Реализация C:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2203) · [LMX adapter: audio.lm2:31041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31041) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:31041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31041)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce1b2f962390313e).

  <a id="reading-method-capi_ce1b2f962390313e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29409)

  Уничтожить object spgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29409):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_destroy(input__q)
  ```

  **Реализация C:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-210)

  Источник: [liquid.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2212) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8532e3db225085b8).

  <a id="reading-method-capi_8532e3db225085b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25487)

  Оцените спектр входного сигнала (для удобства создайте временный object).

  **Форма вызова [`spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25487):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  **Реализация C:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-545)

  Источник: [liquid.h:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2322) · [LMX adapter: audio.lm2:25475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25475) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:25475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25475)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d980392f7cd8ddf1).

  <a id="reading-method-capi_d980392f7cd8ddf1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23344)

  Экспортировать отдельный файл gnuplot для построения выходного спектра, возвращая 0 в случае успеха и все, кроме 0 в случае неудачи.

  **Форма вызова [`spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23344):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_export_gnuplot(input__q input__filename)
  ```

  **Реализация C:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-486)

  Источник: [liquid.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2315) · [LMX adapter: audio.lm2:23335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23335) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23335)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72dc37234e9c51ce).

  <a id="reading-method-capi_72dc37234e9c51ce"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29391)

  Получите полосу пропускания фильтра для накопления независимых выходных значений квадрата величины преобразования.

  **Форма вызова [`spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29391):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_alpha(input__q)
  ```

  **Реализация C:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-363)

  Источник: [liquid.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2243) · [LMX adapter: audio.lm2:29384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29384) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29384)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71e4e72d4346e5a4).

  <a id="reading-method-capi_71e4e72d4346e5a4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29442)

  Получить задержку между преобразованиями

  **Форма вызова [`spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29442):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_delay(input__q)
  ```

  **Реализация C:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-327)

  Источник: [liquid.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2267) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29435) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29435)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_105a9e4bfe694543).

  <a id="reading-method-capi_105a9e4bfe694543"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29449)

  Получить размер преобразования (FFT)

  **Форма вызова [`spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29449):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_nfft(input__q)
  ```

  **Реализация C:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-315)

  Источник: [liquid.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2261) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29435) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29435)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac8b3f0fbd33c658).

  <a id="reading-method-capi_ac8b3f0fbd33c658"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29467)

  Получить количество образцов, обработанных с момента сброса

  **Форма вызова [`spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29467):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_samples(input__q)
  ```

  **Реализация C:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-339)

  Источник: [liquid.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2273) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29460) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3ca41acb082e711).

  <a id="reading-method-capi_c3ca41acb082e711"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29474)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29474):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_samples_total(input__q)
  ```

  **Реализация C:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-345)

  Источник: [liquid.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2276) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29460) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d2bfac8ac4004515).

  <a id="reading-method-capi_d2bfac8ac4004515"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29481)

  Получить количество преобразований, обработанных с момента сброса

  **Форма вызова [`spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29481):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_transforms(input__q)
  ```

  **Реализация C:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-351)

  Источник: [liquid.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2279) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29460) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_738742fffe75dc10).

  <a id="reading-method-capi_738742fffe75dc10"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29488)

  Получить количество преобразований, обработанных с момента создания object.

  **Форма вызова [`spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29488):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_transforms_total(input__q)
  ```

  **Реализация C:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-357)

  Источник: [liquid.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2282) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29460) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06d58b8ae5e4f00c).

  <a id="reading-method-capi_06d58b8ae5e4f00c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23412)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT в dB) из текущего содержимого buffer

  **Форма вызова [`spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23412):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_psd(input__q input__psd)
  ```

  **Реализация C:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-468)

  Источник: [liquid.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2308) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23404) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebf4d6bb821cb066).

  <a id="reading-method-capi_ebf4d6bb821cb066"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23419)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT, линейные) из текущего содержимого buffer

  **Форма вызова [`spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23419):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_psd_mag(input__q input__psd)
  ```

  **Реализация C:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-448)

  Источник: [liquid.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2301) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23404) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21e764c6d4d6474c).

  <a id="reading-method-capi_21e764c6d4d6474c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29456)

  Получить длину входного окна сужения

  **Форма вызова [`spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29456):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_window_len(input__q)
  ```

  **Реализация C:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-321)

  Источник: [liquid.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2264) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29435) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29435)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c61636140911f9d2).

  <a id="reading-method-capi_c61636140911f9d2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29416)

  Получите type окна, используемый для спектральной оценки

  **Форма вызова [`spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29416):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_wtype(input__q)
  ```

  **Реализация C:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-333)

  Источник: [liquid.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2270) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d232447288faaee).

  <a id="reading-method-capi_5d232447288faaee"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29423)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29423):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_print(input__q)
  ```

  **Реализация C:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-264)

  Источник: [liquid.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2222) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e77db3457087312).

  <a id="reading-method-capi_8e77db3457087312"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23399)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23399):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_push(input__q input__x)
  ```

  **Реализация C:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-371)

  Источник: [liquid.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2285) · [LMX adapter: audio.lm2:23391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23391) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23391)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70773bad459c7c97).

  <a id="reading-method-capi_70773bad459c7c97"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29431)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29431):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_reset(input__q)
  ```

  **Реализация C:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-249)

  Источник: [liquid.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2218) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3c15f587737a1bb).

  <a id="reading-method-capi_d3c15f587737a1bb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23360)

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины.

  **Форма вызова [`spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23360):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_alpha(input__q input__alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины. Это используется для вычисления средней по времени выходной спектральной плотности мощности. Значение _alpha определяет, как оценка спектра мощности накапливается при преобразованиях, и может варьироваться от 0 до 1, а в особом случае -1 накапливается бесконечно. Установка для _alpha значения 0 минимизирует пропускную способность, и оценка PSD никогда не будет обновляться. Установка _alpha в 1 заставляет object всегда использовать самую последнюю спектральную оценку. Установка _alpha на -1 — это особый случай, позволяющий включить бесконечное спектральное накопление.

  </details>

  **Реализация C:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-272)

  Источник: [liquid.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2225) · [LMX adapter: audio.lm2:23349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23349) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23349)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3a778247cd285bf).

  <a id="reading-method-capi_c3a778247cd285bf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23373)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23373):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_freq(input__q input__freq)
  ```

  **Реализация C:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-295)

  Источник: [liquid.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2247) · [LMX adapter: audio.lm2:23364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23364) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23364)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c365f3b5274c71ef).

  <a id="reading-method-capi_c365f3b5274c71ef"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23386)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23386):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-303)

  Источник: [liquid.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2254) · [LMX adapter: audio.lm2:23377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23377) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eefc709c9c0c327a).

  <a id="reading-method-capi_eefc709c9c0c327a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23434)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23434):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-396)

  Источник: [liquid.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2292) · [LMX adapter: audio.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23424) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2333) · [LMX adapter: audio.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23424)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66e9ab499b3a4d64).

  <a id="reading-method-capi_66e9ab499b3a4d64"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29522)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29522):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_clear(input__q)
  ```

  **Реализация C:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-230)

  Источник: [liquid.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2215) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_53d1cdeaef07da21).

  <a id="reading-method-capi_53d1cdeaef07da21"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29500)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29500):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_copy(input__q)
  ```

  **Реализация C:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-172)

  Источник: [liquid.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2209) · [LMX adapter: audio.lm2:29493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29493) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29493)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b1256c0474952b6).

  <a id="reading-method-capi_1b1256c0474952b6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L24872)

  Создать object spgram, полностью определенный

  **Форма вызова [`spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L24872):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  **Реализация C:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-80)

  Источник: [liquid.h:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2193) · [LMX adapter: audio.lm2:24861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24861) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:24861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24861)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6acc08ab12bbddf9).

  <a id="reading-method-capi_6acc08ab12bbddf9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31059)

  Создайте object программы по умолчанию определенного размера преобразования, используя окно Кайзера-Бесселя (LIQUID_WINDOW_KAISER), длину окна, равную _nfft/2, и задержку _nfft/4.

  **Форма вызова [`spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31059):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_create_default(input__nfft)
  ```

  **Реализация C:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2203) · [LMX adapter: audio.lm2:31052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31052) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:31052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31052)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a684c954ce9e4092).

  <a id="reading-method-capi_a684c954ce9e4092"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29529)

  Уничтожить object spgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29529):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_destroy(input__q)
  ```

  **Реализация C:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-210)

  Источник: [liquid.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2212) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb214a5523814c2b).

  <a id="reading-method-capi_cb214a5523814c2b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25237)

  Оцените спектр входного сигнала (для удобства создайте временный object).

  **Форма вызова [`spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25237):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  **Реализация C:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-545)

  Источник: [liquid.h:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2322) · [LMX adapter: audio.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25225) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25225)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_91f2271cdd6c93ce).

  <a id="reading-method-capi_91f2271cdd6c93ce"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23448)

  Экспортировать отдельный файл gnuplot для построения выходного спектра, возвращая 0 в случае успеха и все, кроме 0 в случае неудачи.

  **Форма вызова [`spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23448):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_export_gnuplot(input__q input__filename)
  ```

  **Реализация C:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-486)

  Источник: [liquid.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2315) · [LMX adapter: audio.lm2:23439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23439) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23439)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_459277fc7615c63f).

  <a id="reading-method-capi_459277fc7615c63f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29511)

  Получите полосу пропускания фильтра для накопления независимых выходных значений квадрата величины преобразования.

  **Форма вызова [`spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29511):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_alpha(input__q)
  ```

  **Реализация C:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-363)

  Источник: [liquid.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2243) · [LMX adapter: audio.lm2:29504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29504) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29504)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9283bb64ec8399eb).

  <a id="reading-method-capi_9283bb64ec8399eb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29562)

  Получить задержку между преобразованиями

  **Форма вызова [`spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29562):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_delay(input__q)
  ```

  **Реализация C:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-327)

  Источник: [liquid.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2267) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29555) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29555)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c6d9e893d51a0dd5).

  <a id="reading-method-capi_c6d9e893d51a0dd5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29569)

  Получить размер преобразования (FFT)

  **Форма вызова [`spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29569):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_nfft(input__q)
  ```

  **Реализация C:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-315)

  Источник: [liquid.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2261) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29555) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29555)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5814761dd73f879d).

  <a id="reading-method-capi_5814761dd73f879d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29587)

  Получить количество образцов, обработанных с момента сброса

  **Форма вызова [`spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29587):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_samples(input__q)
  ```

  **Реализация C:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-339)

  Источник: [liquid.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2273) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29580) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_294db714bd6a5ab8).

  <a id="reading-method-capi_294db714bd6a5ab8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29594)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29594):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_samples_total(input__q)
  ```

  **Реализация C:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-345)

  Источник: [liquid.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2276) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29580) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f8918569d6a5d42).

  <a id="reading-method-capi_3f8918569d6a5d42"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29601)

  Получить количество преобразований, обработанных с момента сброса

  **Форма вызова [`spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29601):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_transforms(input__q)
  ```

  **Реализация C:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-351)

  Источник: [liquid.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2279) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29580) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_336cdba750ba0491).

  <a id="reading-method-capi_336cdba750ba0491"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29608)

  Получить количество преобразований, обработанных с момента создания object.

  **Форма вызова [`spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29608):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_transforms_total(input__q)
  ```

  **Реализация C:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-357)

  Источник: [liquid.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2282) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29580) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf5488adb2045ef0).

  <a id="reading-method-capi_bf5488adb2045ef0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23515)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT в dB) из текущего содержимого buffer

  **Форма вызова [`spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23515):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_psd(input__q input__psd)
  ```

  **Реализация C:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-468)

  Источник: [liquid.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2308) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23507) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da20570aab48b5b7).

  <a id="reading-method-capi_da20570aab48b5b7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23522)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT, линейные) из текущего содержимого buffer

  **Форма вызова [`spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23522):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_psd_mag(input__q input__psd)
  ```

  **Реализация C:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-448)

  Источник: [liquid.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2301) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23507) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a255ad34aef6236b).

  <a id="reading-method-capi_a255ad34aef6236b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29576)

  Получить длину входного окна сужения

  **Форма вызова [`spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29576):**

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

  Источник: [liquid.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2264) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29555) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29555)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38f904b866f1a039).

  <a id="reading-method-capi_38f904b866f1a039"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29536)

  Получите type окна, используемый для спектральной оценки

  **Форма вызова [`spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29536):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_wtype(input__q)
  ```

  **Реализация C:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-333)

  Источник: [liquid.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2270) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2cc43138e901210).

  <a id="reading-method-capi_a2cc43138e901210"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L29543)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L29543):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_print(input__q)
  ```

  **Реализация C:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-264)

  Источник: [liquid.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2222) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d811b1361521ba0b).

  <a id="reading-method-capi_d811b1361521ba0b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L23502)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L23502):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_push(input__q input__x)
  ```

  **Реализация C:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-371)

  Источник: [liquid.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2285) · [LMX adapter: audio.lm2:23494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23494) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23494)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_404d8977051f863e).

  <a id="reading-method-capi_404d8977051f863e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29551)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29551):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_reset(input__q)
  ```

  **Реализация C:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-249)

  Источник: [liquid.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2218) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29515)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f38accd45df14b92).

  <a id="reading-method-capi_f38accd45df14b92"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23464)

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины.

  **Форма вызова [`spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23464):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_alpha(input__q input__alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины. Это используется для вычисления средней по времени выходной спектральной плотности мощности. Значение _alpha определяет, как оценка спектра мощности накапливается при преобразованиях, и может варьироваться от 0 до 1, а в особом случае -1 накапливается бесконечно. Установка для _alpha значения 0 минимизирует пропускную способность, и оценка PSD никогда не будет обновляться. Установка _alpha в 1 заставляет object всегда использовать самую последнюю спектральную оценку. Установка _alpha на -1 — это особый случай, позволяющий включить бесконечное спектральное накопление.

  </details>

  **Реализация C:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-272)

  Источник: [liquid.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2225) · [LMX adapter: audio.lm2:23453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23453) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23453)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72c7d99a481faf59).

  <a id="reading-method-capi_72c7d99a481faf59"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23477)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23477):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_freq(input__q input__freq)
  ```

  **Реализация C:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-295)

  Источник: [liquid.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2247) · [LMX adapter: audio.lm2:23468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23468) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff9e4e38d4ea72a1).

  <a id="reading-method-capi_ff9e4e38d4ea72a1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23490)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23490):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-303)

  Источник: [liquid.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2254) · [LMX adapter: audio.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23481) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23481)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b8a2ca2345f2cf1).

  <a id="reading-method-capi_3b8a2ca2345f2cf1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L23537)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L23537):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_write(input__q input__x input__n)
  ```

  **Реализация C:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=ru#line-396)

  Источник: [liquid.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2292) · [LMX adapter: audio.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23527) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2338) · [LMX adapter: audio.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23527)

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

- [`audio.dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29639)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29639):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_clear(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-178)

  Источник: [liquid.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2480) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa695aa70faf842e).

  <a id="reading-method-capi_aa695aa70faf842e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29619)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29619):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_copy(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-134)

  Источник: [liquid.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2474) · [LMX adapter: audio.lm2:29613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29613) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29613)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db966a30738ee074).

  <a id="reading-method-capi_db966a30738ee074"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24889)

  Создать object spwaterfall, полностью определенный

  **Форма вызова [`spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24889):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  **Реализация C:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-73)

  Источник: [liquid.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2456) · [LMX adapter: audio.lm2:24877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24877) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:24877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24877)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe1ba1d2fa0d30f1).

  <a id="reading-method-capi_fe1ba1d2fa0d30f1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31006)

  Создать object spwaterfall по умолчанию (окно Кайзера-Бесселя)

  **Форма вызова [`spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31006):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_create_default(input__nfft input__time)
  ```

  **Реализация C:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-122)

  Источник: [liquid.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2468) · [LMX adapter: audio.lm2:30999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30999) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:30999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30999)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a9451a6cc887e07).

  <a id="reading-method-capi_0a9451a6cc887e07"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29645)

  Уничтожить object spwaterfall, освободив всю внутренне выделенную memory.

  **Форма вызова [`spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29645):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_destroy(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2477) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df5458cd22320585).

  <a id="reading-method-capi_df5458cd22320585"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L23550)

  Экспорт набора файлов для печати

  **Форма вызова [`spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L23550):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_export(input__q input__base)
  ```

  **Реализация C:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-331)

  Источник: [liquid.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2556) · [LMX adapter: audio.lm2:23542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23542) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23542)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8302632e9739349).

  <a id="reading-method-capi_f8302632e9739349"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29674)

  Получите задержку между преобразованиями, используемыми в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29674):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_delay(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-227)

  Источник: [liquid.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2502) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29668) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29668)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bccf116635d7b23).

  <a id="reading-method-capi_5bccf116635d7b23"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29680)

  Получить размер FFT (столбцы в выходных данных PSD)

  **Форма вызова [`spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29680):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_freq(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-209)

  Источник: [liquid.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2493) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29668) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29668)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_214b82c6796f8fc6).

  <a id="reading-method-capi_214b82c6796f8fc6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29702)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29702):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_samples_total(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-203)

  Источник: [liquid.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2490) · [LMX adapter: audio.lm2:29696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29696) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29696)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_45f4c7fb46b5b621).

  <a id="reading-method-capi_45f4c7fb46b5b621"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29686)

  Получить количество накопленных FFT (строки в выводе PSD)

  **Форма вызова [`spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29686):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_time(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-215)

  Источник: [liquid.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2496) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29668) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29668)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ff4b52f349bbe3f).

  <a id="reading-method-capi_2ff4b52f349bbe3f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29629)

  Получите спектральную плотность мощности (PSD), размер: nfft x time.

  **Форма вызова [`spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29629):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_psd(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-239)

  Источник: [liquid.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2508) · [LMX adapter: audio.lm2:29623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29623) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29623)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_25b128b1b174af49).

  <a id="reading-method-capi_25b128b1b174af49"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29692)

  Получите длину окна, используемую в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29692):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_window_len(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-221)

  Источник: [liquid.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2499) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29668) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29668)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a23fc6ae1c0ed948).

  <a id="reading-method-capi_a23fc6ae1c0ed948"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29651)

  Получить type окна, используемый в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29651):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_wtype(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-233)

  Источник: [liquid.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2505) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bfb3946a6e919f71).

  <a id="reading-method-capi_bfb3946a6e919f71"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29657)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29657):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_print(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-196)

  Источник: [liquid.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2487) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab556dbfac7d0e64).

  <a id="reading-method-capi_ab556dbfac7d0e64"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23602)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23602):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_push(input__q input__x)
  ```

  **Реализация C:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-302)

  Источник: [liquid.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2540) · [LMX adapter: audio.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23594) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23594)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_597a80c52dbf4348).

  <a id="reading-method-capi_597a80c52dbf4348"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29664)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29664):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_reset(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-187)

  Источник: [liquid.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2483) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a702741dc04d2a8a).

  <a id="reading-method-capi_a702741dc04d2a8a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23562)

  Установите команды для выполнения непосредственно перед оператором 'plot'.

  **Форма вызова [`spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23562):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_commands(input__q input__commands)
  ```

  **Реализация C:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-275)

  Источник: [liquid.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2534) · [LMX adapter: audio.lm2:23554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23554) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23554)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5bd0548b7b31bd3).

  <a id="reading-method-capi_d5bd0548b7b31bd3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23631)

  Установите размер холста. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23631):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_dims(input__q input__width input__height)
  ```

  **Реализация C:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-265)

  Источник: [liquid.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2525) · [LMX adapter: audio.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23622) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23622)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3184edecb43f0192).

  <a id="reading-method-capi_3184edecb43f0192"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23576)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23576):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_freq(input__q input__freq)
  ```

  **Реализация C:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-245)

  Источник: [liquid.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2511) · [LMX adapter: audio.lm2:23567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23567) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1418d7612d579519).

  <a id="reading-method-capi_1418d7612d579519"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23589)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23589):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-253)

  Источник: [liquid.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2518) · [LMX adapter: audio.lm2:23580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23580) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3d035ff1c452fab).

  <a id="reading-method-capi_c3d035ff1c452fab"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23617)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23617):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-317)

  Источник: [liquid.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2547) · [LMX adapter: audio.lm2:23607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23607) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2563) · [LMX adapter: audio.lm2:23607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23607)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90c997c5d9dc5835).

  <a id="reading-method-capi_90c997c5d9dc5835"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29733)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29733):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_clear(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-178)

  Источник: [liquid.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2480) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eaf57cd9984a5bd7).

  <a id="reading-method-capi_eaf57cd9984a5bd7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29713)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29713):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_copy(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-134)

  Источник: [liquid.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2474) · [LMX adapter: audio.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29707) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29707)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07e32b6cd61376d8).

  <a id="reading-method-capi_07e32b6cd61376d8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L24905)

  Создать object spwaterfall, полностью определенный

  **Форма вызова [`spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L24905):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  **Реализация C:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-73)

  Источник: [liquid.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2456) · [LMX adapter: audio.lm2:24893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24893) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:24893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24893)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65971249dcc76731).

  <a id="reading-method-capi_65971249dcc76731"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31017)

  Создать object spwaterfall по умолчанию (окно Кайзера-Бесселя)

  **Форма вызова [`spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31017):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_create_default(input__nfft input__time)
  ```

  **Реализация C:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-122)

  Источник: [liquid.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2468) · [LMX adapter: audio.lm2:31010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31010) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:31010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31010)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_354a93103c6175f2).

  <a id="reading-method-capi_354a93103c6175f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29739)

  Уничтожить object spwaterfall, освободив всю внутренне выделенную memory.

  **Форма вызова [`spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29739):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_destroy(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-162)

  Источник: [liquid.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2477) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c45ca892b61a4c38).

  <a id="reading-method-capi_c45ca892b61a4c38"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L23644)

  Экспорт набора файлов для печати

  **Форма вызова [`spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L23644):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_export(input__q input__base)
  ```

  **Реализация C:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-331)

  Источник: [liquid.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2556) · [LMX adapter: audio.lm2:23636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23636) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23636)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1826826a9e04553).

  <a id="reading-method-capi_d1826826a9e04553"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29768)

  Получите задержку между преобразованиями, используемыми в спектральной оценке

  **Форма вызова [`spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29768):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_delay(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-227)

  Источник: [liquid.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2502) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29762) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29762)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ad83922a0057e6d).

  <a id="reading-method-capi_2ad83922a0057e6d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29774)

  Получить размер FFT (столбцы в выходных данных PSD)

  **Форма вызова [`spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29774):**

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

  Источник: [liquid.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2493) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29762) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29762)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0db5670f139b53f).

  <a id="reading-method-capi_b0db5670f139b53f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29796)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29796):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_num_samples_total(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-203)

  Источник: [liquid.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2490) · [LMX adapter: audio.lm2:29790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29790) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_09bce4a3982425ab).

  <a id="reading-method-capi_09bce4a3982425ab"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29780)

  Получить количество накопленных FFT (строки в выводе PSD)

  **Форма вызова [`spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29780):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_num_time(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-215)

  Источник: [liquid.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2496) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29762) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29762)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6da609505bda31e1).

  <a id="reading-method-capi_6da609505bda31e1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29723)

  Получите спектральную плотность мощности (PSD), размер: nfft x time.

  **Форма вызова [`spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29723):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_psd(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-239)

  Источник: [liquid.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2508) · [LMX adapter: audio.lm2:29717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29717) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29717)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cdf5b58ceaea65d).

  <a id="reading-method-capi_2cdf5b58ceaea65d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29786)

  Получите длину окна, используемую в спектральной оценке

  **Форма вызова [`spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29786):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_window_len(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-221)

  Источник: [liquid.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2499) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29762) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29762)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ab6cd14982b15cd).

  <a id="reading-method-capi_6ab6cd14982b15cd"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29745)

  Получить type окна, используемый в спектральной оценке

  **Форма вызова [`spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29745):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_wtype(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-233)

  Источник: [liquid.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2505) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2f5c75a3f6bc867).

  <a id="reading-method-capi_f2f5c75a3f6bc867"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L29751)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L29751):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_print(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-196)

  Источник: [liquid.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2487) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2067373f1d8bf1ba).

  <a id="reading-method-capi_2067373f1d8bf1ba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L23695)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L23695):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_push(input__q input__x)
  ```

  **Реализация C:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-302)

  Источник: [liquid.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2540) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23687) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23687)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94193981ade9ddcf).

  <a id="reading-method-capi_94193981ade9ddcf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29758)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29758):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_reset(input__q)
  ```

  **Реализация C:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-187)

  Источник: [liquid.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2483) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29727)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_992f9b298fbb7144).

  <a id="reading-method-capi_992f9b298fbb7144"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23656)

  Установите команды для выполнения непосредственно перед оператором 'plot'.

  **Форма вызова [`spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23656):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_commands(input__q input__commands)
  ```

  **Реализация C:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-275)

  Источник: [liquid.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2534) · [LMX adapter: audio.lm2:23648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23648) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23648)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac940a2fcb0c658c).

  <a id="reading-method-capi_ac940a2fcb0c658c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23724)

  Установите размер холста. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23724):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_dims(input__q input__width input__height)
  ```

  **Реализация C:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-265)

  Источник: [liquid.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2525) · [LMX adapter: audio.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23715) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23715)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_849244f5dd243a73).

  <a id="reading-method-capi_849244f5dd243a73"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23670)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23670):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_freq(input__q input__freq)
  ```

  **Реализация C:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-245)

  Источник: [liquid.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2511) · [LMX adapter: audio.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23661) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23661)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e29a38e6b1fefab0).

  <a id="reading-method-capi_e29a38e6b1fefab0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23683)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23683):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-253)

  Источник: [liquid.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2518) · [LMX adapter: audio.lm2:23674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23674) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c632846911db041).

  <a id="reading-method-capi_5c632846911db041"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L23710)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L23710):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_write(input__q input__x input__n)
  ```

  **Реализация C:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=ru#line-317)

  Источник: [liquid.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2547) · [LMX adapter: audio.lm2:23700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23700) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2568) · [LMX adapter: audio.lm2:23700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_44c9f9f77d924e18).

  <a id="reading-method-capi_44c9f9f77d924e18"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
