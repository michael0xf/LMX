# Осцилляторы и генерация сигналов

Осцилляторы и генерация сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Осциллятор хранит фазу и частоту и выдаёт следующий отсчёт или блок. NCO также смешивает входной сигнал с собственной фазой; генераторы потоков собирают последовательности символов и несколько источников.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4768) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-oscillators"></a>
## Осцилляторы и генерация сигналов


<a id="family-dsp-noise"></a>
### Случайные отсчёты и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y` | Точка вычисления плотности/вероятности; `awgn` и `cawgn` добавляют шум к `_x` на месте, `crandnf` записывает комплексный отсчёт в `_y`. |
| `_a`, `_b` | Для равномерного распределения — нижняя и верхняя границы; в Weibull эти параметры задают его форму и масштаб. |
| `_eta`, `_sig`, `_nstd` | Среднее и стандартное отклонение нормального распределения; `_nstd` — стандартное отклонение добавляемого шума. |
| `_alpha`, `_beta`, `_gamma`, `_g`, `_lambda`, `_m`, `_omega`, `_K` | Параметры выбранного распределения: Gamma/Weibull, интенсивность exponential, форма/мощность Nakagami или коэффициент Rice. |

- [`audio\dsp\awgn`](../../docs/core_catalog/bindings/audio.lm2#L20352)

  **Форма вызова [`awgn`](../../docs/core_catalog/bindings/audio.lm2#L20352):**

  ```lm2
  audio\dsp\liquid_dsp\awgn(input__x input__nstd)
  ```

  **Реализация C:** [randn.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=ru#line-50)

  Источник: [liquid.h:10499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10499) · [Адаптер LMX: audio.lm2:20346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20346)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dad3968b468159b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10499 (liquid_dsp: awgn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10499) · [Адаптер LMX: audio.lm2:20346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20346)

- [`audio\dsp\cawgn`](../../docs/core_catalog/bindings/audio.lm2#L22139)

  **Форма вызова [`cawgn`](../../docs/core_catalog/bindings/audio.lm2#L22139):**

  ```lm2
  audio\dsp\liquid_dsp\cawgn(input__x input__nstd)
  ```

  **Реализация C:** [randn.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=ru#line-79)

  Источник: [liquid.h:10501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10501) · [Адаптер LMX: audio.lm2:22132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22132)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24a29dcf5e9807c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10501 (liquid_dsp: cawgn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10501) · [Адаптер LMX: audio.lm2:22132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22132)

- [`audio\dsp\crandnf`](../../docs/core_catalog/bindings/audio.lm2#L30603)

  **Форма вызова [`crandnf`](../../docs/core_catalog/bindings/audio.lm2#L30603):**

  ```lm2
  audio\dsp\liquid_dsp\crandnf(input__y)
  ```

  **Реализация C:** [randn.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=ru#line-56)

  Источник: [liquid.h:10500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10500) · [Адаптер LMX: audio.lm2:30598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30598)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_696c9ffa94d382a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10500 (liquid_dsp: crandnf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10500) · [Адаптер LMX: audio.lm2:30598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30598)

- [`audio\dsp\randexpf`](../../docs/core_catalog/bindings/audio.lm2#L8656)

  Экспонента f(x) = лямбда exp{ -lambda x } где лямбда = parameter распространения, лямбда > 0 x >= 0

  **Форма вызова [`randexpf`](../../docs/core_catalog/bindings/audio.lm2#L8656):**

  ```lm2
  audio\dsp\liquid_dsp\randexpf(input__lambda)
  ```

  <a id="worked-capi_542b5682a7c3cd08"></a>
  **Пример на LMX · `randexpf`**

  Измерим отклонение результата `randexpf` от опорного значения `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\randexpf(_lambda)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспоненциальный

  </details>

  **Реализация C:** [randexp.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=ru#line-34)

  Источник: [randexp.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=ru#line-33) · [liquid.h:10505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10505) · [Адаптер LMX: audio.lm2:8650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8650)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_542b5682a7c3cd08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10510 (liquid_dsp: randexpf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10510) · [Адаптер LMX: audio.lm2:8650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8650)

- [`audio\dsp\randexpf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8963)

  Кумулятивная function распределения экспоненциальных случайных чисел

  **Форма вызова [`randexpf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8963):**

  ```lm2
  audio\dsp\liquid_dsp\randexpf_cdf(input__x input__lambda)
  ```

  **Реализация C:** [randexp.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=ru#line-69)

  Источник: [randexp.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=ru#line-68) · [liquid.h:10512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10512) · [Адаптер LMX: audio.lm2:8955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8955)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db200a03e9f28f16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10512 (liquid_dsp: randexpf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10512) · [Адаптер LMX: audio.lm2:8955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8955)

- [`audio\dsp\randexpf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8970)

  Экспоненциальная function распределения вероятностей случайных чисел

  **Форма вызова [`randexpf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8970):**

  ```lm2
  audio\dsp\liquid_dsp\randexpf_pdf(input__x input__lambda)
  ```

  **Реализация C:** [randexp.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=ru#line-53)

  Источник: [randexp.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=ru#line-52) · [liquid.h:10511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10511) · [Адаптер LMX: audio.lm2:8955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8955)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7ac70cb8cb61896).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10511 (liquid_dsp: randexpf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10511) · [Адаптер LMX: audio.lm2:8955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8955)

- [`audio\dsp\randf`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd8bb2080fccb3a0)

  MODULE : случайный (генератор чисел)

  **Форма вызова `randf`:** Объявление f() в C99 не задаёт требования к argument

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Единый генератор случайных чисел, [0,1)

  </details>

  **Реализация C:** [rand.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-34)

  Источник: [liquid.h:10476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10476) · [Описание LMX: acoustic_liquid_dsp.lmx:2354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2354) · [liquid.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10482) · [Описание LMX: acoustic_liquid_dsp.lmx:2354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2354)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd8bb2080fccb3a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10482 (liquid_dsp: randf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10482) · [Описание LMX: acoustic_liquid_dsp.lmx:2354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2354)

- [`audio\dsp\randf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8822)

  кумулятивная function распределения равномерного случайного числа

  **Форма вызова [`randf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8822):**

  ```lm2
  audio\dsp\liquid_dsp\randf_cdf(input__x)
  ```

  **Реализация C:** [rand.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-45)

  Источник: [rand.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-44) · [liquid.h:10484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10484) · [Адаптер LMX: audio.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8816)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e35c962a103a2ba9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10484 (liquid_dsp: randf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10484) · [Адаптер LMX: audio.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8816)

- [`audio\dsp\randf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8828)

  function распределения вероятностей равномерного случайного числа

  **Форма вызова [`randf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8828):**

  ```lm2
  audio\dsp\liquid_dsp\randf_pdf(input__x)
  ```

  **Реализация C:** [rand.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-39)

  Источник: [rand.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-38) · [liquid.h:10483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10483) · [Адаптер LMX: audio.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8816)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_60e32078d587760b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10483 (liquid_dsp: randf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10483) · [Адаптер LMX: audio.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8816)

- [`audio\dsp\randgammaf`](../../docs/core_catalog/bindings/audio.lm2#L8556)

  Гамма x^(a-1) exp(-x/b) f(x) = ------------------- Гамма(a) b^a где a = альфа: parameter формы, a > 0 b = бета: parameter масштаба, b > 0 Гамма(z) = обычная гамма-function x >= 0

  **Форма вызова [`randgammaf`](../../docs/core_catalog/bindings/audio.lm2#L8556):**

  ```lm2
  audio\dsp\liquid_dsp\randgammaf(input__alpha input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Гамма-распределение

  </details>

  **Реализация C:** [randgamma.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=ru#line-33)

  Источник: [randgamma.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=ru#line-23) · [liquid.h:10525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10525) · [Адаптер LMX: audio.lm2:8540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8540)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ee6df3c2b3df618).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10534 (liquid_dsp: randgammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10534) · [Адаптер LMX: audio.lm2:8540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8540)

- [`audio\dsp\randgammaf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8920)

  Кумулятивная function распределения гамма-распределения F(x) = гамма(a,x/b) / Gamma(a), где a = альфа, альфа > 0 b = бета, бета > 0 gamma(a,z) = нижняя неполная гамма-function Gamma(z) = обычная гамма-function

  **Форма вызова [`randgammaf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8920):**

  ```lm2
  audio\dsp\liquid_dsp\randgammaf_cdf(input__x input__alpha input__beta)
  ```

  **Реализация C:** [randgamma.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=ru#line-106)

  Источник: [randgamma.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=ru#line-98) · [liquid.h:10536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10536) · [Адаптер LMX: audio.lm2:8909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8909)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_951d887a902d8082).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10536 (liquid_dsp: randgammaf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10536) · [Адаптер LMX: audio.lm2:8909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8909)

- [`audio\dsp\randgammaf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8929)

  Кумулятивная function распределения гамма-распределения x^(a-1) exp{-x/b) f(x) = ------------------- Gamma(a) b^a где a = альфа, a > 0 b = бета, b > 0 Гамма(z) = обычная гамма-function x >= 0

  **Форма вызова [`randgammaf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8929):**

  ```lm2
  audio\dsp\liquid_dsp\randgammaf_pdf(input__x input__alpha input__beta)
  ```

  **Реализация C:** [randgamma.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=ru#line-74)

  Источник: [randgamma.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=ru#line-65) · [liquid.h:10535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10535) · [Адаптер LMX: audio.lm2:8909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8909)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f816bae48d93bcf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10535 (liquid_dsp: randgammaf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10535) · [Адаптер LMX: audio.lm2:8909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8909)

- [`audio\dsp\randnakmf`](../../docs/core_catalog/bindings/audio.lm2#L8669)

  Nakagami-m f(x) = (2/Gamma(m)) (m/omega)^m x^(2m-1) exp{-(m/omega)x^2} где m : parameter формы, m >= 0.5 omega : parameter распространения, omega > 0 Gamma(z): обычная полная гамма-function x >= 0

  **Форма вызова [`randnakmf`](../../docs/core_catalog/bindings/audio.lm2#L8669):**

  ```lm2
  audio\dsp\liquid_dsp\randnakmf(input__m input__omega)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Распределение Накагами-м

  </details>

  **Реализация C:** [randnakm.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=ru#line-33)

  Источник: [randnakm.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=ru#line-23) · [liquid.h:10538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10538) · [Адаптер LMX: audio.lm2:8660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_477ffe7e1020afa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10545 (liquid_dsp: randnakmf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10545) · [Адаптер LMX: audio.lm2:8660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8660)

- [`audio\dsp\randnakmf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8985)

  Кумулятивная function распределения распределения Накагами-м F(x) = гамма(m, x^2 m / omega) / Gamma(m), где gamma(z,a) = нижняя неполная гамма-function Gamma(z) = обычная гамма-function

  **Форма вызова [`randnakmf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8985):**

  ```lm2
  audio\dsp\liquid_dsp\randnakmf_cdf(input__x input__m input__omega)
  ```

  **Реализация C:** [randnakm.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=ru#line-92)

  Источник: [randnakm.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=ru#line-86) · [liquid.h:10547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10547) · [Адаптер LMX: audio.lm2:8974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8974)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c459dce503ae581c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10547 (liquid_dsp: randnakmf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10547) · [Адаптер LMX: audio.lm2:8974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8974)

- [`audio\dsp\randnakmf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8995)

  function распределения вероятностей распределения Накагами-м Накагами-м f(x) = (2/Gamma(m)) (m/omega)^m x^(2m-1) exp{-(m/omega)x^2} где m : parameter формы, m >= 0.5 omega : parameter распространения, omega > 0 Gamma(z): обычная полная гамма-function x >= 0

  **Форма вызова [`randnakmf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8995):**

  ```lm2
  audio\dsp\liquid_dsp\randnakmf_pdf(input__x input__m input__omega)
  ```

  **Реализация C:** [randnakm.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=ru#line-62)

  Источник: [randnakm.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=ru#line-54) · [liquid.h:10546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10546) · [Адаптер LMX: audio.lm2:8974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8974)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_45254f3c59277f04).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10546 (liquid_dsp: randnakmf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10546) · [Адаптер LMX: audio.lm2:8974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8974)

- [`audio\dsp\randnf`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f693373e764aca09)

  Генератор случайных чисел Гаусса, N(0,1) f(x) = 1/sqrt(2*pi*sigma^2) * exp{-(x-eta)^2/(2*sigma^2)}

  **Форма вызова `randnf`:** Объявление f() в C99 не задаёт требования к argument

  <details>
  <summary>Подробности из документации библиотеки</summary>

  где эта = среднее сигма = стандартное отклонение

  </details>

  **Реализация C:** [randn.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=ru#line-34)

  Источник: [liquid.h:10491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10491) · [Описание LMX: acoustic_liquid_dsp.lmx:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2363) · [liquid.h:10498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10498) · [Описание LMX: acoustic_liquid_dsp.lmx:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f693373e764aca09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10498 (liquid_dsp: randnf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10498) · [Описание LMX: acoustic_liquid_dsp.lmx:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2363)

- [`audio\dsp\randnf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8943)

  Кумулятивная function распределения случайных чисел Гаусса

  **Форма вызова [`randnf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8943):**

  ```lm2
  audio\dsp\liquid_dsp\randnf_cdf(input__x input__eta input__sig)
  ```

  **Реализация C:** [randn.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=ru#line-101)

  Источник: [randn.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=ru#line-100) · [liquid.h:10503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10503) · [Адаптер LMX: audio.lm2:8933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8933)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a8d6104cfb1923e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10503 (liquid_dsp: randnf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10503) · [Адаптер LMX: audio.lm2:8933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8933)

- [`audio\dsp\randnf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8951)

  function распределения вероятностей случайных чисел Гаусса

  **Форма вызова [`randnf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8951):**

  ```lm2
  audio\dsp\liquid_dsp\randnf_pdf(input__x input__eta input__sig)
  ```

  **Реализация C:** [randn.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=ru#line-85)

  Источник: [randn.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=ru#line-84) · [liquid.h:10502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10502) · [Адаптер LMX: audio.lm2:8933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8933)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0fa8c5cb4e465f23).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10502 (liquid_dsp: randnf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10502) · [Адаптер LMX: audio.lm2:8933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8933)

- [`audio\dsp\randricekf`](../../docs/core_catalog/bindings/audio.lm2#L8524)

  Рис-K f(x) = (x/sigma^2) exp{ -(x^2+s^2)/(2sigma^2) } I0( x s / sigma^2 ) где s = sqrt( omega*K/(K+1) ) sigma = sqrt(0.5 omega/(K+1)) и K = parameter формы omega = parameter распространения I0 = модифицированная function Бесселя первого рода x >= 0

  **Форма вызова [`randricekf`](../../docs/core_catalog/bindings/audio.lm2#L8524):**

  ```lm2
  audio\dsp\liquid_dsp\randricekf(input__K input__omega)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Рис-К

  </details>

  **Реализация C:** [randricek.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=ru#line-34)

  Источник: [randricek.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=ru#line-33) · [liquid.h:10549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10549) · [Адаптер LMX: audio.lm2:8514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8514)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_51f879c1f9ee545f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10559 (liquid_dsp: randricekf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10559) · [Адаптер LMX: audio.lm2:8514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8514)

- [`audio\dsp\randricekf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8848)

  Кумулятивная function распределения случайных чисел Райса-К

  **Форма вызова [`randricekf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8848):**

  ```lm2
  audio\dsp\liquid_dsp\randricekf_cdf(input__x input__K input__omega)
  ```

  **Реализация C:** [randricek.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=ru#line-83)

  Источник: [randricek.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=ru#line-82) · [liquid.h:10560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10560) · [Адаптер LMX: audio.lm2:8838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e0f30b3fde2b9ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10560 (liquid_dsp: randricekf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10560) · [Адаптер LMX: audio.lm2:8838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8838)

- [`audio\dsp\randricekf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8858)

  function распределения вероятностей случайных чисел Rice-K f(x) = (x/sigma^2) exp{ -(x^2+s^2)/(2sigma^2) } I0( x s / sigma^2 ) где s = sqrt( omega*K/(K+1) ) sigma = sqrt(0.5 omega/(K+1)) и K = parameter формы omega = parameter распространения I0 = модифицированная function Бесселя первого рода x >= 0

  **Форма вызова [`randricekf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8858):**

  ```lm2
  audio\dsp\liquid_dsp\randricekf_pdf(input__x input__K input__omega)
  ```

  **Реализация C:** [randricek.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=ru#line-56)

  Источник: [randricek.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=ru#line-46) · [liquid.h:10561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10561) · [Адаптер LMX: audio.lm2:8838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df26af60b1a4c838).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10561 (liquid_dsp: randricekf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10561) · [Адаптер LMX: audio.lm2:8838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8838)

- [`audio\dsp\randuf`](../../docs/core_catalog/bindings/audio.lm2#L8536)

  Равномерный генератор случайных чисел с произвольными границами, [a,b)

  **Форма вызова [`randuf`](../../docs/core_catalog/bindings/audio.lm2#L8536):**

  ```lm2
  audio\dsp\liquid_dsp\randuf(input__a input__b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  равномерный генератор случайных чисел с произвольными границами

  </details>

  **Реализация C:** [rand.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-57)

  Источник: [rand.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-56) · [liquid.h:10486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10486) · [Адаптер LMX: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8528)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6be4c30cb94a7124).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10487 (liquid_dsp: randuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10487) · [Адаптер LMX: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8528)

- [`audio\dsp\randuf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8872)

  кумулятивная function распределения равномерного случайного числа

  **Форма вызова [`randuf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8872):**

  ```lm2
  audio\dsp\liquid_dsp\randuf_cdf(input__x input__a input__b)
  ```

  **Реализация C:** [rand.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-83)

  Источник: [rand.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-82) · [liquid.h:10489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10489) · [Адаптер LMX: audio.lm2:8862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8862)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97d54f39ace981cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10489 (liquid_dsp: randuf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10489) · [Адаптер LMX: audio.lm2:8862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8862)

- [`audio\dsp\randuf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8880)

  function распределения вероятностей равномерного случайного числа

  **Форма вызова [`randuf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8880):**

  ```lm2
  audio\dsp\liquid_dsp\randuf_pdf(input__x input__a input__b)
  ```

  **Реализация C:** [rand.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-69)

  Источник: [rand.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=ru#line-68) · [liquid.h:10488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10488) · [Адаптер LMX: audio.lm2:8862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8862)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8dba88d10d49a849).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10488 (liquid_dsp: randuf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10488) · [Адаптер LMX: audio.lm2:8862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8862)

- [`audio\dsp\randweibf`](../../docs/core_catalog/bindings/audio.lm2#L8571)

  Weibull f(x) = (a/b) (x/b)^(a-1) exp{ -(x/b)^a } где a = альфа: parameter формы b = бета: parameter масштабирования g = гамма: parameter местоположения (порога)

  **Форма вызова [`randweibf`](../../docs/core_catalog/bindings/audio.lm2#L8571):**

  ```lm2
  audio\dsp\liquid_dsp\randweibf(input__alpha input__beta input__gamma)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вейбулл

  </details>

  **Реализация C:** [randweib.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=ru#line-34)

  Источник: [randweib.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=ru#line-33) · [liquid.h:10514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10514) · [Адаптер LMX: audio.lm2:8560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8560)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4b1fc66dc08663e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10521 (liquid_dsp: randweibf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10521) · [Адаптер LMX: audio.lm2:8560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8560)

- [`audio\dsp\randweibf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8896)

  Кумулятивная function распределения случайных чисел Вейбулла

  **Форма вызова [`randweibf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8896):**

  ```lm2
  audio\dsp\liquid_dsp\randweibf_cdf(input__x input__a input__b input__g)
  ```

  **Реализация C:** [randweib.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=ru#line-80)

  Источник: [randweib.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=ru#line-79) · [liquid.h:10523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10523) · [Адаптер LMX: audio.lm2:8884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c726a7c44a7f4cfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10523 (liquid_dsp: randweibf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10523) · [Адаптер LMX: audio.lm2:8884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8884)

- [`audio\dsp\randweibf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8905)

  function распределения вероятностей случайных чисел Вейбулла

  **Форма вызова [`randweibf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8905):**

  ```lm2
  audio\dsp\liquid_dsp\randweibf_pdf(input__x input__a input__b input__g)
  ```

  **Реализация C:** [randweib.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=ru#line-56)

  Источник: [randweib.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=ru#line-55) · [liquid.h:10522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10522) · [Адаптер LMX: audio.lm2:8884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aad6bbb1cf6c5f08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10522 (liquid_dsp: randweibf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10522) · [Адаптер LMX: audio.lm2:8884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8884)

<a id="family-dsp-channel"></a>
### Модель канала

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_noise_floor`, `_snr` | Уровень шума и отношение сигнал/шум в dB для модели AWGN-канала. |

- [`audio\dsp\channel_cccf_add_awgn`](../../docs/core_catalog/bindings/audio.lm2#L11820)

  Включить аддитивное ухудшение белого гауссовского шума

  **Форма вызова [`channel_cccf_add_awgn`](../../docs/core_catalog/bindings/audio.lm2#L11820):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_add_awgn(input__q input__noise_floor input__snr)
  ```

  <a id="worked-capi_784076de596d9841"></a>
  **Пример на LMX · `channel_cccf_add_awgn`**

  Сверим ответ `channel_cccf_add_awgn` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\channel_cccf_add_awgn(_q _noise_floor _snr)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [channel.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-139)

  Источник: [liquid.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1169) · [Адаптер LMX: audio.lm2:11810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11810) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [Адаптер LMX: audio.lm2:11810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11810)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_784076de596d9841).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1219 (liquid_dsp: channel_cccf_add_awgn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [Адаптер LMX: audio.lm2:11810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11810)

<a id="family-dsp-dds"></a>
### Синтез и перенос частоты DDS

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_num_stages` | Число каскадов: отношение частот равно `2^_num_stages`. |
| `_fc`, `_bw`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\dds_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6244)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`dds_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6244):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_copy(input__q)
  ```

  **Реализация C:** [dds.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-145)

  Источник: [liquid.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5388) · [Адаптер LMX: audio.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6238) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6238)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_265081667e7a9401).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5437 (liquid_dsp: dds_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6238)

- [`audio\dsp\dds_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26147)

  Создайте object цифрового синтезатора

  **Форма вызова [`dds_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26147):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_create(input__num_stages input__fc input__bw input__as)
  ```

  **Реализация C:** [dds.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-67)

  Источник: [liquid.h:5378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5378) · [Адаптер LMX: audio.lm2:26135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26135) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:26135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26135)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dd98602e11a7fc5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5437 (liquid_dsp: dds_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:26135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26135)

- [`audio\dsp\dds_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6264)

  Уничтожить object цифрового синтезатора

  **Форма вызова [`dds_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6264):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_destroy(input__q)
  ```

  **Реализация C:** [dds.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-179)

  Источник: [liquid.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5391) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0bf688d83e5f94d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5437 (liquid_dsp: dds_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258)

- [`audio\dsp\dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L6292)

  Получить количество состояний полузоны в object DDS.

  **Форма вызова [`dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L6292):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_get_num_stages(input__q)
  ```

  <a id="worked-capi_9f13e642e4f943d1"></a>
  **Пример на LMX · `dds_cccf_get_num_stages`**

  Сравним результат `dds_cccf_get_num_stages` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\dds_cccf_get_num_stages(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [dds.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-256)

  Источник: [liquid.h:5412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5412) · [Адаптер LMX: audio.lm2:6280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6280) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f13e642e4f943d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5437 (liquid_dsp: dds_cccf_get_num_stages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6280)

- [`audio\dsp\dds_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12142)

  Получите выходное масштабирование для синтезатора

  **Форма вызова [`dds_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12142):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [dds.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-248)

  Источник: [liquid.h:5406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5406) · [Адаптер LMX: audio.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12134) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5881669189f0de50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5437 (liquid_dsp: dds_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12134)

- [`audio\dsp\dds_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6270)

  Распечатать внутренние данные object синтезатора

  **Форма вызова [`dds_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6270):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_print(input__q)
  ```

  **Реализация C:** [dds.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-206)

  Источник: [liquid.h:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5394) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d620c9addccde652).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5437 (liquid_dsp: dds_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258)

- [`audio\dsp\dds_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6276)

  Сбросить внутренние параметры object синтезатора

  **Форма вызова [`dds_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6276):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_reset(input__q)
  ```

  **Реализация C:** [dds.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-223)

  Источник: [liquid.h:5397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5397) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_56fbea64bfa8b133).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5437 (liquid_dsp: dds_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6258)

- [`audio\dsp\dds_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12114)

  Установить масштабирование вывода для синтезатора

  **Форма вызова [`dds_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12114):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [dds.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-238)

  Источник: [liquid.h:5400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5400) · [Адаптер LMX: audio.lm2:12106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12106) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:12106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12106)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f751b8091cb21a50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:5437 (liquid_dsp: dds_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [Адаптер LMX: audio.lm2:12106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12106)

<a id="family-dsp-modem"></a>
### Символьная модуляция

**Аргументы:** `_q` — Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние.

- [`audio\dsp\modem_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L28445)

  Сгенерируйте случайный символ для модуляции

  **Форма вызова [`modem_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L28445):**

  ```lm2
  audio\dsp\liquid_dsp\modem_gen_rand_sym(input__q)
  ```

  <a id="worked-capi_e0b33ad8a211e736"></a>
  **Пример на LMX · `modem_gen_rand_sym`**

  Сверим ответ `modem_gen_rand_sym` с контрольным значением `expected` того же типа.

  ```lm2
  uint: observed := audio\dsp\liquid_dsp\modem_gen_rand_sym(_q)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [modem.shim.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=ru#line-48)

  Источник: [liquid.h:8905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8905) · [Адаптер LMX: audio.lm2:28439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28439) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28439)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0b33ad8a211e736).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8966 (liquid_dsp: modem_gen_rand_sym)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8966) · [Адаптер LMX: audio.lm2:28439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28439)

- [`audio\dsp\modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L28531)

  Сгенерируйте случайный символ для модуляции

  **Форма вызова [`modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L28531):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_gen_rand_sym(input__q)
  ```

  **Реализация C:** [modem_common.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=ru#line-367)

  Источник: [liquid.h:8905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8905) · [Адаптер LMX: audio.lm2:28525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28525) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28525)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d53bb26e665ccbad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8965 (liquid_dsp: modemcf_gen_rand_sym)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8965) · [Адаптер LMX: audio.lm2:28525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28525)

<a id="family-dsp-msource"></a>
### Несколько источников сигнала

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_id` | Идентификатор источника внутри генератора нескольких сигналов. |
| `_fc`, `_bw`, `_gain` | Центральная частота и полоса относительно частоты дискретизации; усиление источника `_gain` задаётся в dB. |
| `_k`, `_m`, `_bt`, `_beta`, `_ms` | Параметры импульсного/символьного сигнала: отсчёты на символ, задержка, bandwidth–time, roll-off и схема модуляции. |
| `_buf`, `_num_samples` | Выходной буфер из `_num_samples` комплексных отсчётов суммарного сигнала. |
| `_userdata`, `_callback` | Пользовательский генератор отсчётов и передаваемые ему данные. |

- [`audio\dsp\msourcecf_add_chirp`](../../docs/core_catalog/bindings/audio.lm2#L18204)

  Добавить чириканье в генератор сигналов, возвращающее идентификатор сигнала _single: запустить одиночный чириканье? или неоднократно

  **Форма вызова [`msourcecf_add_chirp`](../../docs/core_catalog/bindings/audio.lm2#L18204):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_chirp(input__q input__fc input__bw input__gain input__duration input__negate input__repeat)
  ```

  **Реализация C:** [msource.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-213)

  Источник: [liquid.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7535) · [Адаптер LMX: audio.lm2:18185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18185) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18185)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70ae7286f01fb731).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_add_chirp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18185)

- [`audio\dsp\msourcecf_add_fsk`](../../docs/core_catalog/bindings/audio.lm2#L18294)

  Добавить источник сигнала модема с частотной манипуляцией, возвращающий идентификатор сигнала

  **Форма вызова [`msourcecf_add_fsk`](../../docs/core_catalog/bindings/audio.lm2#L18294):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_fsk(input__q input__fc input__bw input__gain input__m input__k)
  ```

  **Реализация C:** [msource.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-253)

  Источник: [liquid.h:7571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7571) · [Адаптер LMX: audio.lm2:18277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18277) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18277)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70c13d2ac97b678c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_add_fsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18277)

- [`audio\dsp\msourcecf_add_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L18272)

  Добавьте источник сигнала модема GMSK, возвращающий идентификатор сигнала.

  **Форма вызова [`msourcecf_add_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L18272):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_gmsk(input__q input__fc input__bw input__gain input__m input__bt)
  ```

  **Реализация C:** [msource.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-267)

  Источник: [liquid.h:7583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7583) · [Адаптер LMX: audio.lm2:18255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18255) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18255)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d0b5d16949eacce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_add_gmsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18255)

- [`audio\dsp\msourcecf_add_modem`](../../docs/core_catalog/bindings/audio.lm2#L18228)

  Добавить источник сигнала модема, возвращая идентификатор сигнала

  **Форма вызова [`msourcecf_add_modem`](../../docs/core_catalog/bindings/audio.lm2#L18228):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_modem(input__q input__fc input__bw input__gain input__ms input__m input__beta)
  ```

  **Реализация C:** [msource.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-238)

  Источник: [liquid.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7558) · [Адаптер LMX: audio.lm2:18209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18209) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18209)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_45430c49b2886ff1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_add_modem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18209)

- [`audio\dsp\msourcecf_add_noise`](../../docs/core_catalog/bindings/audio.lm2#L18171)

  Добавьте источник шума в генератор сигналов, возвращая идентификатор сигнала _nstd: ...

  **Форма вызова [`msourcecf_add_noise`](../../docs/core_catalog/bindings/audio.lm2#L18171):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_noise(input__q input__fc input__bw input__gain)
  ```

  **Реализация C:** [msource.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-227)

  Источник: [liquid.h:7548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7548) · [Адаптер LMX: audio.lm2:18159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18159) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18159)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_79f459164369ee09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_add_noise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18159)

- [`audio\dsp\msourcecf_add_tone`](../../docs/core_catalog/bindings/audio.lm2#L18180)

  Добавить тон в генератор сигналов, возвращая идентификатор сигнала

  **Форма вызова [`msourcecf_add_tone`](../../docs/core_catalog/bindings/audio.lm2#L18180):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_tone(input__q input__fc input__bw input__gain)
  ```

  **Реализация C:** [msource.proto.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-202)

  Источник: [liquid.h:7529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7529) · [Адаптер LMX: audio.lm2:18159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18159) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18159)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_126058dda8bcca07).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_add_tone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18159)

- [`audio\dsp\msourcecf_add_user`](../../docs/core_catalog/bindings/audio.lm2#L18250)

  Добавить пользовательский генератор сигналов

  **Форма вызова [`msourcecf_add_user`](../../docs/core_catalog/bindings/audio.lm2#L18250):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_user(input__q input__fc input__bw input__gain input__userdata input__callback)
  ```

  **Реализация C:** [msource.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-189)

  Источник: [liquid.h:7521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7521) · [Адаптер LMX: audio.lm2:18233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18233) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18233)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06a5031f69cb40d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_add_user)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18233)

- [`audio\dsp\msourcecf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28708)

  Рекурсивно копировать object, включая все внутренние object и состояние.

  **Форма вызова [`msourcecf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28708):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_copy(input__q)
  ```

  **Реализация C:** [msource.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-118)

  Источник: [liquid.h:7500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7500) · [Адаптер LMX: audio.lm2:28702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28702) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28702)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_52c5d65ba1ef6d4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28702)

- [`audio\dsp\msourcecf_create`](../../docs/core_catalog/bindings/audio.lm2#L27248)

  Создайте object msource, указав parameter канализатора.

  **Форма вызова [`msourcecf_create`](../../docs/core_catalog/bindings/audio.lm2#L27248):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_create(input__M input__m input__as)
  ```

  **Реализация C:** [msource.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-74)

  Источник: [liquid.h:7492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7492) · [Адаптер LMX: audio.lm2:27238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27238) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:27238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27238)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a6709f85606b038b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:27238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27238)

- [`audio\dsp\msourcecf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29359)

  Создайте object msource по умолчанию с parameter по умолчанию: M = 1200, m = 4, as = 60.

  **Форма вызова [`msourcecf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29359):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_create_default()
  ```

  **Реализация C:** [msource.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-112)

  Источник: [liquid.h:7503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7503) · [Адаптер LMX: audio.lm2:29353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29353) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:29353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29353)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cf44627abb5e2c56).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:29353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29353)

- [`audio\dsp\msourcecf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28718)

  Уничтожить object msource

  **Форма вызова [`msourcecf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28718):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_destroy(input__q)
  ```

  **Реализация C:** [msource.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-145)

  Источник: [liquid.h:7507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7507) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2c6bd669476a3d25).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712)

- [`audio\dsp\msourcecf_disable`](../../docs/core_catalog/bindings/audio.lm2#L18307)

  Отключить источник сигнала с определенным идентификатором

  **Форма вызова [`msourcecf_disable`](../../docs/core_catalog/bindings/audio.lm2#L18307):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_disable(input__q input__id)
  ```

  **Реализация C:** [msource.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-323)

  Источник: [liquid.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7604) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_888b9ac4b8bf5f10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

- [`audio\dsp\msourcecf_enable`](../../docs/core_catalog/bindings/audio.lm2#L18314)

  Включить источник сигнала с определенным идентификатором

  **Форма вызова [`msourcecf_enable`](../../docs/core_catalog/bindings/audio.lm2#L18314):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_enable(input__q input__id)
  ```

  **Реализация C:** [msource.proto.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-312)

  Источник: [liquid.h:7600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7600) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_605fe3e918a63f23).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

- [`audio\dsp\msourcecf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18365)

  Получить offset несущей для сигнала _fc: нормализованное offset несущей частоты.

  **Форма вызова [`msourcecf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18365):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_get_frequency(input__q input__id input__dphi)
  ```

  **Реализация C:** [msource.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-406)

  Источник: [liquid.h:7645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7645) · [Адаптер LMX: audio.lm2:18355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18355) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18355)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dc23c95a047de57e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_get_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18355)

- [`audio\dsp\msourcecf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L18379)

  Получить усиление в децибелах по сигналу

  **Форма вызова [`msourcecf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L18379):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_get_gain(input__q input__id input__gain)
  ```

  **Реализация C:** [msource.proto.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-373)

  Источник: [liquid.h:7629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7629) · [Адаптер LMX: audio.lm2:18369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18369) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18369)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b670a72bee5c138).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18369)

- [`audio\dsp\msourcecf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L28740)

  Получить количество сэмплов, сгенерированных object на данный момент. _return: количество сгенерированных сэмплов во временной области.

  **Форма вызова [`msourcecf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L28740):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_get_num_samples(input__q)
  ```

  <a id="worked-capi_2152903379d67d4d"></a>
  **Пример на LMX · `msourcecf_get_num_samples`**

  Сравним результат `msourcecf_get_num_samples` с порогом 16, включая саму границу.

  ```lm2
  ulonglong: measured := audio\dsp\liquid_dsp\msourcecf_get_num_samples(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [msource.proto.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-335)

  Источник: [liquid.h:7608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7608) · [Адаптер LMX: audio.lm2:28734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28734) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28734)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2152903379d67d4d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_get_num_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28734)

- [`audio\dsp\msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/audio.lm2#L18394)

  Получить количество образцов, сгенерированных конкретным источником на данный момент

  **Форма вызова [`msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/audio.lm2#L18394):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_get_num_samples_source(input__q input__id input__num_samples)
  ```

  **Реализация C:** [msource.proto.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-341)

  Источник: [liquid.h:7613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7613) · [Адаптер LMX: audio.lm2:18384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18384) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18384)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2eae4716152e4fe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_get_num_samples_source)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18384)

- [`audio\dsp\msourcecf_print`](../../docs/core_catalog/bindings/audio.lm2#L28724)

  Распечатать object msource

  **Форма вызова [`msourcecf_print`](../../docs/core_catalog/bindings/audio.lm2#L28724):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_print(input__q)
  ```

  **Реализация C:** [msource.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-176)

  Источник: [liquid.h:7510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7510) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9e5864d25758cae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712)

- [`audio\dsp\msourcecf_remove`](../../docs/core_catalog/bindings/audio.lm2#L18321)

  Удалить сигнал с определенным идентификатором, вернув 0 в случае успеха.

  **Форма вызова [`msourcecf_remove`](../../docs/core_catalog/bindings/audio.lm2#L18321):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_remove(input__q input__id)
  ```

  **Реализация C:** [msource.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-281)

  Источник: [liquid.h:7594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7594) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bfc7ae33594d8b05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

- [`audio\dsp\msourcecf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28730)

  Сбросить object msource

  **Форма вызова [`msourcecf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28730):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_reset(input__q)
  ```

  **Реализация C:** [msource.proto.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-168)

  Источник: [liquid.h:7513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7513) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3359379434d7dab7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:28712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28712)

- [`audio\dsp\msourcecf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18336)

  Установите offset несущей для сигнала _fc : нормализованное offset несущей частоты, -0.5 <= _fc <= 0.5

  **Форма вызова [`msourcecf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18336):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_set_frequency(input__q input__id input__dphi)
  ```

  **Реализация C:** [msource.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-390)

  Источник: [liquid.h:7637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7637) · [Адаптер LMX: audio.lm2:18326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18326) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18326)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_384375ed75061c17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_set_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18326)

- [`audio\dsp\msourcecf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L18350)

  Установить усиление сигнала в децибелах

  **Форма вызова [`msourcecf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L18350):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_set_gain(input__q input__id input__gain)
  ```

  **Реализация C:** [msource.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-357)

  Источник: [liquid.h:7621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7621) · [Адаптер LMX: audio.lm2:18340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18340) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18340)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06ec6e00d2750e3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18340)

- [`audio\dsp\msourcecf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L18409)

  Записать блок выборок в output buffer

  **Форма вызова [`msourcecf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L18409):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_write_samples(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [msource.proto.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=ru#line-423)

  Источник: [liquid.h:7653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7653) · [Адаптер LMX: audio.lm2:18399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18399) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18399)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ecb44b0a80b7b5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7661 (liquid_dsp: msourcecf_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7661) · [Адаптер LMX: audio.lm2:18399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18399)

<a id="family-dsp-nco"></a>
### Фаза, частота и смешивание

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_dtheta`, `_step` | Частота или её приращение в радианах на отсчёт. |
| `_phi`, `_dphi` | Фаза, её приращение либо ошибка PLL в радианах. |
| `_x`, `_y`, `_n` | При смешивании — входные и выходные отсчёты и длина блока; в `vcodirect_frequency` `_n/_m` задаёт долю частоты дискретизации. |
| `_s`, `_c` | Места для синуса и косинуса текущей фазы. |
| `_bw`, `_type` | Полоса PLL и тип генератора NCO. |

- [`audio\dsp\nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18628)

  Отрегулируйте частоту object nco с помощью размера шага в радианах на выборку.

  **Форма вызова [`nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18628):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_adjust_frequency(input__q input__step)
  ```

  **Реализация C:** [nco.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-302)

  Источник: [liquid.h:9902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9902) · [Адаптер LMX: audio.lm2:18620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18620) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18620)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4010f8e8c451c456).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_adjust_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18620)

- [`audio\dsp\nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L18584)

  Отрегулируйте фазу object nco на шаг \(\Delta \phi\) радиан.

  **Форма вызова [`nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L18584):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_adjust_phase(input__q input__dphi)
  ```

  **Реализация C:** [nco.proto.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-326)

  Источник: [liquid.h:9917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9917) · [Адаптер LMX: audio.lm2:18576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18576) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac6ef58d711f0fb9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_adjust_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18576)

- [`audio\dsp\nco_crcf_cexpf`](../../docs/core_catalog/bindings/audio.lm2#L18707)

  Вычислите комплексный экспоненциальный выходной сигнал с учетом внутренней фазы

  **Форма вызова [`nco_crcf_cexpf`](../../docs/core_catalog/bindings/audio.lm2#L18707):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_cexpf(input__q input__y)
  ```

  **Реализация C:** [nco.proto.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-520)

  Источник: [liquid.h:9956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9956) · [Адаптер LMX: audio.lm2:18699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18699) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa653f01b8113871).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_cexpf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18699)

- [`audio\dsp\nco_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29174)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`nco_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29174):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_copy(input__q)
  ```

  **Реализация C:** [nco.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-177)

  Источник: [liquid.h:9880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9880) · [Адаптер LMX: audio.lm2:29167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29167) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29167)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e2b1f4bb1c02955f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29167)

- [`audio\dsp\nco_crcf_cos`](../../docs/core_catalog/bindings/audio.lm2#L29185)

  Вычислите выходной косинус, учитывая внутреннюю фазу

  **Форма вызова [`nco_crcf_cos`](../../docs/core_catalog/bindings/audio.lm2#L29185):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_cos(input__q)
  ```

  **Реализация C:** [nco.proto.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-469)

  Источник: [liquid.h:9945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9945) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb51f836f0a7b936).

  **По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_cos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178)

- [`audio\dsp\nco_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L10734)

  Создайте object nco с фазой с фиксированной или с плавающей запятой.

  **Форма вызова [`nco_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L10734):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_create(input__type)
  ```

  **Реализация C:** [nco.proto.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-98)

  Источник: [liquid.h:9876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9876) · [Адаптер LMX: audio.lm2:10728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10728) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:10728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10728)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cdf380984b5b252).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:10728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10728)

- [`audio\dsp\nco_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29217)

  Уничтожить object nco, освободив всю внутренне выделенную memory.

  **Форма вызова [`nco_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29217):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_destroy(input__q)
  ```

  **Реализация C:** [nco.proto.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-205)

  Источник: [liquid.h:9883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9883) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e4b58c10cd74213).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

- [`audio\dsp\nco_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L29192)

  Получить частоту object nco в радианах на выборку

  **Форма вызова [`nco_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L29192):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_get_frequency(input__q)
  ```

  **Реализация C:** [nco.proto.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-361)

  Источник: [liquid.h:9893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9893) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3e718ea2fe799b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_get_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178)

- [`audio\dsp\nco_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L29199)

  Получить фазу object nco в радианах

  **Форма вызова [`nco_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L29199):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_get_phase(input__q)
  ```

  **Реализация C:** [nco.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-351)

  Источник: [liquid.h:9908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9908) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_897618694965e4d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_get_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178)

- [`audio\dsp\nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18694)

  Получить частоту object nco как долю частоты дискретизации (n/m)

  **Форма вызова [`nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18694):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_get_vcodirect_frequency(input__q input__n input__m)
  ```

  **Реализация C:** [nco.proto.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-372)

  Источник: [liquid.h:9923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9923) · [Адаптер LMX: audio.lm2:18685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18685) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18685)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_27587cacfa802ec4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_get_vcodirect_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18685)

- [`audio\dsp\nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L18725)

  Поворот входного вектора вниз на угол NCO (шаг). Обратите внимание, что это *действительно* регулирует внутреннюю фазу по мере того, как сигнал проходит через каждую входную выборку.

  **Форма вызова [`nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L18725):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_mix_block_down(input__q input__x input__y input__n)
  ```

  **Реализация C:** [nco.proto.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-656)

  Источник: [liquid.h:10006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10006) · [Адаптер LMX: audio.lm2:18712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18712) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb57942dc90471f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_mix_block_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18712)

- [`audio\dsp\nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L18735)

  Поворот входного вектора вверх на угол NCO (шаг). Обратите внимание, что это *действительно* регулирует внутреннюю фазу по мере того, как сигнал проходит через каждую входную выборку.

  **Форма вызова [`nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L18735):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_mix_block_up(input__q input__x input__y input__n)
  ```

  **Реализация C:** [nco.proto.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-617)

  Источник: [liquid.h:9994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9994) · [Адаптер LMX: audio.lm2:18712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18712) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e10d1ce50114d40).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_mix_block_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18712)

- [`audio\dsp\nco_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L18657)

  Поверните входной образец вниз на угол nco. Обратите внимание, что это не регулирует внутреннюю фазу или частоту.

  **Форма вызова [`nco_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L18657):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_mix_down(input__q input__x input__y)
  ```

  **Реализация C:** [nco.proto.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-596)

  Источник: [liquid.h:9985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9985) · [Адаптер LMX: audio.lm2:18647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18647) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18647)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bec9da87d1798685).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_mix_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18647)

- [`audio\dsp\nco_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L18665)

  Поверните входной образец вверх на угол nco. Обратите внимание, что это не регулирует внутреннюю фазу или частоту.

  **Форма вызова [`nco_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L18665):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_mix_up(input__q input__x input__y)
  ```

  **Реализация C:** [nco.proto.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-579)

  Источник: [liquid.h:9976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9976) · [Адаптер LMX: audio.lm2:18647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18647) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18647)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a8fb1683cf4a1e4c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_mix_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18647)

- [`audio\dsp\nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L18572)

  Установите полосу пропускания внутренней системы фазовой автоподстройки частоты

  **Форма вызова [`nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L18572):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_pll_set_bandwidth(input__q input__bw)
  ```

  <a id="worked-capi_7530c861ac4d0567"></a>
  **Пример на LMX · `nco_crcf_pll_set_bandwidth`**

  Сверим ответ `nco_crcf_pll_set_bandwidth` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\nco_crcf_pll_set_bandwidth(_q _bw)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [nco.proto.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-539)

  Источник: [liquid.h:9962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9962) · [Адаптер LMX: audio.lm2:18564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18564) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18564)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7530c861ac4d0567).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_pll_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18564)

- [`audio\dsp\nco_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L18592)

  Шаг внутренней фазовой автоподстройки частоты с учетом входной фазовой ошибки, регулировка внутренней фазы и частоты пропорциональны коэффициентам, определяемым внутренней полосой пропускания PLL

  **Форма вызова [`nco_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L18592):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_pll_step(input__q input__dphi)
  ```

  **Реализация C:** [nco.proto.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-554)

  Источник: [liquid.h:9968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9968) · [Адаптер LMX: audio.lm2:18576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18576) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de8ecb6301b620ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_pll_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18576)

- [`audio\dsp\nco_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29224)

  Распечатать внутренние данные object nco на стандартный вывод

  **Форма вызова [`nco_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29224):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_print(input__q)
  ```

  **Реализация C:** [nco.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-230)

  Источник: [liquid.h:9886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9886) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_123c197e5b041b5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

- [`audio\dsp\nco_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29231)

  Установите фазу/частоту на ноль и сбросьте состояние фильтра фазовой автоподстройки частоты.

  **Форма вызова [`nco_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29231):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_reset(input__q)
  ```

  **Реализация C:** [nco.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-269)

  Источник: [liquid.h:9889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9889) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5e022edbff768880).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

- [`audio\dsp\nco_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18604)

  Установить частоту object nco в радианах на выборку

  **Форма вызова [`nco_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18604):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_set_frequency(input__q input__dtheta)
  ```

  **Реализация C:** [nco.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-290)

  Источник: [liquid.h:9896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9896) · [Адаптер LMX: audio.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18596) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18596)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f1912c654488865d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_set_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18596)

- [`audio\dsp\nco_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L18616)

  Установить фазу object nco в радианах

  **Форма вызова [`nco_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L18616):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_set_phase(input__q input__phi)
  ```

  **Реализация C:** [nco.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-314)

  Источник: [liquid.h:9911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9911) · [Адаптер LMX: audio.lm2:18608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18608) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18608)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3135db85870c62b4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_set_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18608)

- [`audio\dsp\nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18642)

  Установите частоту object nco как долю частоты дискретизации (n/m)

  **Форма вызова [`nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L18642):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_set_vcodirect_frequency(input__q input__n input__m)
  ```

  **Реализация C:** [nco.proto.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-387)

  Источник: [liquid.h:9931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9931) · [Адаптер LMX: audio.lm2:18633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18633) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8aaea2d42896f2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_set_vcodirect_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18633)

- [`audio\dsp\nco_crcf_sin`](../../docs/core_catalog/bindings/audio.lm2#L29206)

  Вычислите синусоидальный выход, учитывая внутреннюю фазу

  **Форма вызова [`nco_crcf_sin`](../../docs/core_catalog/bindings/audio.lm2#L29206):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_sin(input__q)
  ```

  **Реализация C:** [nco.proto.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-451)

  Источник: [liquid.h:9942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9942) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c891eabcb7292a43).

  **По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29178)

- [`audio\dsp\nco_crcf_sincos`](../../docs/core_catalog/bindings/audio.lm2#L18680)

  Вычислите синусоидальные и косинусоидальные выходные данные, учитывая внутреннюю фазу

  **Форма вызова [`nco_crcf_sincos`](../../docs/core_catalog/bindings/audio.lm2#L18680):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_sincos(input__q input__s input__c)
  ```

  **Реализация C:** [nco.proto.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-492)

  Источник: [liquid.h:9948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9948) · [Адаптер LMX: audio.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18670) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18670)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e17837d3a214d2ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_sincos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18670)

- [`audio\dsp\nco_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L29238)

  Увеличение фазы на внутренний шаг фазы (частота)

  **Форма вызова [`nco_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L29238):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_step(input__q)
  ```

  **Реализация C:** [nco.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=ru#line-338)

  Источник: [liquid.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9939) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d09866838d0fe32).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10019 (liquid_dsp: nco_crcf_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10019) · [Адаптер LMX: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

<a id="family-dsp-polynomial"></a>
### Полиномы

Чтобы найти корни, запишите коэффициенты по возрастанию степени. Для x² − 1 это `[-1 0 1]`. Нуль сохраняет место отсутствующего слагаемого с x. В `count` передайте число коэффициентов, включая этот нуль.

Многочлен степени n может иметь комплексные корни даже при вещественных коэффициентах. Подготовьте в `roots` место для n комплексных чисел. Четыре метода различаются типом исходных коэффициентов и точностью вычислений. Они используют общую реализацию метода Дюрана — Кернера на C99. Если корни совпадают или близки друг к другу, итерации могут не сойтись. При ненулевом коде возврата выходной массив остаётся без изменений.

- [`audio\dsp\liquid_dsp\poly_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L12)

  Находит комплексные корни методом Дюрана — Кернера. Для вещественных коэффициентов типа `double` подготовьте результат типа `double_complex`. При нулевом коде можно читать корни.

  **Форма вызова [`poly_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L12):**

  ```lm2
  audio\dsp\liquid_dsp\poly_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_171fdad98ae31e9c"></a>
  **Пример на LMX · `poly_findroots_durandkerner`**

  Найдём оба корня многочлена x² − 1. Коэффициенты запишем от свободного члена до старшего, включая нулевой коэффициент при x.

  ```lm2
  []double: coefficients := [-1.0, 0.0, 1.0]
  [2]double_complex: roots
  uint: count := 3
  int: status := audio\dsp\liquid_dsp\poly_findroots_durandkerner(coefficients, count, roots)
  ```

  Оба массива передаются по имени в формалы `@[]...`, без копирования. При коде 0 массив `roots` содержит приближённые значения −1 и 1 в любом порядке.

  **Реализация C** [roots.h:132 (lmx_poly_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=ru#line-132) · [Адаптер LMX: polynomial.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=ru#line-7)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_171fdad98ae31e9c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_findroots_durandkerner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: polynomial.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=ru#line-7)

- [`audio\dsp\liquid_dsp\polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L30)

  Находит комплексные корни методом Дюрана — Кернера. Для комплексных коэффициентов типа `double_complex` подготовьте результат типа `double_complex`. При нулевом коде можно читать корни.

  **Форма вызова [`polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L30):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_0f32d2228a61ca86"></a>
  **Пример на LMX · `polyc_findroots_durandkerner`**

  Пусть массив `coefficients` типа `[]double_complex` содержит два числа, −i и 1. Это коэффициенты многочлена x − i.

  ```lm2
  [1]double_complex: roots
  uint: count := 2
  int: status := audio\dsp\liquid_dsp\polyc_findroots_durandkerner(coefficients, count, roots)
  int: solved := status = 0
  ```

  У линейного уравнения один корень. Если `solved` равно 1, элемент `roots[0]` содержит число i.

  **Реализация C** [roots.h:134 (lmx_polyc_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=ru#line-134) · [Адаптер LMX: polynomial.lm2:25](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f32d2228a61ca86).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_findroots_durandkerner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: polynomial.lm2:25](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=ru#line-25)

- [`audio\dsp\liquid_dsp\polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L39)

  Находит комплексные корни методом Дюрана — Кернера. Для комплексных коэффициентов типа `float_complex` подготовьте результат типа `float_complex`. При нулевом коде можно читать корни.

  **Форма вызова [`polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L39):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_c58b131823cdf0ca"></a>
  **Пример на LMX · `polycf_findroots_durandkerner`**

  Массив `coefficients` типа `[]float_complex` содержит три числа, −2 − i, 2 − 2i и i. Передадим его решателю с сохранением порядка коэффициентов.

  ```lm2
  [2]float_complex: roots
  uint: count := 3
  int: status := audio\dsp\liquid_dsp\polycf_findroots_durandkerner(coefficients, count, roots)
  ```

  При коде 0 корни близки к i и 2 + i. Проверить результат можно, раскрыв скобки в i(x − i)(x − 2 − i).

  **Реализация C** [roots.h:135 (lmx_polycf_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=ru#line-135) · [Адаптер LMX: polynomial.lm2:34](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=ru#line-34)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c58b131823cdf0ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_findroots_durandkerner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: polynomial.lm2:34](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=ru#line-34)

- [`audio\dsp\liquid_dsp\polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L21)

  Находит комплексные корни методом Дюрана — Кернера. Для вещественных коэффициентов типа `float` подготовьте результат типа `float_complex`. При нулевом коде можно читать корни.

  **Форма вызова [`polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L21):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_7f4dcfac3dc36578"></a>
  **Пример на LMX · `polyf_findroots_durandkerner`**

  Решим уравнение x² − 5x + 6 = 0 с одинарной точностью. Число 3 сообщает, сколько в массиве коэффициентов.

  ```lm2
  []float: coefficients := [6.0, -5.0, 1.0]
  [2]float_complex: roots
  uint: count := 3
  int: status := audio\dsp\liquid_dsp\polyf_findroots_durandkerner(coefficients, count, roots)
  ```

  При коде 0 получим два корня, близкие к 2 и 3. Их сумму 5 и произведение 6 легко сверить с коэффициентами.

  **Реализация C** [roots.h:133 (lmx_polyf_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=ru#line-133) · [Адаптер LMX: polynomial.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f4dcfac3dc36578).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_findroots_durandkerner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: polynomial.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=ru#line-16)

<a id="family-dsp-symstream"></a>
### Поток модулированных символов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ftype`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_ms` | Схема модуляции генерируемых символов. |
| `_gain` | Линейный множитель выходных отсчётов. |
| `_bw` | Нормированная полоса сигнала для `symstreamr`. |
| `_buf`, `_buf_len` | Выходной буфер и число записываемых комплексных отсчётов. |

- [`audio\dsp\symstreamcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32019)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`symstreamcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32019):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_copy(input__q)
  ```

  **Реализация C:** [symstream.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-103)

  Источник: [liquid.h:7342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7342) · [Адаптер LMX: audio.lm2:32013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32013) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32013)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_701751f6fdf59885).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32013)

- [`audio\dsp\symstreamcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29369)

  Создайте object symstream с parameter по умолчанию. Это эквивалентно вызову method create_linear() с _ftype=LIQUID_FIRFILT_ARKAISER, _k=2, _m=7, _beta=0.3 и _ms=LIQUID_MODEM_QPSK.

  **Форма вызова [`symstreamcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29369):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_create()
  ```

  **Реализация C:** [symstream.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-46)

  Источник: [liquid.h:7324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7324) · [Адаптер LMX: audio.lm2:29362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29362) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:29362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29362)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9f0181235feda25).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:29362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29362)

- [`audio\dsp\symstreamcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L17246)

  Создайте object symstream с линейной модуляцией

  **Форма вызова [`symstreamcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L17246):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_create_linear(input__ftype input__k input__m input__beta input__ms)
  ```

  **Реализация C:** [symstream.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-61)

  Источник: [liquid.h:7330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7330) · [Адаптер LMX: audio.lm2:17232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17232) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:17232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17232)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b390c3189b58733).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:17232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17232)

- [`audio\dsp\symstreamcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32051)

  Уничтожить object symstream, освободив всю внутреннюю memory

  **Форма вызова [`symstreamcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32051):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_destroy(input__q)
  ```

  **Реализация C:** [symstream.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-124)

  Источник: [liquid.h:7345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7345) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10afbf820470c5a6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

- [`audio\dsp\symstreamcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L32029)

  Получить коэффициент избыточной полосы пропускания внутреннего фильтра

  **Форма вызова [`symstreamcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L32029):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_beta(input__q)
  ```

  **Реализация C:** [symstream.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-180)

  Источник: [liquid.h:7368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7368) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db8b84053d6c0576).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_get_beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023)

- [`audio\dsp\symstreamcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L32085)

  Получить задержку в образцах

  **Форма вызова [`symstreamcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L32085):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_delay(input__q)
  ```

  **Реализация C:** [symstream.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-215)

  Источник: [liquid.h:7381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7381) · [Адаптер LMX: audio.lm2:32079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32079) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32079)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d2bbd7a9e1610559).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32079)

- [`audio\dsp\symstreamcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L32057)

  Получить type внутреннего фильтра

  **Форма вызова [`symstreamcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L32057):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_ftype(input__q)
  ```

  **Реализация C:** [symstream.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-162)

  Источник: [liquid.h:7359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7359) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24226fb48f568cfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_get_ftype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

- [`audio\dsp\symstreamcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L32035)

  Получите внутреннее линейное усиление (до интерполяции)

  **Форма вызова [`symstreamcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L32035):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_gain(input__q)
  ```

  **Реализация C:** [symstream.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-209)

  Источник: [liquid.h:7378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7378) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_19c7fe38c5c54e1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023)

- [`audio\dsp\symstreamcf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L32041)

  Получите внутренние выборки для каждого символа

  **Форма вызова [`symstreamcf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L32041):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_k(input__q)
  ```

  **Реализация C:** [symstream.proto.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-168)

  Источник: [liquid.h:7362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7362) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1274b114570822b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_get_k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32023)

- [`audio\dsp\symstreamcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L32091)

  Получить полудлину внутреннего фильтра

  **Форма вызова [`symstreamcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L32091):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_m(input__q)
  ```

  **Реализация C:** [symstream.proto.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-174)

  Источник: [liquid.h:7365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7365) · [Адаптер LMX: audio.lm2:32079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32079) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32079)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20d8d88aa95867ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32079)

- [`audio\dsp\symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L32101)

  Получить количество сэмплов, сгенерированных object на данный момент. _return: количество сгенерированных сэмплов во временной области.

  **Форма вызова [`symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L32101):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_num_samples_total(input__q)
  ```

  <a id="worked-capi_767a8907903e1bea"></a>
  **Пример на LMX · `symstreamcf_get_num_samples_total`**

  Сравним результат `symstreamcf_get_num_samples_total` с порогом 16, включая саму границу.

  ```lm2
  ulonglong: measured := audio\dsp\liquid_dsp\symstreamcf_get_num_samples_total(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [symstream.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-221)

  Источник: [liquid.h:7384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7384) · [Адаптер LMX: audio.lm2:32095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32095) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32095)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_767a8907903e1bea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_get_num_samples_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32095)

- [`audio\dsp\symstreamcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L32063)

  Получите внутреннюю схему линейной модуляции

  **Форма вызова [`symstreamcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L32063):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_scheme(input__q)
  ```

  **Реализация C:** [symstream.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-195)

  Источник: [liquid.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7371) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_362a77eaeac254eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_get_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

- [`audio\dsp\symstreamcf_print`](../../docs/core_catalog/bindings/audio.lm2#L32069)

  Распечатать parameter object symstream

  **Форма вызова [`symstreamcf_print`](../../docs/core_catalog/bindings/audio.lm2#L32069):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_print(input__q)
  ```

  **Реализация C:** [symstream.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-138)

  Источник: [liquid.h:7348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7348) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_51bd3119bb74d3c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

- [`audio\dsp\symstreamcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32075)

  Сброс внутреннего состояния симстрима

  **Форма вызова [`symstreamcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32075):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_reset(input__q)
  ```

  **Реализация C:** [symstream.proto.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-151)

  Источник: [liquid.h:7351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7351) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d45aa8364e0f5714).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:32045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32045)

- [`audio\dsp\symstreamcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L25281)

  Установите внутреннее линейное усиление (до интерполяции)

  **Форма вызова [`symstreamcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L25281):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_set_gain(input__q input__gain)
  ```

  **Реализация C:** [symstream.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-201)

  Источник: [liquid.h:7374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7374) · [Адаптер LMX: audio.lm2:25273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25273) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:25273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25273)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b59be4ef985f1b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:25273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25273)

- [`audio\dsp\symstreamcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L25294)

  Установите внутреннюю схему линейной модуляции, оставив parameter фильтра (интерполятор) неизмененными.

  **Форма вызова [`symstreamcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L25294):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_set_scheme(input__q input__ms)
  ```

  **Реализация C:** [symstream.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-187)

  Источник: [liquid.h:7354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7354) · [Адаптер LMX: audio.lm2:25286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25286) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:25286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25286)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72e31678aa5c3b4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_set_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:25286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25286)

- [`audio\dsp\symstreamcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L25309)

  Записать блок выборок в output buffer

  **Форма вызова [`symstreamcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L25309):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_write_samples(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [symstream.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=ru#line-248)

  Источник: [liquid.h:7389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7389) · [Адаптер LMX: audio.lm2:25299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25299) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:25299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d8cdc730ed9e88f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7397 (liquid_dsp: symstreamcf_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7397) · [Адаптер LMX: audio.lm2:25299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25299)

- [`audio\dsp\symstreamrcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32122)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`symstreamrcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32122):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_copy(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-92)

  Источник: [liquid.h:7427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7427) · [Адаптер LMX: audio.lm2:32116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32116) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32116)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2edb1fe27832901d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32116)

- [`audio\dsp\symstreamrcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29379)

  Создайте object symstream с parameter по умолчанию. Это эквивалентно вызову method create_linear() с _ftype=LIQUID_FIRFILT_ARKAISER, _k=2, _m=7, _beta=0.3 и _ms=LIQUID_MODEM_QPSK.

  **Форма вызова [`symstreamrcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29379):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_create()
  ```

  **Реализация C:** [symstreamr.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-41)

  Источник: [liquid.h:7409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7409) · [Адаптер LMX: audio.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29372) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_73777ff2543c7dcd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29372)

- [`audio\dsp\symstreamrcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L16898)

  Создайте object symstream с линейной модуляцией

  **Форма вызова [`symstreamrcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L16898):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_create_linear(input__ftype input__bw input__m input__beta input__ms)
  ```

  **Реализация C:** [symstreamr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-56)

  Источник: [liquid.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7415) · [Адаптер LMX: audio.lm2:16884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16884) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:16884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_522ce1924bd4ec81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:16884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16884)

- [`audio\dsp\symstreamrcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32160)

  Уничтожить object symstream, освободив всю внутреннюю memory

  **Форма вызова [`symstreamrcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32160):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_destroy(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-113)

  Источник: [liquid.h:7430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7430) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46a59b45cbe2cf6d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

- [`audio\dsp\symstreamrcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L32132)

  Получить коэффициент избыточной полосы пропускания внутреннего фильтра

  **Форма вызова [`symstreamrcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L32132):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_beta(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-171)

  Источник: [liquid.h:7448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7448) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_137e50ac3234c8de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_get_beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126)

- [`audio\dsp\symstreamrcf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L32138)

  Получить внутреннюю полосу пропускания сигнала (скорость передачи символов)

  **Форма вызова [`symstreamrcf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L32138):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_bw(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-159)

  Источник: [liquid.h:7442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7442) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d4679293e15c875).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_get_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126)

- [`audio\dsp\symstreamrcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L32144)

  Получить задержку в образцах

  **Форма вызова [`symstreamrcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L32144):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_delay(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-204)

  Источник: [liquid.h:7466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7466) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e8dadc5951b2d36).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126)

- [`audio\dsp\symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L32166)

  Получить type внутреннего фильтра

  **Форма вызова [`symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L32166):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_ftype(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-153)

  Источник: [liquid.h:7439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7439) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e2427cdac96173b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_get_ftype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

- [`audio\dsp\symstreamrcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L32150)

  Получите внутреннее линейное усиление (до интерполяции)

  **Форма вызова [`symstreamrcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L32150):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_gain(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-198)

  Источник: [liquid.h:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7463) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_869ca21f4c826d44).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32126)

- [`audio\dsp\symstreamrcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L32194)

  Получить полудлину внутреннего фильтра

  **Форма вызова [`symstreamrcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L32194):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_m(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-165)

  Источник: [liquid.h:7445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7445) · [Адаптер LMX: audio.lm2:32188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32188) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32188)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1bd8e93c2e4f70f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32188)

- [`audio\dsp\symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L32172)

  Получите внутреннюю схему линейной модуляции

  **Форма вызова [`symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L32172):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_scheme(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-185)

  Источник: [liquid.h:7456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7456) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2049ed69f5c50861).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_get_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

- [`audio\dsp\symstreamrcf_print`](../../docs/core_catalog/bindings/audio.lm2#L32178)

  Распечатать parameter object symstream

  **Форма вызова [`symstreamrcf_print`](../../docs/core_catalog/bindings/audio.lm2#L32178):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_print(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-128)

  Источник: [liquid.h:7433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7433) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3a06c655249c5b9f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

- [`audio\dsp\symstreamrcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32184)

  Сброс внутреннего состояния симстрима

  **Форма вызова [`symstreamrcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32184):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_reset(input__q)
  ```

  **Реализация C:** [symstreamr.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-142)

  Источник: [liquid.h:7436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7436) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a07b5be203f251e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:32154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32154)

- [`audio\dsp\symstreamrcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L25322)

  Установите внутреннее линейное усиление (до интерполяции)

  **Форма вызова [`symstreamrcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L25322):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_set_gain(input__q input__gain)
  ```

  **Реализация C:** [symstreamr.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-191)

  Источник: [liquid.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7459) · [Адаптер LMX: audio.lm2:25314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25314) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:25314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25314)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5675237609e7c384).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:25314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25314)

- [`audio\dsp\symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L25335)

  Установите внутреннюю схему линейной модуляции, оставив parameter фильтра (интерполятор) неизмененными.

  **Форма вызова [`symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L25335):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_set_scheme(input__q input__ms)
  ```

  **Реализация C:** [symstreamr.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-178)

  Источник: [liquid.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7451) · [Адаптер LMX: audio.lm2:25327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25327) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:25327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25327)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9989634be4979788).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_set_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:25327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25327)

- [`audio\dsp\symstreamrcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L25350)

  Записать блок выборок в output buffer

  **Форма вызова [`symstreamrcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L25350):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_write_samples(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [symstreamr.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=ru#line-238)

  Источник: [liquid.h:7469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7469) · [Адаптер LMX: audio.lm2:25340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25340) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:25340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25340)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d5c69800fb84077).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7477 (liquid_dsp: symstreamrcf_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7477) · [Адаптер LMX: audio.lm2:25340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25340)

<a id="family-dsp-synth"></a>
### Синтез частоты

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_f`, `_df` | Частота и её изменение в радианах на отсчёт. |
| `_phi`, `_dphi` | Фаза и поправка фазы в радианах. |
| `_table`, `_length` | Таблица комплексных значений формы волны и число её элементов. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_early`, `_punctual`, `_late`, `_bandwidth` | Точки корреляции для слежения и полоса контура. |

- [`audio\dsp\synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L25603)

  **Форма вызова [`synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L25603):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_adjust_frequency(input__q input__df)
  ```

  **Реализация C:** [synth.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-101)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25596) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6505d5451ae96667).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_adjust_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25596)

- [`audio\dsp\synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L25614)

  **Форма вызова [`synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L25614):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_adjust_phase(input__q input__dphi)
  ```

  **Реализация C:** [synth.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-113)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25607) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d430ba30ffd31bef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_adjust_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25607)

- [`audio\dsp\synth_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19748)

  **Форма вызова [`synth_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19748):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_create(input__table input__length)
  ```

  **Реализация C:** [synth.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-55)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:19740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_076179db7ea01e3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:19740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19740)

- [`audio\dsp\synth_crcf_despread`](../../docs/core_catalog/bindings/audio.lm2#L25693)

  **Форма вызова [`synth_crcf_despread`](../../docs/core_catalog/bindings/audio.lm2#L25693):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_despread(input__q input__x input__y)
  ```

  **Реализация C:** [synth.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-238)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25682) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd5becd9ec4b3dc3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_despread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25682)

- [`audio\dsp\synth_crcf_despread_triple`](../../docs/core_catalog/bindings/audio.lm2#L25712)

  **Форма вызова [`synth_crcf_despread_triple`](../../docs/core_catalog/bindings/audio.lm2#L25712):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_despread_triple(input__q input__x input__early input__punctual input__late)
  ```

  **Реализация C:** [synth.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-255)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25698) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebdda31db07f0285).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_despread_triple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25698)

- [`audio\dsp\synth_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32568)

  **Форма вызова [`synth_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32568):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_destroy(input__q)
  ```

  **Реализация C:** [synth.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-74)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32563) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f98a2720dd3d80d1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32563)

- [`audio\dsp\synth_crcf_get_current`](../../docs/core_catalog/bindings/audio.lm2#L32537)

  **Форма вызова [`synth_crcf_get_current`](../../docs/core_catalog/bindings/audio.lm2#L32537):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_current(input__q)
  ```

  **Реализация C:** [synth.proto.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-143)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32531) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_81f2f42a862ae132).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_get_current)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32531)

- [`audio\dsp\synth_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L32521)

  получить/установить/отрегулировать внутреннюю частоту/фазу

  **Форма вызова [`synth_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L32521):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_frequency(input__q)
  ```

  **Реализация C:** [synth.proto.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-133)

  Источник: [liquid.h:10047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10047) · [Адаптер LMX: audio.lm2:32514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32514) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32514)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff3696ede86c925d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_get_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32514)

- [`audio\dsp\synth_crcf_get_half_next`](../../docs/core_catalog/bindings/audio.lm2#L32543)

  **Форма вызова [`synth_crcf_get_half_next`](../../docs/core_catalog/bindings/audio.lm2#L32543):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_half_next(input__q)
  ```

  **Реализация C:** [synth.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-153)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32531) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b37c87948e49c220).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_get_half_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32531)

- [`audio\dsp\synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/audio.lm2#L32549)

  **Форма вызова [`synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/audio.lm2#L32549):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_half_previous(input__q)
  ```

  **Реализация C:** [synth.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-148)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32531) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1eece961c44520a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_get_half_previous)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32531)

- [`audio\dsp\synth_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L32559)

  **Форма вызова [`synth_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L32559):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_length(input__q)
  ```

  <a id="worked-capi_9067c865a3a152a9"></a>
  **Пример на LMX · `synth_crcf_get_length`**

  Сравним результат `synth_crcf_get_length` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\synth_crcf_get_length(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [synth.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-138)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32553) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9067c865a3a152a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32553)

- [`audio\dsp\synth_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L32527)

  **Форма вызова [`synth_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L32527):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_phase(input__q)
  ```

  **Реализация C:** [synth.proto.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-127)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32514) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_27a0ce0b9ca2ba10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_get_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32514)

- [`audio\dsp\synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L25730)

  Поворот входного вектора вниз на угол SYNTH (шаговый ход)

  **Форма вызова [`synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L25730):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_mix_block_down(input__q input__x input__y input__n)
  ```

  **Реализация C:** [synth.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-216)

  Источник: [liquid.h:10078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10078) · [Адаптер LMX: audio.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25717) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25717)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d7878eeb8ba6441b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_mix_block_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25717)

- [`audio\dsp\synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L25741)

  Поворот входного вектора вверх на угол SYNTH (шаговый переход)

  **Форма вызова [`synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L25741):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_mix_block_up(input__q input__x input__y input__n)
  ```

  **Реализация C:** [synth.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-204)

  Источник: [liquid.h:10072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10072) · [Адаптер LMX: audio.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25717) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25717)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c40e3abe15a5c743).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_mix_block_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25717)

- [`audio\dsp\synth_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L25659)

  Повернуть входной образец вниз на угол SYNTH (без шага)

  **Форма вызова [`synth_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L25659):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_mix_down(input__q input__x input__y)
  ```

  **Реализация C:** [synth.proto.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-199)

  Источник: [liquid.h:10069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10069) · [Адаптер LMX: audio.lm2:25648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25648) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25648)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f807c8ebab2f204).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_mix_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25648)

- [`audio\dsp\synth_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L25669)

  Поворот входного образца вверх на угол SYNTH (без шага)

  **Форма вызова [`synth_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L25669):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_mix_up(input__q input__x input__y)
  ```

  **Реализация C:** [synth.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-194)

  Источник: [liquid.h:10066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10066) · [Адаптер LMX: audio.lm2:25648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25648) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25648)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_225c0c535132791e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_mix_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25648)

- [`audio\dsp\synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L25592)

  pll: петля фазовой автоподстройки частоты

  **Форма вызова [`synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L25592):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_pll_set_bandwidth(input__q input__bandwidth)
  ```

  **Реализация C:** [synth.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-166)

  Источник: [liquid.h:10062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10062) · [Адаптер LMX: audio.lm2:25583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25583) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25583)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be396e3e48fa6905).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_pll_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25583)

- [`audio\dsp\synth_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L25621)

  **Форма вызова [`synth_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L25621):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_pll_step(input__q input__dphi)
  ```

  **Реализация C:** [synth.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-178)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25607) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_991e2bef8720deb6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_pll_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25607)

- [`audio\dsp\synth_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32574)

  **Форма вызова [`synth_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32574):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_reset(input__q)
  ```

  **Реализация C:** [synth.proto.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-84)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32563) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_139857a04cf68e35).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32563)

- [`audio\dsp\synth_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L25632)

  **Форма вызова [`synth_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L25632):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_set_frequency(input__q input__f)
  ```

  **Реализация C:** [synth.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-96)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25625) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c79a49a7eeadea24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_set_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25625)

- [`audio\dsp\synth_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L25643)

  **Форма вызова [`synth_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L25643):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_set_phase(input__q input__phi)
  ```

  **Реализация C:** [synth.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-106)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25636) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_162f982009e03459).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_set_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25636)

- [`audio\dsp\synth_crcf_spread`](../../docs/core_catalog/bindings/audio.lm2#L25677)

  **Форма вызова [`synth_crcf_spread`](../../docs/core_catalog/bindings/audio.lm2#L25677):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_spread(input__q input__x input__y)
  ```

  **Реализация C:** [synth.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-228)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25648) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5971fa78604f2cf1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_spread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:25648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25648)

- [`audio\dsp\synth_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L32580)

  **Форма вызова [`synth_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L32580):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_step(input__q)
  ```

  **Реализация C:** [synth.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-119)

  Источник: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32563) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8affb4340ba1f03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10099 (liquid_dsp: synth_crcf_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10099) · [Адаптер LMX: audio.lm2:32563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32563)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
