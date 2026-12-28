# Фильтры — 1

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

FIR-фильтр хранит коэффициенты и историю входных отсчётов. Расчёт прототипа подготавливает коэффициенты; обработка применяет их к потоку. Банк фильтров содержит несколько фаз или каналов, между которыми выбирает соответствующая операция.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-filters"></a>
## Фильтры

Проектирование фильтров и обработка последовательностей отсчётов.


<a id="family-dsp-design"></a>
### Коэффициенты и прототипы фильтров

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_h_len`, `_n` | Коэффициенты FIR и длина/порядок проектируемого фильтра согласно выбранной функции. |
| `_num_bands`, `_bands` | Число частотных полос и пары их нормированных границ. |
| `_z`, `_p`, `_k`, `_za`, `_pa`, `_ka` | Нули, полюса и коэффициент усиления; массивы предназначены для входного либо построенного представления фильтра. |
| `_b`, `_a` | Коэффициенты числителя и знаменателя передаточной функции. |
| `_fc`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_ep`, `_es` | Параметры неравномерности/подавления аналогового прототипа. |

- [`audio.dsp\bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L25409)

  **Форма вызова [`bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L25409):**

  ```lm2
  audio.dsp\liquid_dsp\bessel_azpkf(input__n input__z input__p input__k)
  ```

  **Реализация C:** [bessel.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbessel.c&lang=ru#line-66)

  Источник: [liquid.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3025) · [LMX adapter: audio.lm2:25399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25399) · [bessel.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbessel.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8591dda73442f93).

  <a id="reading-method-capi_e8591dda73442f93"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L21434)

  вычислить билинейное z-преобразование, используя полиномиальное разложение в числителе и знаменателе

  **Форма вызова [`bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L21434):**

  ```lm2
  audio.dsp\liquid_dsp\bilinear_nd(input__b input__b_order input__a input__a_order input__m input__bd input__ad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  b[0] + b[1]*s + ... + b[nb]*s^(nb-1) H(s) = ----------------------------------- a[0] + a[1]*s + ... + а[на]*s^(на-1)

  вычисляет H(z) = H( s -> _m*(z-1)/(z+1)) и расширяется как

  bd[0] + bd[1]*z^-1 + ... + bd[nb]*z^-n H(z) = -------------------------------------- ad[0] + ad[1]*z^-1 + ... + объявление[nb]*z^-m

  </details>

  **Реализация C:** [iirdes.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-294)

  Источник: [liquid.h:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3054) · [LMX adapter: audio.lm2:21417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21417) · [liquid.h:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3074) · [LMX adapter: audio.lm2:21417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21417)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1259b14442b0858).

  <a id="reading-method-capi_a1259b14442b0858"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L21459)

  преобразовать аналоговую форму z/p/k в дискретную форму z/p/k (билинейное z-преобразование)

  **Форма вызова [`bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L21459):**

  ```lm2
  audio.dsp\liquid_dsp\bilinear_zpkf(input__za input__nza input__pa input__npa input__ka input__m input__zd input__pd input__kd)
  ```

  **Реализация C:** [iirdes.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-228)

  Источник: [liquid.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3035) · [LMX adapter: audio.lm2:21439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21439) · [liquid.h:3044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3044) · [LMX adapter: audio.lm2:21439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21439)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_554dcec41d329119).

  <a id="reading-method-capi_554dcec41d329119"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L25423)

  вычислять аналоговые нули, полюса, усиление для определенных type фильтров

  **Форма вызова [`butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L25423):**

  ```lm2
  audio.dsp\liquid_dsp\butter_azpkf(input__n input__za input__pa input__ka)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычислите аналоговые нули, полюса, коэффициент усиления фильтра Баттерворта нижних частот, группируя комплексно-сопряженные элементы вместе. Если порядок фильтра нечетный, единственный вещественный полюс (-1) находится в конце array.  В аналоговом фильтре Баттерворта нулей нет.  Выигрыш – единство.

  </details>

  **Реализация C:** [butter.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbutter.c&lang=ru#line-44)

  Источник: [butter.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbutter.c&lang=ru#line-35) · [liquid.h:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3004) · [LMX adapter: audio.lm2:25413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25413)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f9f84af1e6789c1).

  <a id="reading-method-capi_4f9f84af1e6789c1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24740)

  Вычислите аналоговые нули, полюса, усиление фильтра нижних частот Чебышева type I, группируя комплексно-сопряженные элементы вместе. Если порядок фильтра нечетный, единственный вещественный полюс находится в конце array. В аналоговом фильтре Чебышева I рода нули отсутствуют. _za : выходные аналоговые нули [длина: 0] _pa : выходные аналоговые полюса [длина: _n] _ka : выходное аналоговое усиление

  **Форма вызова [`cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24740):**

  ```lm2
  audio.dsp\liquid_dsp\cheby1_azpkf(input__n input__ep input__z input__p input__k)
  ```

  **Реализация C:** [cheby1.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby1.c&lang=ru#line-46)

  Источник: [cheby1.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby1.c&lang=ru#line-36) · [liquid.h:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3009) · [LMX adapter: audio.lm2:24725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a10b9b53f1706679).

  <a id="reading-method-capi_a10b9b53f1706679"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24758)

  Вычислить аналоговые нули, полюса, усиление фильтра нижних частот Чебышева type II, группируя комплексно-сопряженные элементы вместе. Если порядок фильтра нечетный, единственный вещественный полюс находится в конце array. _ep : эпсилон, связанный с пульсациями в полосе задерживания _za : выходные аналоговые нули [длина: 2*floor(_n/2)] _pa : выходные аналоговые полюса [длина: _n] _ka : выходное аналоговое усиление

  **Форма вызова [`cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24758):**

  ```lm2
  audio.dsp\liquid_dsp\cheby2_azpkf(input__n input__es input__z input__p input__k)
  ```

  **Реализация C:** [cheby2.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby2.c&lang=ru#line-45)

  Источник: [cheby2.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby2.c&lang=ru#line-36) · [liquid.h:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3014) · [LMX adapter: audio.lm2:24744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24744)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6a944c468b94ea0a).

  <a id="reading-method-capi_6a944c468b94ea0a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24654)

  **Форма вызова [`ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24654):**

  ```lm2
  audio.dsp\liquid_dsp\ellip_azpkf(input__n input__ep input__es input__z input__p input__k)
  ```

  **Реализация C:** [ellip.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fellip.c&lang=ru#line-272)

  Источник: [liquid.h:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3019) · [LMX adapter: audio.lm2:24642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24642)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_78c9e821953c357d).

  <a id="reading-method-capi_78c9e821953c357d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L14122)

  оценить заданное затухание в полосе задерживания фильтра

  **Форма вызова [`estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L14122):**

  ```lm2
  audio.dsp\liquid_dsp\estimate_req_filter_As(input__df input__n)
  ```

  **Реализация C:** [firdes.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-104)

  Источник: [firdes.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-101) · [liquid.h:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2633) · [LMX adapter: audio.lm2:14114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14114)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_304773b099bbff06).

  <a id="reading-method-capi_304773b099bbff06"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L14110)

  оценить пропускную способность перехода фильтра, заданную

  **Форма вызова [`estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L14110):**

  ```lm2
  audio.dsp\liquid_dsp\estimate_req_filter_df(input__as input__n)
  ```

  **Реализация C:** [firdes.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-144)

  Источник: [firdes.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-141) · [liquid.h:2639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2639) · [LMX adapter: audio.lm2:14102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14102)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3817db546ee56c8a).

  <a id="reading-method-capi_3817db546ee56c8a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L8025)

  оценить требуемую длину фильтра с учетом

  **Форма вызова [`estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L8025):**

  ```lm2
  audio.dsp\liquid_dsp\estimate_req_filter_len(input__df input__as)
  ```

  <a id="worked-capi_eb9be579328cbcb8"></a>
  **Пример на LMX · `estimate_req_filter_len`**

  Для фильтра с шириной перехода 0,1 зададим подавление 60 дБ.

  ```lm2
  float:
      transition := 0.1, attenuation := 60.0
  taps :uint audio.dsp\liquid_dsp\estimate_req_filter_len(transition attenuation)
  ```

  В `taps` получим оценку числа коэффициентов фильтра.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  оценить требуемую длину фильтра с учетом пропускной способности перехода и затухания в полосе задерживания

  </details>

  **Реализация C:** [firdes.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-76)

  Источник: [firdes.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-72) · [liquid.h:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2627) · [LMX adapter: audio.lm2:8018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8018)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb9be579328cbcb8).

  <a id="reading-method-capi_eb9be579328cbcb8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L19429)

  Вычислить групповую задержку для фильтра FIR

  **Форма вызова [`fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L19429):**

  ```lm2
  audio.dsp\liquid_dsp\fir_group_delay(input__h input__n input__fc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычислить групповую задержку для фильтра FIR

  </details>

  **Реализация C:** [group_delay.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=ru#line-34)

  Источник: [group_delay.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=ru#line-30) · [liquid.h:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2858) · [LMX adapter: audio.lm2:19419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19419)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b43c664e25119e7).

  <a id="reading-method-capi_1b43c664e25119e7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L7124)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L7124):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_copy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать object

  </details>

  **Реализация C:** [firdespm.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-413)

  Источник: [firdespm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-412) · [liquid.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2741) · [LMX adapter: audio.lm2:7118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb4dbade6409eccb).

  <a id="reading-method-capi_bb4dbade6409eccb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L26135)

  создать object firdespm

  **Форма вызова [`firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L26135):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_create(input__h_len input__num_bands input__bands input__des input__weights input__wtype input__btype)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object firdespm

  </details>

  **Реализация C:** [firdespm.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-221)

  Источник: [firdespm.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-213) · [liquid.h:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2711) · [LMX adapter: audio.lm2:26120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26120)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_96c41cbdcc9f0b4d).

  <a id="reading-method-capi_96c41cbdcc9f0b4d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L26115)

  создать object firdespm с определяемым пользователем callback

  **Форма вызова [`firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L26115):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_create_callback(input__h_len input__num_bands input__bands input__btype input__callback input__userdata)
  ```

  **Реализация C:** [firdespm.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-329)

  Источник: [firdespm.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-322) · [liquid.h:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2727) · [LMX adapter: audio.lm2:26100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26100)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3d0a2380c94daf5).

  <a id="reading-method-capi_a3d0a2380c94daf5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7134)

  уничтожить object firdespm

  **Форма вызова [`firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7134):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_destroy(input__q)
  ```

  **Реализация C:** [firdespm.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-445)

  Источник: [firdespm.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-444) · [liquid.h:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2744) · [LMX adapter: audio.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71229ecd289604ad).

  <a id="reading-method-capi_71229ecd289604ad"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L12515)

  выполнить проектирование фильтра, сохранив результат в _h

  **Форма вызова [`firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L12515):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_execute(input__q input__h)
  ```

  **Реализация C:** [firdespm.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-501)

  Источник: [firdespm.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-500) · [liquid.h:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2750) · [LMX adapter: audio.lm2:12507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_692dc3774c859e47).

  <a id="reading-method-capi_692dc3774c859e47"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24595)

  выполнить проектирование фильтра для базового фильтра нижних частот

  **Форма вызова [`firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24595):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_lowpass(input__n input__fc input__as input__mu input__h)
  ```

  **Реализация C:** [firdespm.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-168)

  Источник: [firdespm.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-162) · [liquid.h:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2686) · [LMX adapter: audio.lm2:24583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24583)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e1cc6403337e06f).

  <a id="reading-method-capi_7e1cc6403337e06f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L7140)

  Распечатать внутренние данные object firdespm

  **Форма вызова [`firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L7140):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_print(input__q)
  ```

  **Реализация C:** [firdespm.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-475)

  Источник: [firdespm.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-474) · [liquid.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2747) · [LMX adapter: audio.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d7c8b9860de0d24).

  <a id="reading-method-capi_4d7c8b9860de0d24"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L26157)

  запустить проектирование фильтра (полный жизненный цикл object)

  **Форма вызова [`firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L26157):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_run(input__h_len input__num_bands input__bands input__des input__weights input__wtype input__btype input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  запустить проектирование фильтра (полный жизненный цикл object)

  </details>

  **Реализация C:** [firdespm.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-142)

  Источник: [firdespm.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-133) · [liquid.h:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2668) · [LMX adapter: audio.lm2:26140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26140)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bda7d239b80cf19).

  <a id="reading-method-capi_5bda7d239b80cf19"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L19713)

  Вычислить групповую задержку для фильтра IIR

  **Форма вызова [`iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L19713):**

  ```lm2
  audio.dsp\liquid_dsp\iir_group_delay(input__b input__nb input__a input__na input__fc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычислить групповую задержку для фильтра IIR

  </details>

  **Реализация C:** [group_delay.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=ru#line-64)

  Источник: [group_delay.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=ru#line-58) · [liquid.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2866) · [LMX adapter: audio.lm2:19699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13ef2e1524925e2c).

  <a id="reading-method-capi_13ef2e1524925e2c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-firdecim"></a>
### Децимация с FIR-фильтром

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Один выходной отсчёт требует M входных. В `execute_block` `_n` — число выходных: вход `_n×M`, выход `_n`. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_M` | Целочисленный коэффициент изменения частоты. |
| `_type`, `_m`, `_beta`, `_dt` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio.dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6995)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6995):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_copy(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-152)

  Источник: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4577) · [LMX adapter: audio.lm2:6989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6989) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:6989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6989)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97192eb7da135086).

  <a id="reading-method-capi_97192eb7da135086"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25438)

  Создайте дециматор из внешних коэффициентов

  **Форма вызова [`firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25438):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_create(input__M input__h input__h_len)
  ```

  **Реализация C:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-44)

  Источник: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4548) · [LMX adapter: audio.lm2:25428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25428) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:25428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9940a60898b3349).

  <a id="reading-method-capi_e9940a60898b3349"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25578)

  Создайте дециматор из прототипа прототипа фильтра (окнная function Кайзера-Бесселя)

  **Форма вызова [`firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25578):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_create_kaiser(input__M input__m input__as)
  ```

  **Реализация C:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-85)

  Источник: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4556) · [LMX adapter: audio.lm2:25569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25569) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:25569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25569)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9967a2d7665512dd).

  <a id="reading-method-capi_9967a2d7665512dd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15801)

  Создать object дециматора из прототипа фильтра

  **Форма вызова [`firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15801):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **Реализация C:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-119)

  Источник: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4565) · [LMX adapter: audio.lm2:15789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15789) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:15789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15789)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7dec186c7f75cbe4).

  <a id="reading-method-capi_7dec186c7f75cbe4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7005)

  Уничтожить object дециматора, освободив всю внутреннюю memory

  **Форма вызова [`firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7005):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_destroy(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-173)

  Источник: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4580) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6999) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6999)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b47ec788c0e4afe6).

  <a id="reading-method-capi_b47ec788c0e4afe6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12339)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12339):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-251)

  Источник: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4613) · [LMX adapter: audio.lm2:12330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12330) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:12330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12330)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3f911a9ef66fc55).

  <a id="reading-method-capi_f3f911a9ef66fc55"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12356)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12356):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-279)

  Источник: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4621) · [LMX adapter: audio.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12344) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12344)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f860f3cddd4a5c0d).

  <a id="reading-method-capi_f860f3cddd4a5c0d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12299)

  Вычислить комплексную частотную характеристику \(H\) дециматора на основе коэффициентов фильтра прототипа на определенной частоте \(f_c\)

  **Форма вызова [`firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12299):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_freqresp(input__q input__fc input__H)
  ```

  **Реализация C:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-230)

  Источник: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4604) · [LMX adapter: audio.lm2:12288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12288) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:12288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12288)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ecdc271cdf86742).

  <a id="reading-method-capi_9ecdc271cdf86742"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7027)

  Получить скорость прореживания как целое значение

  **Форма вызова [`firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7027):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_get_decim_rate(input__q)
  ```

  <a id="worked-capi_43a1f9bca8c567ee"></a>
  **Пример на LMX · `firdecim_cccf_get_decim_rate`**

  Сравним результат `firdecim_cccf_get_decim_rate` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firdecim_cccf_get_decim_rate(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-200)

  Источник: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4589) · [LMX adapter: audio.lm2:7021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7021) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:7021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7021)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_43a1f9bca8c567ee).

  <a id="reading-method-capi_43a1f9bca8c567ee"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12325)

  Получить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12325):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-218)

  Источник: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4598) · [LMX adapter: audio.lm2:12317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12317) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:12317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12317)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90d699eb4a2cfbc8).

  <a id="reading-method-capi_90d699eb4a2cfbc8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7011)

  Распечатать свойства object дециматора на стандартный вывод

  **Форма вызова [`firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7011):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_print(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-183)

  Источник: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4583) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6999) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6999)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ca4a5e038cc8085).

  <a id="reading-method-capi_4ca4a5e038cc8085"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7017)

  Сбросить внутреннее состояние object дециматора

  **Форма вызова [`firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7017):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_reset(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-194)

  Источник: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4586) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6999) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6999)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4461b9b06b8173b5).

  <a id="reading-method-capi_4461b9b06b8173b5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12312)

  Установить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12312):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-208)

  Источник: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4592) · [LMX adapter: audio.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12304) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4641) · [LMX adapter: audio.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12304)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d5afbe28d01f304).

  <a id="reading-method-capi_3d5afbe28d01f304"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7038)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7038):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_copy(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-152)

  Источник: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4577) · [LMX adapter: audio.lm2:7032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7032) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:7032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7032)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e846c940f557f308).

  <a id="reading-method-capi_e846c940f557f308"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25143)

  Создайте дециматор из внешних коэффициентов

  **Форма вызова [`firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25143):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_create(input__M input__h input__h_len)
  ```

  **Реализация C:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-44)

  Источник: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4548) · [LMX adapter: audio.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25133) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4177991bc4a8fdff).

  <a id="reading-method-capi_4177991bc4a8fdff"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25591)

  Создайте дециматор из прототипа прототипа фильтра (окнная function Кайзера-Бесселя)

  **Форма вызова [`firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25591):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_create_kaiser(input__M input__m input__as)
  ```

  **Реализация C:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-85)

  Источник: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4556) · [LMX adapter: audio.lm2:25582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25582) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:25582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25582)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce2be486104e0cd8).

  <a id="reading-method-capi_ce2be486104e0cd8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15817)

  Создать object дециматора из прототипа фильтра

  **Форма вызова [`firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15817):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **Реализация C:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-119)

  Источник: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4565) · [LMX adapter: audio.lm2:15805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15805) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:15805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15805)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e24172ee38357cb).

  <a id="reading-method-capi_3e24172ee38357cb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7048)

  Уничтожить object дециматора, освободив всю внутреннюю memory

  **Форма вызова [`firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7048):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_destroy(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-173)

  Источник: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4580) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_efd82ef042988b72).

  <a id="reading-method-capi_efd82ef042988b72"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12412)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12412):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-251)

  Источник: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4613) · [LMX adapter: audio.lm2:12403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12403) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:12403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8214ec16e602449d).

  <a id="reading-method-capi_8214ec16e602449d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12429)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12429):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-279)

  Источник: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4621) · [LMX adapter: audio.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12417) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12417)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_14bb40872ad0141e).

  <a id="reading-method-capi_14bb40872ad0141e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12385)

  Вычислить комплексную частотную характеристику \(H\) дециматора на основе коэффициентов фильтра прототипа на определенной частоте \(f_c\)

  **Форма вызова [`firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12385):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_freqresp(input__q input__fc input__H)
  ```

  **Реализация C:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-230)

  Источник: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4604) · [LMX adapter: audio.lm2:12374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12374) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:12374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12374)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9286f98adf6f5ab1).

  <a id="reading-method-capi_9286f98adf6f5ab1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7070)

  Получить скорость прореживания как целое значение

  **Форма вызова [`firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7070):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_get_decim_rate(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-200)

  Источник: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4589) · [LMX adapter: audio.lm2:7064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7064) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:7064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7064)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37d42b1b06fd4018).

  <a id="reading-method-capi_37d42b1b06fd4018"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12398)

  Получить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12398):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-218)

  Источник: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4598) · [LMX adapter: audio.lm2:12390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12390) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:12390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d671f2fbae486f5).

  <a id="reading-method-capi_2d671f2fbae486f5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7054)

  Распечатать свойства object дециматора на стандартный вывод

  **Форма вызова [`firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7054):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_print(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-183)

  Источник: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4583) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10474ddbf702bace).

  <a id="reading-method-capi_10474ddbf702bace"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7060)

  Сбросить внутреннее состояние object дециматора

  **Форма вызова [`firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7060):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_reset(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-194)

  Источник: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4586) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_713568c67c7ea037).

  <a id="reading-method-capi_713568c67c7ea037"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12369)

  Установить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12369):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-208)

  Источник: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4592) · [LMX adapter: audio.lm2:12361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12361) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:12361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12361)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a18a25c3b8748102).

  <a id="reading-method-capi_a18a25c3b8748102"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7081)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7081):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_copy(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-152)

  Источник: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4577) · [LMX adapter: audio.lm2:7075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7075) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:7075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7075)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_297dfe1aafb08a68).

  <a id="reading-method-capi_297dfe1aafb08a68"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25157)

  Создайте дециматор из внешних коэффициентов

  **Форма вызова [`firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25157):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_create(input__M input__h input__h_len)
  ```

  **Реализация C:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-44)

  Источник: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4548) · [LMX adapter: audio.lm2:25147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25147) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:25147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25147)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0b1d25d5b93c918).

  <a id="reading-method-capi_a0b1d25d5b93c918"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25604)

  Создайте дециматор из прототипа прототипа фильтра (окнная function Кайзера-Бесселя)

  **Форма вызова [`firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25604):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_create_kaiser(input__M input__m input__as)
  ```

  **Реализация C:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-85)

  Источник: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4556) · [LMX adapter: audio.lm2:25595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25595) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:25595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25595)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b75c04380456813).

  <a id="reading-method-capi_2b75c04380456813"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15833)

  Создать object дециматора из прототипа фильтра

  **Форма вызова [`firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15833):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **Реализация C:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-119)

  Источник: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4565) · [LMX adapter: audio.lm2:15821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15821) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:15821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15821)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2772fb9056953d82).

  <a id="reading-method-capi_2772fb9056953d82"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7091)

  Уничтожить object дециматора, освободив всю внутреннюю memory

  **Форма вызова [`firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7091):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_destroy(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-173)

  Источник: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4580) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7085) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_34bc7991a1537c45).

  <a id="reading-method-capi_34bc7991a1537c45"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12485)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12485):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-251)

  Источник: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4613) · [LMX adapter: audio.lm2:12476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12476) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:12476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12476)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2f31dbcaece6ff6).

  <a id="reading-method-capi_f2f31dbcaece6ff6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12502)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12502):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-279)

  Источник: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4621) · [LMX adapter: audio.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12490) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12490)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef92ff90a27310c8).

  <a id="reading-method-capi_ef92ff90a27310c8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12458)

  Вычислить комплексную частотную характеристику \(H\) дециматора на основе коэффициентов фильтра прототипа на определенной частоте \(f_c\)

  **Форма вызова [`firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12458):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_freqresp(input__q input__fc input__H)
  ```

  **Реализация C:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-230)

  Источник: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4604) · [LMX adapter: audio.lm2:12447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12447) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:12447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12447)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76e066e51c2d43d1).

  <a id="reading-method-capi_76e066e51c2d43d1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7113)

  Получить скорость прореживания как целое значение

  **Форма вызова [`firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7113):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_get_decim_rate(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-200)

  Источник: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4589) · [LMX adapter: audio.lm2:7107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7107) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:7107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7107)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d25f849dc60c77fd).

  <a id="reading-method-capi_d25f849dc60c77fd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12471)

  Получить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12471):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-218)

  Источник: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4598) · [LMX adapter: audio.lm2:12463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12463) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:12463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0af6cd4de998e774).

  <a id="reading-method-capi_0af6cd4de998e774"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7097)

  Распечатать свойства object дециматора на стандартный вывод

  **Форма вызова [`firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7097):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_print(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-183)

  Источник: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4583) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7085) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74e0a2222639851c).

  <a id="reading-method-capi_74e0a2222639851c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7103)

  Сбросить внутреннее состояние object дециматора

  **Форма вызова [`firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7103):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_reset(input__q)
  ```

  **Реализация C:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-194)

  Источник: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4586) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7085) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22f24c5d27cda00c).

  <a id="reading-method-capi_22f24c5d27cda00c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12442)

  Установить выходное масштабирование для дециматора

  **Форма вызова [`firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12442):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=ru#line-208)

  Источник: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4592) · [LMX adapter: audio.lm2:12434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12434) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:12434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a7a824cbe05b0b2).

  <a id="reading-method-capi_0a7a824cbe05b0b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-firfarrow"></a>
### Фильтры Farrow

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_p` | Порядок полинома дробной задержки Farrow. |
| `_fc`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_mu` | Дробная задержка в отсчётах. |
| `_H` | Место для комплексного частотного отклика. |

- [`audio.dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25790)

  Создать object фирфарроу

  **Форма вызова [`firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25790):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_create(input__h_len input__p input__fc input__as)
  ```

  **Реализация C:** [firfarrow.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-71)

  Источник: [liquid.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5577) · [LMX adapter: audio.lm2:25780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25780) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:25780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25780)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40fd05c9b107e1bc).

  <a id="reading-method-capi_40fd05c9b107e1bc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7151)

  Уничтожить object «Фирфарроу», освободив всю внутреннюю memory.

  **Форма вызова [`firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7151):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_destroy(input__q)
  ```

  **Реализация C:** [firfarrow.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-121)

  Источник: [liquid.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5587) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7145) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7145)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1a185fcc85b41d74).

  <a id="reading-method-capi_1a185fcc85b41d74"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12594)

  Выполнить внутреннее скалярное произведение firfarrow

  **Форма вызова [`firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12594):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_execute(input__q input__y)
  ```

  **Реализация C:** [firfarrow.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-223)

  Источник: [liquid.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5608) · [LMX adapter: audio.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12586) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12586)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9118b9742d0c4075).

  <a id="reading-method-capi_9118b9742d0c4075"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12612)

  Выполните фильтр Фиферроу на блоке образцов. Разрешена операция на месте (входной и выходной array могут использовать один и тот же pointer)

  **Форма вызова [`firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12612):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firfarrow.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-246)

  Источник: [liquid.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5614) · [LMX adapter: audio.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12599) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12599)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c493b32c0fa29cca).

  <a id="reading-method-capi_c493b32c0fa29cca"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12555)

  Вычислить сложную частотную характеристику

  **Форма вызова [`firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12555):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_freqresponse(input__q input__fc input__H)
  ```

  **Реализация C:** [firfarrow.proto.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-283)

  Источник: [liquid.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5635) · [LMX adapter: audio.lm2:12545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12545) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:12545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12545)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20aa101e86a97045).

  <a id="reading-method-capi_20aa101e86a97045"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12581)

  Получить коэффициенты object фирфарроу

  **Форма вызова [`firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12581):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_get_coefficients(input__q input__h)
  ```

  **Реализация C:** [firfarrow.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-272)

  Источник: [liquid.h:5629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5629) · [LMX adapter: audio.lm2:12573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12573) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:12573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12573)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f99ef030804472b).

  <a id="reading-method-capi_5f99ef030804472b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7173)

  Получить длину object firfarrow (количество нажатий фильтра)

  **Форма вызова [`firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7173):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_get_length(input__q)
  ```

  <a id="worked-capi_06e7e7ad7b47f866"></a>
  **Пример на LMX · `firfarrow_crcf_get_length`**

  Сравним результат `firfarrow_crcf_get_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firfarrow_crcf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [firfarrow.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-264)

  Источник: [liquid.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5626) · [LMX adapter: audio.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7167) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7167)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06e7e7ad7b47f866).

  <a id="reading-method-capi_06e7e7ad7b47f866"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12528)

  Вычислить групповую задержку [примеры]

  **Форма вызова [`firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12528):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [firfarrow.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-301)

  Источник: [liquid.h:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5643) · [LMX adapter: audio.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12520) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12520)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_881142def6c406c1).

  <a id="reading-method-capi_881142def6c406c1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7157)

  Распечатать внутренние свойства object firfarrow

  **Форма вызова [`firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7157):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_print(input__q)
  ```

  **Реализация C:** [firfarrow.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-137)

  Источник: [liquid.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5590) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7145) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7145)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fe7fd42e3c0cb74).

  <a id="reading-method-capi_1fe7fd42e3c0cb74"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12568)

  Вставьте образец в object Firfarrow

  **Форма вызова [`firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12568):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_push(input__q input__x)
  ```

  **Реализация C:** [firfarrow.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-180)

  Источник: [liquid.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5596) · [LMX adapter: audio.lm2:12560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12560) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:12560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12560)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d7c1e3d4dafb262).

  <a id="reading-method-capi_0d7c1e3d4dafb262"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7163)

  Сбросить внутреннее состояние object Firfarrow

  **Форма вызова [`firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7163):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_reset(input__q)
  ```

  **Реализация C:** [firfarrow.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-164)

  Источник: [liquid.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5593) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7145) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7145)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_161da36bc7d024c1).

  <a id="reading-method-capi_161da36bc7d024c1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12540)

  Установить дробную задержку object Firfarrow

  **Форма вызова [`firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12540):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_set_delay(input__q input__mu)
  ```

  **Реализация C:** [firfarrow.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-196)

  Источник: [liquid.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5602) · [LMX adapter: audio.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12532) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5654) · [LMX adapter: audio.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12532)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce3c39662a3f58b1).

  <a id="reading-method-capi_ce3c39662a3f58b1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25804)

  Создать object фирфарроу

  **Форма вызова [`firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25804):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_create(input__h_len input__p input__fc input__as)
  ```

  **Реализация C:** [firfarrow.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-71)

  Источник: [liquid.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5577) · [LMX adapter: audio.lm2:25794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25794) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:25794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25794)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d454e46b51fe69b4).

  <a id="reading-method-capi_d454e46b51fe69b4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7184)

  Уничтожить object «Фирфарроу», освободив всю внутреннюю memory.

  **Форма вызова [`firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7184):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_destroy(input__q)
  ```

  **Реализация C:** [firfarrow.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-121)

  Источник: [liquid.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5587) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7178) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b16b2a69117f608d).

  <a id="reading-method-capi_b16b2a69117f608d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12689)

  Выполнить внутреннее скалярное произведение firfarrow

  **Форма вызова [`firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12689):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_execute(input__q input__y)
  ```

  **Реализация C:** [firfarrow.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-223)

  Источник: [liquid.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5608) · [LMX adapter: audio.lm2:12681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12681) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:12681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12681)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0363c6e1c6adf66).

  <a id="reading-method-capi_e0363c6e1c6adf66"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12707)

  Выполните фильтр Фиферроу на блоке образцов. Разрешена операция на месте (входной и выходной array могут использовать один и тот же pointer)

  **Форма вызова [`firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12707):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firfarrow.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-246)

  Источник: [liquid.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5614) · [LMX adapter: audio.lm2:12694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12694) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:12694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12694)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70d130e2bf0ac8b2).

  <a id="reading-method-capi_70d130e2bf0ac8b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12664)

  Вычислить сложную частотную характеристику

  **Форма вызова [`firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12664):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **Реализация C:** [firfarrow.proto.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-283)

  Источник: [liquid.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5635) · [LMX adapter: audio.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12654) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ce0ff782b64bd20).

  <a id="reading-method-capi_9ce0ff782b64bd20"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12677)

  Получить коэффициенты object фирфарроу

  **Форма вызова [`firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12677):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_get_coefficients(input__q input__h)
  ```

  **Реализация C:** [firfarrow.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-272)

  Источник: [liquid.h:5629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5629) · [LMX adapter: audio.lm2:12669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12669) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:12669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12669)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4a1447c01743b919).

  <a id="reading-method-capi_4a1447c01743b919"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7206)

  Получить длину object firfarrow (количество нажатий фильтра)

  **Форма вызова [`firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7206):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_get_length(input__q)
  ```

  **Реализация C:** [firfarrow.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-264)

  Источник: [liquid.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5626) · [LMX adapter: audio.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7200) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7200)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_18f23f881e55c1b2).

  <a id="reading-method-capi_18f23f881e55c1b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12625)

  Вычислить групповую задержку [примеры]

  **Форма вызова [`firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12625):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [firfarrow.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-301)

  Источник: [liquid.h:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5643) · [LMX adapter: audio.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12617) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d465a0d42a69c55).

  <a id="reading-method-capi_3d465a0d42a69c55"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7190)

  Распечатать внутренние свойства object firfarrow

  **Форма вызова [`firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7190):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_print(input__q)
  ```

  **Реализация C:** [firfarrow.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-137)

  Источник: [liquid.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5590) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7178) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_268069eef4074e88).

  <a id="reading-method-capi_268069eef4074e88"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12649)

  Вставьте образец в object Firfarrow

  **Форма вызова [`firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12649):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [firfarrow.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-180)

  Источник: [liquid.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5596) · [LMX adapter: audio.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12641) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12641)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5947fe4cb83ee011).

  <a id="reading-method-capi_5947fe4cb83ee011"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7196)

  Сбросить внутреннее состояние object Firfarrow

  **Форма вызова [`firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7196):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_reset(input__q)
  ```

  **Реализация C:** [firfarrow.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-164)

  Источник: [liquid.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5593) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7178) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a093c02b8ad92baa).

  <a id="reading-method-capi_a093c02b8ad92baa"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12637)

  Установить дробную задержку object Firfarrow

  **Форма вызова [`firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12637):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_set_delay(input__q input__mu)
  ```

  **Реализация C:** [firfarrow.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=ru#line-196)

  Источник: [liquid.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5602) · [LMX adapter: audio.lm2:12629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12629) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5649) · [LMX adapter: audio.lm2:12629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12629)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5442d1544b335984).

  <a id="reading-method-capi_5442d1544b335984"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-firfilt"></a>
### FIR-фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | В `execute_block` — `_n` входных и выходных отсчётов; в конструкторах `_n` задаёт длину коэффициентов. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_type`, `_k`, `_m`, `_beta`, `_mu` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_f0`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |
| `_H` | Место для комплексного частотного отклика на заданной частоте. |

- [`audio.dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7218)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7218):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_copy(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-284)

  Источник: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3373) · [LMX adapter: audio.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7211) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2da418915838fa54).

  <a id="reading-method-capi_2da418915838fa54"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12788)

  Копирование внутренних коэффициентов во внешний buffer

  **Форма вызова [`firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12788):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_copy_coefficients(input__q input__h)
  ```

  **Реализация C:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-478)

  Источник: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3443) · [LMX adapter: audio.lm2:12780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12780) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12780)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd85be77cc1dd605).

  <a id="reading-method-capi_fd85be77cc1dd605"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21012)

  Создайте object фильтра с конечной импульсной характеристикой (firfilt), напрямую задав коэффициенты фильтра в array.

  **Форма вызова [`firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21012):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create(input__h input__n)
  ```

  **Реализация C:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-56)

  Источник: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3305) · [LMX adapter: audio.lm2:21003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21003) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:21003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21003)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff181bf5d8488428).

  <a id="reading-method-capi_ff181bf5d8488428"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24277)

  Создайте блокирующий фильтр DC из прототипа.

  **Форма вызова [`firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24277):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_dc_blocker(input__m input__as)
  ```

  **Реализация C:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-195)

  Источник: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3349) · [LMX adapter: audio.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24269) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24269)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65361c256fd84a8a).

  <a id="reading-method-capi_65361c256fd84a8a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24389)

  Создайте object из прототипа алгоритма Паркса-Макклеллана.

  **Форма вызова [`firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24389):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_firdespm(input__h_len input__fc input__as)
  ```

  **Реализация C:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-152)

  Источник: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3336) · [LMX adapter: audio.lm2:24380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24380) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:24380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24380)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a11fefe94eeec204).

  <a id="reading-method-capi_a11fefe94eeec204"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24536)

  Создайте object, используя оконный method sinc Кайзера-Бесселя.

  **Форма вызова [`firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24536):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **Реализация C:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-99)

  Источник: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3312) · [LMX adapter: audio.lm2:24526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24526) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:24526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24526)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf7fe847cef79710).

  <a id="reading-method-capi_bf7fe847cef79710"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24428)

  Создать режекторный фильтр из прототипа

  **Форма вызова [`firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24428):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_notch(input__m input__as input__f0)
  ```

  **Реализация C:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-215)

  Источник: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3355) · [LMX adapter: audio.lm2:24419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24419) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:24419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24419)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0eebb01da1c9dd5).

  <a id="reading-method-capi_f0eebb01da1c9dd5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30900)

  Создать прототип прямоугольного фильтра; то есть \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Форма вызова [`firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30900):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_rect(input__n)
  ```

  **Реализация C:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3344) · [LMX adapter: audio.lm2:30894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30894) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:30894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30894)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4d95f29ee17cbbb).

  <a id="reading-method-capi_b4d95f29ee17cbbb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15934)

  Создайте object на основе прототипа Найквиста с квадратным корнем. Длина фильтра будет равна \(2 k m + 1 \) выборок с задержкой \( k m + 1 \) выборок.

  **Форма вызова [`firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15934):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **Реализация C:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-126)

  Источник: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3322) · [LMX adapter: audio.lm2:15921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15921) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:15921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15921)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24e55ad0d0a433cb).

  <a id="reading-method-capi_24e55ad0d0a433cb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7229)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7229):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_destroy(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-311)

  Источник: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3376) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7222) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7222)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c234e4b53887a73).

  <a id="reading-method-capi_0c234e4b53887a73"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12812)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12812):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_execute(input__q input__y)
  ```

  **Реализация C:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-415)

  Источник: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3411) · [LMX adapter: audio.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12804) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12804)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1f6dc8bae898c91).

  <a id="reading-method-capi_c1f6dc8bae898c91"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12860)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12860):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-449)

  Источник: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3426) · [LMX adapter: audio.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12847) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12847)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e840c319d8316739).

  <a id="reading-method-capi_e840c319d8316739"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L12775)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L12775):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_execute_one(input__q input__x input__y)
  ```

  **Реализация C:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-435)

  Источник: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3418) · [LMX adapter: audio.lm2:12765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12765) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12765)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0391e2c12e86940e).

  <a id="reading-method-capi_0391e2c12e86940e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12735)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12735):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  **Реализация C:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-490)

  Источник: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3449) · [LMX adapter: audio.lm2:12725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12725) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e60f59b6fc89bf8).

  <a id="reading-method-capi_2e60f59b6fc89bf8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7254)

  Получить pointer на array коэффициентов

  **Форма вызова [`firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7254):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_get_coefficients(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-472)

  Источник: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3440) · [LMX adapter: audio.lm2:7247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7247) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:7247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7247)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ab598981a6fb9d9).

  <a id="reading-method-capi_4ab598981a6fb9d9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7265)

  Получить длину object фильтра (количество внутренних коэффициентов)

  **Форма вызова [`firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7265):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_406a3d31a2fed39b"></a>
  **Пример на LMX · `firfilt_cccf_get_length`**

  Сравним результат `firfilt_cccf_get_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firfilt_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-466)

  Источник: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3437) · [LMX adapter: audio.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7258) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7258)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_406a3d31a2fed39b).

  <a id="reading-method-capi_406a3d31a2fed39b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12800)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12800):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-357)

  Источник: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3391) · [LMX adapter: audio.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12792) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12792)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1061ad668a4548e4).

  <a id="reading-method-capi_1061ad668a4548e4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12720)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12720):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-510)

  Источник: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3457) · [LMX adapter: audio.lm2:12712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12712) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_518bc69e261d81ba).

  <a id="reading-method-capi_518bc69e261d81ba"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7236)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7236):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_print(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-339)

  Источник: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3382) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7222) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7222)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1e2df25b9fd499f).

  <a id="reading-method-capi_e1e2df25b9fd499f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12760)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12760):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_push(input__q input__x)
  ```

  **Реализация C:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-367)

  Источник: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3397) · [LMX adapter: audio.lm2:12752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12752) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12752)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75bf5fffd2fbd93e).

  <a id="reading-method-capi_75bf5fffd2fbd93e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12828)

  Воссоздайте object фильтра потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется.

  **Форма вызова [`firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12828):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_recreate(input__q input__h input__n)
  ```

  **Реализация C:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-248)

  Источник: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3363) · [LMX adapter: audio.lm2:12817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12817) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92090f3d92762943).

  <a id="reading-method-capi_92090f3d92762943"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7243)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7243):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_reset(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-325)

  Источник: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3379) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7222) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7222)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_646ae38a063ad8e3).

  <a id="reading-method-capi_646ae38a063ad8e3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12748)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12748):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-349)

  Источник: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3385) · [LMX adapter: audio.lm2:12740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12740) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30f5d9294278c7b2).

  <a id="reading-method-capi_30f5d9294278c7b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L12842)

  Записать блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L12842):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_write(input__q input__x input__n)
  ```

  **Реализация C:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-393)

  Источник: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3403) · [LMX adapter: audio.lm2:12832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12832) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3473) · [LMX adapter: audio.lm2:12832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12832)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21894b6b14f8b9f6).

  <a id="reading-method-capi_21894b6b14f8b9f6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7277)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7277):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_copy(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-284)

  Источник: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3373) · [LMX adapter: audio.lm2:7270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7270) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:7270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7270)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f003102556828db6).

  <a id="reading-method-capi_f003102556828db6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12941)

  Копирование внутренних коэффициентов во внешний buffer

  **Форма вызова [`firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12941):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_copy_coefficients(input__q input__h)
  ```

  **Реализация C:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-478)

  Источник: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3443) · [LMX adapter: audio.lm2:12933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12933) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12933)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9952daa5ec852319).

  <a id="reading-method-capi_9952daa5ec852319"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19309)

  Создайте object фильтра с конечной импульсной характеристикой (firfilt), напрямую задав коэффициенты фильтра в array.

  **Форма вызова [`firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19309):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create(input__h input__n)
  ```

  **Реализация C:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-56)

  Источник: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3305) · [LMX adapter: audio.lm2:19300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19300) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:19300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19300)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e25883dda930b068).

  <a id="reading-method-capi_e25883dda930b068"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24289)

  Создайте блокирующий фильтр DC из прототипа.

  **Форма вызова [`firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24289):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_dc_blocker(input__m input__as)
  ```

  **Реализация C:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-195)

  Источник: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3349) · [LMX adapter: audio.lm2:24281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24281) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:24281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24281)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8bae86e3160a5c3d).

  <a id="reading-method-capi_8bae86e3160a5c3d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24402)

  Создайте object из прототипа алгоритма Паркса-Макклеллана.

  **Форма вызова [`firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24402):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_firdespm(input__h_len input__fc input__as)
  ```

  **Реализация C:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-152)

  Источник: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3336) · [LMX adapter: audio.lm2:24393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24393) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:24393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d9aa76f3d96a233a).

  <a id="reading-method-capi_d9aa76f3d96a233a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24550)

  Создайте object, используя оконный method sinc Кайзера-Бесселя.

  **Форма вызова [`firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24550):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **Реализация C:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-99)

  Источник: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3312) · [LMX adapter: audio.lm2:24540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24540) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:24540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24540)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7bb27cdb5509faa).

  <a id="reading-method-capi_a7bb27cdb5509faa"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24441)

  Создать режекторный фильтр из прототипа

  **Форма вызова [`firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24441):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_notch(input__m input__as input__f0)
  ```

  **Реализация C:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-215)

  Источник: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3355) · [LMX adapter: audio.lm2:24432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24432) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:24432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24432)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e83546470d374f1).

  <a id="reading-method-capi_9e83546470d374f1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30910)

  Создать прототип прямоугольного фильтра; то есть \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Форма вызова [`firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30910):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_rect(input__n)
  ```

  **Реализация C:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3344) · [LMX adapter: audio.lm2:30904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30904) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:30904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30904)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae87c57234ee91b5).

  <a id="reading-method-capi_ae87c57234ee91b5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15951)

  Создайте object на основе прототипа Найквиста с квадратным корнем. Длина фильтра будет равна \(2 k m + 1 \) выборок с задержкой \( k m + 1 \) выборок.

  **Форма вызова [`firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15951):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **Реализация C:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-126)

  Источник: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3322) · [LMX adapter: audio.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15938) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15938)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_abcb71cb845ccf26).

  <a id="reading-method-capi_abcb71cb845ccf26"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7299)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7299):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_destroy(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-311)

  Источник: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3376) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7292) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7292)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d4b89a6e9b752fb2).

  <a id="reading-method-capi_d4b89a6e9b752fb2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12982)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12982):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_execute(input__q input__y)
  ```

  **Реализация C:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-415)

  Источник: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3411) · [LMX adapter: audio.lm2:12974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12974) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12974)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_31f1f37736bf1f6e).

  <a id="reading-method-capi_31f1f37736bf1f6e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13015)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13015):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-449)

  Источник: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3426) · [LMX adapter: audio.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13002) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13002)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8af1a36a435b6af).

  <a id="reading-method-capi_f8af1a36a435b6af"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L12928)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L12928):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_execute_one(input__q input__x input__y)
  ```

  **Реализация C:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-435)

  Источник: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3418) · [LMX adapter: audio.lm2:12918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12918) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12918)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1deb7920e29ae084).

  <a id="reading-method-capi_1deb7920e29ae084"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12900)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12900):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  **Реализация C:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-490)

  Источник: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3449) · [LMX adapter: audio.lm2:12890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12890) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e705ea77b46756e4).

  <a id="reading-method-capi_e705ea77b46756e4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7288)

  Получить pointer на array коэффициентов

  **Форма вызова [`firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7288):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_get_coefficients(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-472)

  Источник: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3440) · [LMX adapter: audio.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7281) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7281)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ca6e867ed96a5e5).

  <a id="reading-method-capi_1ca6e867ed96a5e5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7324)

  Получить длину object фильтра (количество внутренних коэффициентов)

  **Форма вызова [`firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7324):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_get_length(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-466)

  Источник: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3437) · [LMX adapter: audio.lm2:7317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7317) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:7317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7317)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6969a3709afef45f).

  <a id="reading-method-capi_6969a3709afef45f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12953)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12953):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-357)

  Источник: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3391) · [LMX adapter: audio.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12945) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12945)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b81b7b5ad8a15da).

  <a id="reading-method-capi_6b81b7b5ad8a15da"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12873)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12873):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-510)

  Источник: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3457) · [LMX adapter: audio.lm2:12865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12865) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12865)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f680e9d9232a6da).

  <a id="reading-method-capi_5f680e9d9232a6da"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7306)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7306):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_print(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-339)

  Источник: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3382) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7292) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7292)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5c78b4d87f06e44).

  <a id="reading-method-capi_d5c78b4d87f06e44"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12913)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12913):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_push(input__q input__x)
  ```

  **Реализация C:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-367)

  Источник: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3397) · [LMX adapter: audio.lm2:12905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12905) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12905)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54da3da42d22b1c2).

  <a id="reading-method-capi_54da3da42d22b1c2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12969)

  Воссоздайте object фильтра потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется.

  **Форма вызова [`firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12969):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_recreate(input__q input__h input__n)
  ```

  **Реализация C:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-248)

  Источник: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3363) · [LMX adapter: audio.lm2:12958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12958) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12958)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c273045bd2362a6).

  <a id="reading-method-capi_6c273045bd2362a6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7313)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7313):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_reset(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-325)

  Источник: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3379) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7292) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7292)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f99497e310d1372b).

  <a id="reading-method-capi_f99497e310d1372b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12885)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12885):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-349)

  Источник: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3385) · [LMX adapter: audio.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12877) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12877)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a77e8071899e0edb).

  <a id="reading-method-capi_a77e8071899e0edb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L12997)

  Записать блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L12997):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-393)

  Источник: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3403) · [LMX adapter: audio.lm2:12987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12987) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3468) · [LMX adapter: audio.lm2:12987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ed947e657e30d5fd).

  <a id="reading-method-capi_ed947e657e30d5fd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7336)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7336):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_copy(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-284)

  Источник: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3373) · [LMX adapter: audio.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7329) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7329)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_62f0e846efce7d40).

  <a id="reading-method-capi_62f0e846efce7d40"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L13095)

  Копирование внутренних коэффициентов во внешний buffer

  **Форма вызова [`firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L13095):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_copy_coefficients(input__q input__h)
  ```

  **Реализация C:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-478)

  Источник: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3443) · [LMX adapter: audio.lm2:13087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13087) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13087)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0f48a7ee31fa9e0).

  <a id="reading-method-capi_a0f48a7ee31fa9e0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19322)

  Создайте object фильтра с конечной импульсной характеристикой (firfilt), напрямую задав коэффициенты фильтра в array.

  **Форма вызова [`firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19322):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create(input__h input__n)
  ```

  **Реализация C:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-56)

  Источник: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3305) · [LMX adapter: audio.lm2:19313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19313) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:19313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19313)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_79e3273d25fb9595).

  <a id="reading-method-capi_79e3273d25fb9595"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24301)

  Создайте блокирующий фильтр DC из прототипа.

  **Форма вызова [`firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24301):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_dc_blocker(input__m input__as)
  ```

  **Реализация C:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-195)

  Источник: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3349) · [LMX adapter: audio.lm2:24293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24293) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:24293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24293)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c4bde4e57ed8872).

  <a id="reading-method-capi_6c4bde4e57ed8872"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24415)

  Создайте object из прототипа алгоритма Паркса-Макклеллана.

  **Форма вызова [`firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24415):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_firdespm(input__h_len input__fc input__as)
  ```

  **Реализация C:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-152)

  Источник: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3336) · [LMX adapter: audio.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24406) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29188dff2e06c2ea).

  <a id="reading-method-capi_29188dff2e06c2ea"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24564)

  Создайте object, используя оконный method sinc Кайзера-Бесселя.

  **Форма вызова [`firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24564):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **Реализация C:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-99)

  Источник: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3312) · [LMX adapter: audio.lm2:24554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24554) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:24554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24554)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55e43ed222a5fc0a).

  <a id="reading-method-capi_55e43ed222a5fc0a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24454)

  Создать режекторный фильтр из прототипа

  **Форма вызова [`firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24454):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_notch(input__m input__as input__f0)
  ```

  **Реализация C:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-215)

  Источник: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3355) · [LMX adapter: audio.lm2:24445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24445) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:24445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24445)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd56c51ea8f6a13a).

  <a id="reading-method-capi_bd56c51ea8f6a13a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30920)

  Создать прототип прямоугольного фильтра; то есть \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Форма вызова [`firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30920):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_rect(input__n)
  ```

  **Реализация C:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-173)

  Источник: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3344) · [LMX adapter: audio.lm2:30914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30914) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:30914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30914)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b5bcc27b6f4ca435).

  <a id="reading-method-capi_b5bcc27b6f4ca435"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15968)

  Создайте object на основе прототипа Найквиста с квадратным корнем. Длина фильтра будет равна \(2 k m + 1 \) выборок с задержкой \( k m + 1 \) выборок.

  **Форма вызова [`firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15968):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **Реализация C:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-126)

  Источник: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3322) · [LMX adapter: audio.lm2:15955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15955) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:15955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15955)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82f130d75afe61ee).

  <a id="reading-method-capi_82f130d75afe61ee"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7358)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7358):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_destroy(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-311)

  Источник: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3376) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7351) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7351)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df1de0992401c170).

  <a id="reading-method-capi_df1de0992401c170"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13119)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13119):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_execute(input__q input__y)
  ```

  **Реализация C:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-415)

  Источник: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3411) · [LMX adapter: audio.lm2:13111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13111) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13111)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c6e5e8be771fc922).

  <a id="reading-method-capi_c6e5e8be771fc922"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13167)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13167):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-449)

  Источник: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3426) · [LMX adapter: audio.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13154) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13154)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_905bbbde8d50c675).

  <a id="reading-method-capi_905bbbde8d50c675"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L13067)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L13067):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  **Реализация C:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-435)

  Источник: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3418) · [LMX adapter: audio.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13057) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13057)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe9eed2abab2740b).

  <a id="reading-method-capi_fe9eed2abab2740b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L13082)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L13082):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **Реализация C:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-490)

  Источник: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3449) · [LMX adapter: audio.lm2:13072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13072) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13072)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e4d5eb91ae33efa).

  <a id="reading-method-capi_3e4d5eb91ae33efa"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7347)

  Получить pointer на array коэффициентов

  **Форма вызова [`firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7347):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_get_coefficients(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-472)

  Источник: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3440) · [LMX adapter: audio.lm2:7340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7340) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:7340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7340)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d2ce0cd69abe897).

  <a id="reading-method-capi_2d2ce0cd69abe897"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7383)

  Получить длину object фильтра (количество внутренних коэффициентов)

  **Форма вызова [`firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7383):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_get_length(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-466)

  Источник: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3437) · [LMX adapter: audio.lm2:7376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7376) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:7376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7376)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7a5a2e135e5b594).

  <a id="reading-method-capi_f7a5a2e135e5b594"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13107)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13107):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-357)

  Источник: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3391) · [LMX adapter: audio.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13099) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13099)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_565ec4a5f25a8d3f).

  <a id="reading-method-capi_565ec4a5f25a8d3f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L13028)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L13028):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-510)

  Источник: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3457) · [LMX adapter: audio.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13020) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13020)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cf11060da82d4ad9).

  <a id="reading-method-capi_cf11060da82d4ad9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7365)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7365):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_print(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-339)

  Источник: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3382) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7351) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7351)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85c029c83ecba1ab).

  <a id="reading-method-capi_85c029c83ecba1ab"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13052)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13052):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-367)

  Источник: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3397) · [LMX adapter: audio.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13044) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f32362c67332295).

  <a id="reading-method-capi_0f32362c67332295"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13135)

  Воссоздайте object фильтра потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется.

  **Форма вызова [`firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13135):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_recreate(input__q input__h input__n)
  ```

  **Реализация C:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-248)

  Источник: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3363) · [LMX adapter: audio.lm2:13124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13124) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13124)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8ab9c3a980fb247b).

  <a id="reading-method-capi_8ab9c3a980fb247b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7372)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7372):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_reset(input__q)
  ```

  **Реализация C:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-325)

  Источник: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3379) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7351) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7351)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8a58b4d614be3f7b).

  <a id="reading-method-capi_8a58b4d614be3f7b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13040)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13040):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-349)

  Источник: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3385) · [LMX adapter: audio.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13032) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13032)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cd88b47facc6916f).

  <a id="reading-method-capi_cd88b47facc6916f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13149)

  Записать блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13149):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_write(input__q input__x input__n)
  ```

  **Реализация C:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=ru#line-393)

  Источник: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3403) · [LMX adapter: audio.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13139) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13139)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f1fe5c42e0e0367).

  <a id="reading-method-capi_5f1fe5c42e0e0367"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_y0`, `_y1` | Два вещественных выхода `c2r`: сохраняют нижнюю и верхнюю боковые полосы. |
| `_m`, `_as` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio.dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L13213)

  Выполнить преобразование Гильберта (от сложного к реальному)

  **Форма вызова [`firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L13213):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_c2r_execute(input__q input__x input__y0 input__y1)
  ```

  **Реализация C:** [firhilb.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-229)

  Источник: [liquid.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3629) · [LMX adapter: audio.lm2:13202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13202) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:13202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13202)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ee124e5905b73827).

  <a id="reading-method-capi_ee124e5905b73827"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7394)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7394):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_copy(input__q)
  ```

  <a id="worked-capi_557ff2f26e303421"></a>
  **Пример на LMX · `firhilbf_copy`**

  Соберём входные данные для `firhilbf_copy` в одном описании метода.

  ```lm2
  ReadFirhilbfCopy:
      _q :audio.dsp\liquid_dsp\firhilbf
      return: audio.dsp\liquid_dsp\firhilbf
      run:
          return: audio.dsp\liquid_dsp\firhilbf_copy(_q)
  ```

  При вызове `run` получим значение типа `firhilbf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [firhilb.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-111)

  Источник: [liquid.h:3608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3608) · [LMX adapter: audio.lm2:7388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7388) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:7388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7388)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_557ff2f26e303421).

  <a id="reading-method-capi_557ff2f26e303421"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L24315)

  Создайте object firhilb с определенной полудлиной фильтра и желаемым затуханием в полосе задерживания. Внутри object проектируется полуполосный фильтр, основанный на применении окна Кайзера-Бесселя к function sinc, чтобы гарантировать нули во всех смещенных от центра выборках с нечетным индексом.

  **Форма вызова [`firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L24315):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_create(input__m input__as)
  ```

  **Реализация C:** [firhilb.proto.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-60)

  Источник: [liquid.h:3598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3598) · [LMX adapter: audio.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24305) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24305)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85437751c9e1d940).

  <a id="reading-method-capi_85437751c9e1d940"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L13228)

  Выполнить дециматор преобразования Гильберта (от вещественного к комплексному)

  **Форма вызова [`firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L13228):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_decim_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firhilb.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-275)

  Источник: [liquid.h:3639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3639) · [LMX adapter: audio.lm2:13218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13218) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:13218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13218)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ebf094e6f062891).

  <a id="reading-method-capi_1ebf094e6f062891"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13245)

  Выполнить дециматор преобразования Гильберта (от вещественного к комплексному) на блоке выборок

  **Форма вызова [`firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13245):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firhilb.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-307)

  Источник: [liquid.h:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3647) · [LMX adapter: audio.lm2:13233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13233) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:13233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13233)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0bc22e1637b78f87).

  <a id="reading-method-capi_0bc22e1637b78f87"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7404)

  Уничтожьте преобразование Гильберта с конечной импульсной характеристикой, освободив всю внутренне выделенную memory и object.

  **Форма вызова [`firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7404):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_destroy(input__q)
  ```

  **Реализация C:** [firhilb.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-136)

  Источник: [liquid.h:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3611) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7398) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d557ad81326f707a).

  <a id="reading-method-capi_d557ad81326f707a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L13197)

  Выполнить интерполятор преобразования Гильберта (от вещественного к комплексному)

  **Форма вызова [`firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L13197):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_interp_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firhilb.proto.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-324)

  Источник: [liquid.h:3658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3658) · [LMX adapter: audio.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13187) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13187)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03136347b6782b82).

  <a id="reading-method-capi_03136347b6782b82"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13262)

  Выполнить интерполятор преобразования Гильберта (от комплексного к действительному) на блоке выборок

  **Форма вызова [`firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13262):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firhilb.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-354)

  Источник: [liquid.h:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3666) · [LMX adapter: audio.lm2:13250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13250) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:13250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13250)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13b82574f0e2a6b2).

  <a id="reading-method-capi_13b82574f0e2a6b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L7410)

  Распечатать внутренние данные object firhilb на стандартный вывод

  **Форма вызова [`firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L7410):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_print(input__q)
  ```

  **Реализация C:** [firhilb.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-158)

  Источник: [liquid.h:3615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3615) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7398) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8f4b14574955bfd0).

  <a id="reading-method-capi_8f4b14574955bfd0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L13182)

  Выполнить преобразование Гильберта (от вещественного к комплексному)

  **Форма вызова [`firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L13182):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_r2c_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firhilb.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3621) · [LMX adapter: audio.lm2:13172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13172) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:13172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13172)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f78b6dc218f278a3).

  <a id="reading-method-capi_f78b6dc218f278a3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7416)

  Сбросить внутреннее состояние object firhilb

  **Форма вызова [`firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7416):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_reset(input__q)
  ```

  **Реализация C:** [firhilb.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=ru#line-165)

  Источник: [liquid.h:3618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3618) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7398) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3677) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7398)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e5f85a4b7c3471e).

  <a id="reading-method-capi_1e5f85a4b7c3471e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-firinterp"></a>
### Интерполяция с FIR-фильтром

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Один входной отсчёт даёт M выходных. В `execute_block` вход имеет `_n` элементов, выход — `_n×M`. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_interp` | Целочисленный коэффициент изменения частоты. |
| `_type`, `_m`, `_beta`, `_dt` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio.dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7427)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7427):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_copy(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4353) · [LMX adapter: audio.lm2:7421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7421) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:7421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7421)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50ca09588bce9136).

  <a id="reading-method-capi_50ca09588bce9136"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25454)

  Создайте интерполятор из внешних коэффициентов. Внутри интерполятор создает банк многофазных фильтров для эффективной реализации повторной выборки входного сигнала. Если длина входного фильтра не кратна коэффициенту интерполяции \(M\), object внутренне дополняет коэффициенты нулями для компенсации.

  **Форма вызова [`firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25454):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create(input__interp input__h input__h_len)
  ```

  **Реализация C:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-41)

  Источник: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4309) · [LMX adapter: audio.lm2:25442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25442) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:25442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25442)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cfd7129cd59d4d0c).

  <a id="reading-method-capi_cfd7129cd59d4d0c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25658)

  Создайте интерполятор из прототипа прототипа фильтра (оконная function Кайзера-Бесселя)

  **Форма вызова [`firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25658):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create_kaiser(input__interp input__m input__as)
  ```

  **Реализация C:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-81)

  Источник: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4322) · [LMX adapter: audio.lm2:25649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25649) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:25649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae0f9f3b5e3e8a9a).

  <a id="reading-method-capi_ae0f9f3b5e3e8a9a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30695)

  Создайте object линейного интерполятора

  **Форма вызова [`firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30695):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create_linear(input__interp)
  ```

  **Реализация C:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-148)

  Источник: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4343) · [LMX adapter: audio.lm2:30689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30689) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:30689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30689)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12e44c5b8e43cdf8).

  <a id="reading-method-capi_12e44c5b8e43cdf8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15849)

  Создайте object интерполятора из прототипа фильтра

  **Форма вызова [`firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15849):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **Реализация C:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-115)

  Источник: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4331) · [LMX adapter: audio.lm2:15837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15837) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:15837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15837)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fddc6f096bdc4001).

  <a id="reading-method-capi_fddc6f096bdc4001"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30663)

  Создайте object интерполятора окна

  **Форма вызова [`firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30663):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create_window(input__interp input__m)
  ```

  **Реализация C:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-167)

  Источник: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4347) · [LMX adapter: audio.lm2:30656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30656) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:30656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30656)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d45f92030c3c384).

  <a id="reading-method-capi_2d45f92030c3c384"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7437)

  Уничтожить object фиринтерпа, освободив всю внутреннюю memory.

  **Форма вызова [`firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7437):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_destroy(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-204)

  Источник: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4356) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7431) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7431)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a71f66c757a302ee).

  <a id="reading-method-capi_a71f66c757a302ee"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13290)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13290):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-259)

  Источник: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4383) · [LMX adapter: audio.lm2:13280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13280) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:13280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ef9bb839ab1d3e2).

  <a id="reading-method-capi_1ef9bb839ab1d3e2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13333)

  Выполните интерполяцию на блоке входных выборок, увеличив частоту дискретизации входных данных на коэффициент интерполяции \(M\).

  **Форма вызова [`firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13333):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-279)

  Источник: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4392) · [LMX adapter: audio.lm2:13320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13320) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:13320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13320)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bbd8526b6f8be331).

  <a id="reading-method-capi_bbd8526b6f8be331"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13315)

  Выполнить интерполяцию с нулевым входным значением (например, очистить внутреннее состояние)

  **Форма вызова [`firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13315):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_flush(input__q input__y)
  ```

  **Реализация C:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-295)

  Источник: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4403) · [LMX adapter: audio.lm2:13307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13307) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:13307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13307)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf6a0bf12fa9a44a).

  <a id="reading-method-capi_bf6a0bf12fa9a44a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7459)

  Получить коэффициент интерполяции

  **Форма вызова [`firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7459):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_get_interp_rate(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-226)

  Источник: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4365) · [LMX adapter: audio.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7453) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7453)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_95b952ca94d77f7c).

  <a id="reading-method-capi_95b952ca94d77f7c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13303)

  Получите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13303):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-249)

  Источник: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4377) · [LMX adapter: audio.lm2:13295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13295) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:13295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13295)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_737fb14432c6f5bf).

  <a id="reading-method-capi_737fb14432c6f5bf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7465)

  Получить длину подфильтра (длину каждого многофазного фильтра)

  **Форма вызова [`firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7465):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_get_sub_len(input__q)
  ```

  <a id="worked-capi_2b7657612e8cd0a9"></a>
  **Пример на LMX · `firinterp_cccf_get_sub_len`**

  Сравним результат `firinterp_cccf_get_sub_len` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firinterp_cccf_get_sub_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-232)

  Источник: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4368) · [LMX adapter: audio.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7453) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7453)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b7657612e8cd0a9).

  <a id="reading-method-capi_2b7657612e8cd0a9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7443)

  Распечатать внутренние свойства object fiinterp на стандартный вывод

  **Форма вызова [`firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7443):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_print(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-213)

  Источник: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4359) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7431) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7431)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_010087db6e093286).

  <a id="reading-method-capi_010087db6e093286"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7449)

  Сбросить внутреннее состояние

  **Форма вызова [`firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7449):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_reset(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-220)

  Источник: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4362) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7431) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7431)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_430db40c921e2edc).

  <a id="reading-method-capi_430db40c921e2edc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13275)

  Установите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13275):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-240)

  Источник: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4371) · [LMX adapter: audio.lm2:13267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13267) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4420) · [LMX adapter: audio.lm2:13267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d279c60515a5799e).

  <a id="reading-method-capi_d279c60515a5799e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7476)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7476):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_copy(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4353) · [LMX adapter: audio.lm2:7470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7470) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:7470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7470)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d2e4560dbc4b29b).

  <a id="reading-method-capi_0d2e4560dbc4b29b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25173)

  Создайте интерполятор из внешних коэффициентов. Внутри интерполятор создает банк многофазных фильтров для эффективной реализации повторной выборки входного сигнала. Если длина входного фильтра не кратна коэффициенту интерполяции \(M\), object внутренне дополняет коэффициенты нулями для компенсации.

  **Форма вызова [`firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25173):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create(input__interp input__h input__h_len)
  ```

  **Реализация C:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-41)

  Источник: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4309) · [LMX adapter: audio.lm2:25161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25161) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:25161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25161)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83c4027163ea08ad).

  <a id="reading-method-capi_83c4027163ea08ad"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25671)

  Создайте интерполятор из прототипа прототипа фильтра (оконная function Кайзера-Бесселя)

  **Форма вызова [`firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25671):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create_kaiser(input__interp input__m input__as)
  ```

  **Реализация C:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-81)

  Источник: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4322) · [LMX adapter: audio.lm2:25662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25662) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:25662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25662)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dd9c1ec518e09cd).

  <a id="reading-method-capi_2dd9c1ec518e09cd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30705)

  Создайте object линейного интерполятора

  **Форма вызова [`firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30705):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create_linear(input__interp)
  ```

  **Реализация C:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-148)

  Источник: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4343) · [LMX adapter: audio.lm2:30699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30699) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:30699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3348b36b1dc7ec6).

  <a id="reading-method-capi_a3348b36b1dc7ec6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15865)

  Создайте object интерполятора из прототипа фильтра

  **Форма вызова [`firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15865):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **Реализация C:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-115)

  Источник: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4331) · [LMX adapter: audio.lm2:15853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15853) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:15853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15853)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_abac0b34b7173333).

  <a id="reading-method-capi_abac0b34b7173333"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30674)

  Создайте object интерполятора окна

  **Форма вызова [`firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30674):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create_window(input__interp input__m)
  ```

  **Реализация C:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-167)

  Источник: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4347) · [LMX adapter: audio.lm2:30667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30667) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:30667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30667)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eac7316b4f2185ee).

  <a id="reading-method-capi_eac7316b4f2185ee"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7486)

  Уничтожить object фиринтерпа, освободив всю внутреннюю memory.

  **Форма вызова [`firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7486):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_destroy(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-204)

  Источник: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4356) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7480) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7480)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_264c4edcd67950e2).

  <a id="reading-method-capi_264c4edcd67950e2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13361)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13361):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-259)

  Источник: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4383) · [LMX adapter: audio.lm2:13351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13351) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:13351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13351)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ce6fe80a8303c43).

  <a id="reading-method-capi_0ce6fe80a8303c43"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13405)

  Выполните интерполяцию на блоке входных выборок, увеличив частоту дискретизации входных данных на коэффициент интерполяции \(M\).

  **Форма вызова [`firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13405):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-279)

  Источник: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4392) · [LMX adapter: audio.lm2:13392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13392) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:13392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13392)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_23efcb9ee42e7069).

  <a id="reading-method-capi_23efcb9ee42e7069"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13387)

  Выполнить интерполяцию с нулевым входным значением (например, очистить внутреннее состояние)

  **Форма вызова [`firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13387):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_flush(input__q input__y)
  ```

  **Реализация C:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-295)

  Источник: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4403) · [LMX adapter: audio.lm2:13379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13379) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:13379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb715d7c84af20fc).

  <a id="reading-method-capi_bb715d7c84af20fc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7508)

  Получить коэффициент интерполяции

  **Форма вызова [`firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7508):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_get_interp_rate(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-226)

  Источник: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4365) · [LMX adapter: audio.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7502) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7502)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9afd2391dc46da3f).

  <a id="reading-method-capi_9afd2391dc46da3f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13374)

  Получите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13374):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-249)

  Источник: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4377) · [LMX adapter: audio.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13366) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13366)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8687bbf477f01ef8).

  <a id="reading-method-capi_8687bbf477f01ef8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7514)

  Получить длину подфильтра (длину каждого многофазного фильтра)

  **Форма вызова [`firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7514):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_get_sub_len(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-232)

  Источник: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4368) · [LMX adapter: audio.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7502) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7502)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c9dd221bd342458).

  <a id="reading-method-capi_9c9dd221bd342458"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7492)

  Распечатать внутренние свойства object fiinterp на стандартный вывод

  **Форма вызова [`firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7492):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_print(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-213)

  Источник: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4359) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7480) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7480)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_751d178a94e6c86f).

  <a id="reading-method-capi_751d178a94e6c86f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7498)

  Сбросить внутреннее состояние

  **Форма вызова [`firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7498):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_reset(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-220)

  Источник: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4362) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7480) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7480)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8340754c95731392).

  <a id="reading-method-capi_8340754c95731392"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13346)

  Установите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13346):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-240)

  Источник: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4371) · [LMX adapter: audio.lm2:13338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13338) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4415) · [LMX adapter: audio.lm2:13338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4337277aacb941be).

  <a id="reading-method-capi_4337277aacb941be"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7525)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7525):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_copy(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4353) · [LMX adapter: audio.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7519) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1737ebb6ed896acf).

  <a id="reading-method-capi_1737ebb6ed896acf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25189)

  Создайте интерполятор из внешних коэффициентов. Внутри интерполятор создает банк многофазных фильтров для эффективной реализации повторной выборки входного сигнала. Если длина входного фильтра не кратна коэффициенту интерполяции \(M\), object внутренне дополняет коэффициенты нулями для компенсации.

  **Форма вызова [`firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25189):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create(input__interp input__h input__h_len)
  ```

  **Реализация C:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-41)

  Источник: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4309) · [LMX adapter: audio.lm2:25177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25177) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:25177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25177)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24c9e7eead3c3a39).

  <a id="reading-method-capi_24c9e7eead3c3a39"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25684)

  Создайте интерполятор из прототипа прототипа фильтра (оконная function Кайзера-Бесселя)

  **Форма вызова [`firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25684):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create_kaiser(input__interp input__m input__as)
  ```

  **Реализация C:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-81)

  Источник: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4322) · [LMX adapter: audio.lm2:25675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25675) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:25675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25675)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5d6d24c43fccc4e).

  <a id="reading-method-capi_d5d6d24c43fccc4e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30715)

  Создайте object линейного интерполятора

  **Форма вызова [`firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30715):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create_linear(input__interp)
  ```

  **Реализация C:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-148)

  Источник: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4343) · [LMX adapter: audio.lm2:30709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30709) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:30709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30709)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7bfe88ae7fd333aa).

  <a id="reading-method-capi_7bfe88ae7fd333aa"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15881)

  Создайте object интерполятора из прототипа фильтра

  **Форма вызова [`firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15881):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **Реализация C:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-115)

  Источник: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4331) · [LMX adapter: audio.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15869) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15869)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dfb6ec7333d18c7).

  <a id="reading-method-capi_2dfb6ec7333d18c7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30685)

  Создайте object интерполятора окна

  **Форма вызова [`firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30685):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create_window(input__interp input__m)
  ```

  **Реализация C:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-167)

  Источник: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4347) · [LMX adapter: audio.lm2:30678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30678) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:30678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30678)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de35a8a6ff1babcd).

  <a id="reading-method-capi_de35a8a6ff1babcd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7535)

  Уничтожить object фиринтерпа, освободив всю внутреннюю memory.

  **Форма вызова [`firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7535):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_destroy(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-204)

  Источник: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4356) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7529) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_58b399811ffc8cb1).

  <a id="reading-method-capi_58b399811ffc8cb1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13433)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13433):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-259)

  Источник: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4383) · [LMX adapter: audio.lm2:13423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13423) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:13423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13423)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b20c6d67334234ea).

  <a id="reading-method-capi_b20c6d67334234ea"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13476)

  Выполните интерполяцию на блоке входных выборок, увеличив частоту дискретизации входных данных на коэффициент интерполяции \(M\).

  **Форма вызова [`firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13476):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-279)

  Источник: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4392) · [LMX adapter: audio.lm2:13463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13463) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:13463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13463)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38a8bc6c91c76e4e).

  <a id="reading-method-capi_38a8bc6c91c76e4e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13458)

  Выполнить интерполяцию с нулевым входным значением (например, очистить внутреннее состояние)

  **Форма вызова [`firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13458):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_flush(input__q input__y)
  ```

  **Реализация C:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-295)

  Источник: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4403) · [LMX adapter: audio.lm2:13450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13450) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:13450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13450)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f772bba6c7fd0ae).

  <a id="reading-method-capi_2f772bba6c7fd0ae"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7557)

  Получить коэффициент интерполяции

  **Форма вызова [`firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7557):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_get_interp_rate(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-226)

  Источник: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4365) · [LMX adapter: audio.lm2:7551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7551) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:7551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_68448050cf543af3).

  <a id="reading-method-capi_68448050cf543af3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13446)

  Получите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13446):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-249)

  Источник: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4377) · [LMX adapter: audio.lm2:13438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13438) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:13438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13438)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2fb1f77f1b344ed).

  <a id="reading-method-capi_b2fb1f77f1b344ed"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7563)

  Получить длину подфильтра (длину каждого многофазного фильтра)

  **Форма вызова [`firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7563):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_get_sub_len(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-232)

  Источник: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4368) · [LMX adapter: audio.lm2:7551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7551) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:7551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d77e9272cf68166).

  <a id="reading-method-capi_8d77e9272cf68166"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7541)

  Распечатать внутренние свойства object fiinterp на стандартный вывод

  **Форма вызова [`firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7541):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_print(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-213)

  Источник: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4359) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7529) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e134f21b2a7a76c9).

  <a id="reading-method-capi_e134f21b2a7a76c9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7547)

  Сбросить внутреннее состояние

  **Форма вызова [`firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7547):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_reset(input__q)
  ```

  **Реализация C:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-220)

  Источник: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4362) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7529) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_177877a5e8b86521).

  <a id="reading-method-capi_177877a5e8b86521"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13418)

  Установите выходное масштабирование для интерполятора

  **Форма вызова [`firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13418):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=ru#line-240)

  Источник: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4371) · [LMX adapter: audio.lm2:13410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13410) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4410) · [LMX adapter: audio.lm2:13410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef3b120b1066e0cd).

  <a id="reading-method-capi_ef3b120b1066e0cd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-firpfb"></a>
### Полифазный банк фильтров

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_num_filters`, `_i` | Число фаз банка и индекс выбранной фазы. |
| `_x`, `_y`, `_n` | Входные/выходные отсчёты; блок обрабатывает `_n` отсчётов выбранной фазой. |
| `_type`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio.dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7574)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7574):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_copy(input__q)
  ```

  <a id="worked-capi_374a4b65fc94500a"></a>
  **Пример на LMX · `firpfb_cccf_copy`**

  Соберём входные данные для `firpfb_cccf_copy` в одном описании метода.

  ```lm2
  ReadFirpfbCccfCopy:
      _q :audio.dsp\liquid_dsp\firpfb_cccf
      return: audio.dsp\liquid_dsp\firpfb_cccf
      run:
          return: audio.dsp\liquid_dsp\firpfb_cccf_copy(_q)
  ```

  При вызове `run` получим значение типа `firpfb_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-262)

  Источник: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4219) · [LMX adapter: audio.lm2:7568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7568) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:7568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_374a4b65fc94500a).

  <a id="reading-method-capi_374a4b65fc94500a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25469)

  Создайте object firpfb с подфильтрами _num_filters, каждый из которых имеет ровно _h_len/_num_filters коэффициенты из внешнего array коэффициентов, кратных _num_filters), _h_len >= _num_filters.

  **Форма вызова [`firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25469):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create(input__num_filters input__h input__h_len)
  ```

  **Реализация C:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-45)

  Источник: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4150) · [LMX adapter: audio.lm2:25458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25458) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:25458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25458)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d3856b0a947b61a).

  <a id="reading-method-capi_7d3856b0a947b61a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31115)

  Создайте object firpfb с помощью method проектирования оконного синхрофильтра Кайзера-Бесселя, используя значения по умолчанию для частоты среза и затухания в полосе задерживания. Это эквивалентно: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) , который создает фильтр Найквиста на соответствующей частоте среза.

  **Форма вызова [`firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31115):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create_default(input__num_filters input__m)
  ```

  **Реализация C:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-95)

  Источник: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4161) · [LMX adapter: audio.lm2:31106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31106) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:31106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31106)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_535cb470b49d579f).

  <a id="reading-method-capi_535cb470b49d579f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16190)

  Создать на основе прототипа Найквиста производной с квадратным корнем

  **Форма вызова [`firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16190):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **Реализация C:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-179)

  Источник: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4194) · [LMX adapter: audio.lm2:16178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16178) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:16178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1923bab3a7aca921).

  <a id="reading-method-capi_1923bab3a7aca921"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25833)

  Создайте object firpfb, используя method проектирования оконного фильтра Sinc Кайзера-Бесселя.

  **Форма вызова [`firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25833):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **Реализация C:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-106)

  Источник: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4171) · [LMX adapter: audio.lm2:25823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25823) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:25823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25823)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_47b007beec7593e5).

  <a id="reading-method-capi_47b007beec7593e5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16200)

  Создайте firpfb из прототипа Найквиста с квадратным корнем

  **Форма вызова [`firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16200):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **Реализация C:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-142)

  Источник: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4182) · [LMX adapter: audio.lm2:16178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16178) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:16178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_505793b252ff18db).

  <a id="reading-method-capi_505793b252ff18db"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7584)

  Уничтожить object firpfb, освободив всю внутреннюю memory и уничтожив все внутренние object.

  **Форма вызова [`firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7584):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_destroy(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-286)

  Источник: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4222) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7578) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f8e034e7e9d0223).

  <a id="reading-method-capi_4f8e034e7e9d0223"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13545)

  Выполнить векторное скалярное произведение внутреннего buffer фильтра и коэффициентов, используя коэффициенты из подфильтра с index _i.

  **Форма вызова [`firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13545):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_execute(input__q input__i input__y)
  ```

  **Реализация C:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-349)

  Источник: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4257) · [LMX adapter: audio.lm2:13534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13534) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:13534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13534)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e2455bee2519c6d5).

  <a id="reading-method-capi_e2455bee2519c6d5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13583)

  Выполните фильтр на блоке входных выборок, используя index _i. Разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13583):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **Реализация C:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-377)

  Источник: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4266) · [LMX adapter: audio.lm2:13568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13568) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:13568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54bcea6d84edb771).

  <a id="reading-method-capi_54bcea6d84edb771"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13514)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13514):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-323)

  Источник: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4235) · [LMX adapter: audio.lm2:13506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13506) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:13506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13506)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c06ba471c00569e).

  <a id="reading-method-capi_5c06ba471c00569e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7590)

  Распечатать parameter object firpfb на стандартный вывод

  **Форма вызова [`firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7590):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_print(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-298)

  Источник: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4226) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7578) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ce8b2ff3c9d8483).

  <a id="reading-method-capi_4ce8b2ff3c9d8483"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L13501)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L13501):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_push(input__q input__x)
  ```

  **Реализация C:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-331)

  Источник: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4244) · [LMX adapter: audio.lm2:13493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13493) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:13493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13493)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e973f82d6662333).

  <a id="reading-method-capi_8e973f82d6662333"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13563)

  Воссоздайте object firpfb потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется. кратное _num_filters), _h_len >= _num_filters

  **Форма вызова [`firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13563):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **Реализация C:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-234)

  Источник: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4206) · [LMX adapter: audio.lm2:13550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13550) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:13550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13550)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_418b491c4bea6abc).

  <a id="reading-method-capi_418b491c4bea6abc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7596)

  Сбросить внутренний buffer object firpfb

  **Форма вызова [`firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7596):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_reset(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-309)

  Источник: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4241) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7578) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebf1def19901aeac).

  <a id="reading-method-capi_ebf1def19901aeac"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13489)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13489):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-315)

  Источник: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4229) · [LMX adapter: audio.lm2:13481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13481) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:13481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13481)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_73f87dad0686a222).

  <a id="reading-method-capi_73f87dad0686a222"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L13529)

  Записать блок сэмплов во внутренний buffer object.

  **Форма вызова [`firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L13529):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_write(input__q input__x input__n)
  ```

  **Реализация C:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-338)

  Источник: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4250) · [LMX adapter: audio.lm2:13519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13519) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4290) · [LMX adapter: audio.lm2:13519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_532e1d7216cd36dc).

  <a id="reading-method-capi_532e1d7216cd36dc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7607)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7607):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_copy(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-262)

  Источник: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4219) · [LMX adapter: audio.lm2:7601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7601) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:7601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7601)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d7aef14c56452593).

  <a id="reading-method-capi_d7aef14c56452593"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25204)

  Создайте object firpfb с подфильтрами _num_filters, каждый из которых имеет ровно _h_len/_num_filters коэффициенты из внешнего array коэффициентов, кратных _num_filters), _h_len >= _num_filters.

  **Форма вызова [`firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25204):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create(input__num_filters input__h input__h_len)
  ```

  **Реализация C:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-45)

  Источник: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4150) · [LMX adapter: audio.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25193) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25193)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22bdeffd9b23e92e).

  <a id="reading-method-capi_22bdeffd9b23e92e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31128)

  Создайте object firpfb с помощью method проектирования оконного синхрофильтра Кайзера-Бесселя, используя значения по умолчанию для частоты среза и затухания в полосе задерживания. Это эквивалентно: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) , который создает фильтр Найквиста на соответствующей частоте среза.

  **Форма вызова [`firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31128):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create_default(input__num_filters input__m)
  ```

  **Реализация C:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-95)

  Источник: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4161) · [LMX adapter: audio.lm2:31119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31119) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:31119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31119)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cafc23b3c8668fa).

  <a id="reading-method-capi_2cafc23b3c8668fa"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16216)

  Создать на основе прототипа Найквиста производной с квадратным корнем

  **Форма вызова [`firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16216):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **Реализация C:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-179)

  Источник: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4194) · [LMX adapter: audio.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16204) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3028adf02712ea18).

  <a id="reading-method-capi_3028adf02712ea18"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25847)

  Создайте object firpfb, используя method проектирования оконного фильтра Sinc Кайзера-Бесселя.

  **Форма вызова [`firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25847):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **Реализация C:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-106)

  Источник: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4171) · [LMX adapter: audio.lm2:25837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25837) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:25837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25837)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7dd8c45ae569d78).

  <a id="reading-method-capi_e7dd8c45ae569d78"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16226)

  Создайте firpfb из прототипа Найквиста с квадратным корнем

  **Форма вызова [`firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16226):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **Реализация C:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-142)

  Источник: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4182) · [LMX adapter: audio.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16204) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_576d9ab4ac2225fd).

  <a id="reading-method-capi_576d9ab4ac2225fd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7617)

  Уничтожить object firpfb, освободив всю внутреннюю memory и уничтожив все внутренние object.

  **Форма вызова [`firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7617):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_destroy(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-286)

  Источник: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4222) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7611) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7611)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1d111f51651ebda4).

  <a id="reading-method-capi_1d111f51651ebda4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13671)

  Выполнить векторное скалярное произведение внутреннего buffer фильтра и коэффициентов, используя коэффициенты из подфильтра с index _i.

  **Форма вызова [`firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13671):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_execute(input__q input__i input__y)
  ```

  **Реализация C:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-349)

  Источник: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4257) · [LMX adapter: audio.lm2:13660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13660) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:13660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f68e634de2620bf0).

  <a id="reading-method-capi_f68e634de2620bf0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13691)

  Выполните фильтр на блоке входных выборок, используя index _i. Разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13691):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **Реализация C:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-377)

  Источник: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4266) · [LMX adapter: audio.lm2:13676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13676) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:13676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13676)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e5cc65f424871cbb).

  <a id="reading-method-capi_e5cc65f424871cbb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13622)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13622):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-323)

  Источник: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4235) · [LMX adapter: audio.lm2:13614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13614) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:13614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13614)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_53e398951b41991e).

  <a id="reading-method-capi_53e398951b41991e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7623)

  Распечатать parameter object firpfb на стандартный вывод

  **Форма вызова [`firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7623):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_print(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-298)

  Источник: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4226) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7611) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7611)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_718ffa200b8a6a8e).

  <a id="reading-method-capi_718ffa200b8a6a8e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13609)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13609):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_push(input__q input__x)
  ```

  **Реализация C:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-331)

  Источник: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4244) · [LMX adapter: audio.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13601) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13601)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eddc8d3d888120f7).

  <a id="reading-method-capi_eddc8d3d888120f7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13655)

  Воссоздайте object firpfb потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется. кратное _num_filters), _h_len >= _num_filters

  **Форма вызова [`firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13655):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **Реализация C:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-234)

  Источник: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4206) · [LMX adapter: audio.lm2:13642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13642) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:13642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13642)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46f9477ba7f6d0d9).

  <a id="reading-method-capi_46f9477ba7f6d0d9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7629)

  Сбросить внутренний buffer object firpfb

  **Форма вызова [`firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7629):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_reset(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-309)

  Источник: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4241) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7611) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7611)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c14cc3e9b18f86e9).

  <a id="reading-method-capi_c14cc3e9b18f86e9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13596)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13596):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-315)

  Источник: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4229) · [LMX adapter: audio.lm2:13588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13588) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:13588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13588)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_88c1a67a65678ce1).

  <a id="reading-method-capi_88c1a67a65678ce1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L13637)

  Записать блок сэмплов во внутренний buffer object.

  **Форма вызова [`firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L13637):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-338)

  Источник: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4250) · [LMX adapter: audio.lm2:13627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13627) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4285) · [LMX adapter: audio.lm2:13627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13627)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29caad42bcf98604).

  <a id="reading-method-capi_29caad42bcf98604"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7640)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7640):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_copy(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-262)

  Источник: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4219) · [LMX adapter: audio.lm2:7634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7634) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:7634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7634)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4da3078c8f25cbc).

  <a id="reading-method-capi_f4da3078c8f25cbc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25219)

  Создайте object firpfb с подфильтрами _num_filters, каждый из которых имеет ровно _h_len/_num_filters коэффициенты из внешнего array коэффициентов, кратных _num_filters), _h_len >= _num_filters.

  **Форма вызова [`firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25219):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create(input__num_filters input__h input__h_len)
  ```

  **Реализация C:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-45)

  Источник: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4150) · [LMX adapter: audio.lm2:25208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25208) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:25208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25208)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df2f9e66c067926b).

  <a id="reading-method-capi_df2f9e66c067926b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31141)

  Создайте object firpfb с помощью method проектирования оконного синхрофильтра Кайзера-Бесселя, используя значения по умолчанию для частоты среза и затухания в полосе задерживания. Это эквивалентно: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) , который создает фильтр Найквиста на соответствующей частоте среза.

  **Форма вызова [`firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31141):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create_default(input__num_filters input__m)
  ```

  **Реализация C:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-95)

  Источник: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4161) · [LMX adapter: audio.lm2:31132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31132) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:31132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31132)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ebb5da4e690af2c).

  <a id="reading-method-capi_7ebb5da4e690af2c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16242)

  Создать на основе прототипа Найквиста производной с квадратным корнем

  **Форма вызова [`firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16242):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **Реализация C:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-179)

  Источник: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4194) · [LMX adapter: audio.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16230) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16230)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae5772a97400c48a).

  <a id="reading-method-capi_ae5772a97400c48a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25861)

  Создайте object firpfb, используя method проектирования оконного фильтра Sinc Кайзера-Бесселя.

  **Форма вызова [`firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25861):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **Реализация C:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-106)

  Источник: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4171) · [LMX adapter: audio.lm2:25851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25851) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:25851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25851)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87a9c9ee57ae69df).

  <a id="reading-method-capi_87a9c9ee57ae69df"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16252)

  Создайте firpfb из прототипа Найквиста с квадратным корнем

  **Форма вызова [`firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16252):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **Реализация C:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-142)

  Источник: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4182) · [LMX adapter: audio.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16230) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16230)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_887e3029a08522b9).

  <a id="reading-method-capi_887e3029a08522b9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7650)

  Уничтожить object firpfb, освободив всю внутреннюю memory и уничтожив все внутренние object.

  **Форма вызова [`firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7650):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_destroy(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-286)

  Источник: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4222) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7644) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7644)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6640c9b7716925c6).

  <a id="reading-method-capi_6640c9b7716925c6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13760)

  Выполнить векторное скалярное произведение внутреннего buffer фильтра и коэффициентов, используя коэффициенты из подфильтра с index _i.

  **Форма вызова [`firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13760):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_execute(input__q input__i input__y)
  ```

  **Реализация C:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-349)

  Источник: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4257) · [LMX adapter: audio.lm2:13749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13749) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:13749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13749)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_745b5f3bacce4c62).

  <a id="reading-method-capi_745b5f3bacce4c62"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13798)

  Выполните фильтр на блоке входных выборок, используя index _i. Разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13798):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **Реализация C:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-377)

  Источник: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4266) · [LMX adapter: audio.lm2:13783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13783) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:13783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d089bc2cc62f95b).

  <a id="reading-method-capi_2d089bc2cc62f95b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13729)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13729):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-323)

  Источник: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4235) · [LMX adapter: audio.lm2:13721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13721) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:13721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_852345377d1cab84).

  <a id="reading-method-capi_852345377d1cab84"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7656)

  Распечатать parameter object firpfb на стандартный вывод

  **Форма вызова [`firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7656):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_print(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-298)

  Источник: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4226) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7644) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7644)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85d0d641864da446).

  <a id="reading-method-capi_85d0d641864da446"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13716)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13716):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-331)

  Источник: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4244) · [LMX adapter: audio.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13708) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13708)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_301c8d3cd0d36450).

  <a id="reading-method-capi_301c8d3cd0d36450"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13778)

  Воссоздайте object firpfb потенциально другой длины с другими коэффициентами. Если длина фильтра не изменяется, перераспределение memory не выполняется. кратное _num_filters), _h_len >= _num_filters

  **Форма вызова [`firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13778):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **Реализация C:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-234)

  Источник: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4206) · [LMX adapter: audio.lm2:13765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13765) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:13765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13765)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f566bddf06bb44f).

  <a id="reading-method-capi_6f566bddf06bb44f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7662)

  Сбросить внутренний buffer object firpfb

  **Форма вызова [`firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7662):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_reset(input__q)
  ```

  **Реализация C:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-309)

  Источник: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4241) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7644) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7644)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75100551d0ef1780).

  <a id="reading-method-capi_75100551d0ef1780"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13704)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13704):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-315)

  Источник: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4229) · [LMX adapter: audio.lm2:13696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13696) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:13696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13696)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_79bc27dd013805d1).

  <a id="reading-method-capi_79bc27dd013805d1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13744)

  Записать блок сэмплов во внутренний buffer object.

  **Форма вызова [`firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13744):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_write(input__q input__x input__n)
  ```

  **Реализация C:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=ru#line-338)

  Источник: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4250) · [LMX adapter: audio.lm2:13734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13734) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4280) · [LMX adapter: audio.lm2:13734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13734)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_822a6e42c212bc57).

  <a id="reading-method-capi_822a6e42c212bc57"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-firpfbch"></a>
### Разделение и объединение каналов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_M`, `_m` | Число каналов и полудлина прототипа фильтра. |
| `_x`, `_y` | Буферы анализа/синтеза каналов. Для `firpfbch` блок содержит M отсчётов; у `firpfbch2` одна сторона содержит M/2, другая M. |
| `_h`, `_p` | `_p` — число коэффициентов на канал; `_h` содержит `_M × _p` коэффициентов прототипа. |
| `_type`, `_ftype`, `_beta`, `_As` | Режим анализа/синтеза, тип прототипа, roll-off и подавление в dB. |

- [`audio.dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7673)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7673):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_copy(input__q)
  ```

  **Реализация C:** [firpfbch2.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-179)

  Источник: [liquid.h:9584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9584) · [LMX adapter: audio.lm2:7667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7667) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:7667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7667)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6fa894d8b483d68).

  <a id="reading-method-capi_b6fa894d8b483d68"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16088)

  Создайте object firpfbch2 с фильтром-прототипом из внешних коэффициентов.

  **Форма вызова [`firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16088):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_create(input__type input__M input__m input__h)
  ```

  **Реализация C:** [firpfbch2.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-68)

  Источник: [liquid.h:9563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9563) · [LMX adapter: audio.lm2:16077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16077) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:16077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16077)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dda3496480d32a7a).

  <a id="reading-method-capi_dda3496480d32a7a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15754)

  Создайте object firpfbch2, используя прототип окна Kaiser.

  **Форма вызова [`firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15754):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_create_kaiser(input__type input__M input__m input__As)
  ```

  **Реализация C:** [firpfbch2.proto.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-132)

  Источник: [liquid.h:9574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9574) · [LMX adapter: audio.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15743) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15743)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3b397b9b888e1f7).

  <a id="reading-method-capi_d3b397b9b888e1f7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7683)

  Уничтожить object firpfbch2, освободив внутреннюю memory.

  **Форма вызова [`firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7683):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_destroy(input__q)
  ```

  **Реализация C:** [firpfbch2.proto.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-212)

  Источник: [liquid.h:9587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9587) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7677) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83a75b4ff76f403f).

  <a id="reading-method-capi_83a75b4ff76f403f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13812)

  Выполнить канализатор банка фильтров LIQUID_ANALYZER: вход: M/2, выход: M LIQUID_SYNTHESIZER: вход: M, выход: M/2

  **Форма вызова [`firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13812):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firpfbch2.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-382)

  Источник: [liquid.h:9605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9605) · [LMX adapter: audio.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13803) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13803)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86de8c1f934bdb97).

  <a id="reading-method-capi_86de8c1f934bdb97"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L7711)

  Получить количество каналов, М

  **Форма вызова [`firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L7711):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_get_M(input__q)
  ```

  **Реализация C:** [firpfbch2.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-271)

  Источник: [liquid.h:9599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9599) · [LMX adapter: audio.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7705) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7705)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5aa18c15ba00ddfd).

  <a id="reading-method-capi_5aa18c15ba00ddfd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7717)

  Получить полудлину фильтра-прототипа, м

  **Форма вызова [`firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7717):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_get_m(input__q)
  ```

  **Реализация C:** [firpfbch2.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-277)

  Источник: [liquid.h:9602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9602) · [LMX adapter: audio.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7705) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7705)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d2c4149566306d2).

  <a id="reading-method-capi_3d2c4149566306d2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L7689)

  Получите type: LIQUID_ANALYZER или LIQUID_SYNTHESIZER.

  **Форма вызова [`firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L7689):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_get_type(input__q)
  ```

  **Реализация C:** [firpfbch2.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-265)

  Источник: [liquid.h:9596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9596) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7677) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_919a5765ef357e4b).

  <a id="reading-method-capi_919a5765ef357e4b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7695)

  Распечатать внутренние данные object firpfbch2

  **Форма вызова [`firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7695):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_print(input__q)
  ```

  **Реализация C:** [firpfbch2.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-256)

  Источник: [liquid.h:9593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9593) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7677) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f25e83d0e85efb6).

  <a id="reading-method-capi_6f25e83d0e85efb6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7701)

  Сброс внутренних компонентов object firpfbch2

  **Форма вызова [`firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7701):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_reset(input__q)
  ```

  **Реализация C:** [firpfbch2.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=ru#line-240)

  Источник: [liquid.h:9590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9590) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7677) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9615) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7677)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3304d2ce9163f17d).

  <a id="reading-method-capi_3304d2ce9163f17d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13826)

  Выполнить банк фильтров в качестве анализатора блока образцов.

  **Форма вызова [`firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13826):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_analyzer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firpfbch.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-313)

  Источник: [liquid.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9525) · [LMX adapter: audio.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13817) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9539) · [LMX adapter: audio.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a033093e476fed81).

  <a id="reading-method-capi_a033093e476fed81"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16119)

  Создайте object канализатора многофазного банка фильтров с конечной импульсной характеристикой из внешних коэффициентов

  **Форма вызова [`firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16119):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_create(input__type input__M input__p input__h)
  ```

  **Реализация C:** [firpfbch.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-69)

  Источник: [liquid.h:9473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9473) · [LMX adapter: audio.lm2:16108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16108) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9539) · [LMX adapter: audio.lm2:16108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16108)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d78560a1c02c9bb).

  <a id="reading-method-capi_7d78560a1c02c9bb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15769)

  Создайте object-канализатор многофазного банка фильтров FIR с прототипом фильтра на основе оконного проекта Кайзера.

  **Форма вызова [`firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15769):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_create_kaiser(input__type input__M input__m input__As)
  ```

  **Реализация C:** [firpfbch.proto.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-141)

  Источник: [liquid.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9484) · [LMX adapter: audio.lm2:15758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15758) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9539) · [LMX adapter: audio.lm2:15758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b45d70ec22528dcc).

  <a id="reading-method-capi_b45d70ec22528dcc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16020)

  Создайте object канализатора многофазного банка фильтров FIR с прототипом фильтра корня-Найквиста.

  **Форма вызова [`firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16020):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_create_rnyquist(input__type input__M input__m input__beta input__ftype)
  ```

  **Реализация C:** [firpfbch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-183)

  Источник: [liquid.h:9495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9495) · [LMX adapter: audio.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16007) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9539) · [LMX adapter: audio.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16007)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de8dc143be16cc6f).

  <a id="reading-method-capi_de8dc143be16cc6f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7728)

  Уничтожить object firpfbch

  **Форма вызова [`firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7728):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_destroy(input__q)
  ```

  **Реализация C:** [firpfbch.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-225)

  Источник: [liquid.h:9508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9508) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7722) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9539) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7722)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e993a4d58afa3d9c).

  <a id="reading-method-capi_e993a4d58afa3d9c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7734)

  Вывести внутренние parameter firpfbch на стандартный вывод

  **Форма вызова [`firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7734):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_print(input__q)
  ```

  **Реализация C:** [firpfbch.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-264)

  Источник: [liquid.h:9514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9514) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7722) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9539) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7722)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5737dda9e08ac93e).

  <a id="reading-method-capi_5737dda9e08ac93e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7740)

  Очистить/сбросить внутреннее состояние firpfbch

  **Форма вызова [`firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7740):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_reset(input__q)
  ```

  **Реализация C:** [firpfbch.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-251)

  Источник: [liquid.h:9511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9511) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7722) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9539) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7722)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_821684fecf3cab3b).

  <a id="reading-method-capi_821684fecf3cab3b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13834)

  Выполнить банк фильтров как синтезатор на блоке сэмплов

  **Форма вызова [`firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13834):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_synthesizer_execute(input__q input__x input__y)
  ```

  <a id="worked-capi_c9859e51e3df01aa"></a>
  **Пример на LMX · `firpfbch_cccf_synthesizer_execute`**

  Подадим по одному комплексному символу из каждого канала на вход банка фильтров. В `outputSamples` отведено по одному месту на канал.

  ```lm2
  int:
      status := audio.dsp\liquid_dsp\firpfbch_cccf_synthesizer_execute(bank channelSymbols outputSamples)
      ready := status = 0
  ```

  При нулевом коде в `outputSamples` лежит очередной блок отсчётов объединённого сигнала.

  **Реализация C:** [firpfbch.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-280)

  Источник: [liquid.h:9517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9517) · [LMX adapter: audio.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13817) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9539) · [LMX adapter: audio.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c9859e51e3df01aa).

  <a id="reading-method-capi_c9859e51e3df01aa"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13848)

  Выполнить банк фильтров в качестве анализатора блока образцов.

  **Форма вызова [`firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13848):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_analyzer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firpfbch.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-313)

  Источник: [liquid.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9525) · [LMX adapter: audio.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13839) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9534) · [LMX adapter: audio.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3494704b45ec0aa6).

  <a id="reading-method-capi_3494704b45ec0aa6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16103)

  Создайте object канализатора многофазного банка фильтров с конечной импульсной характеристикой из внешних коэффициентов

  **Форма вызова [`firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16103):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_create(input__type input__M input__p input__h)
  ```

  **Реализация C:** [firpfbch.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-69)

  Источник: [liquid.h:9473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9473) · [LMX adapter: audio.lm2:16092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16092) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9534) · [LMX adapter: audio.lm2:16092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c838dc848e42c8f0).

  <a id="reading-method-capi_c838dc848e42c8f0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15784)

  Создайте object-канализатор многофазного банка фильтров FIR с прототипом фильтра на основе оконного проекта Кайзера.

  **Форма вызова [`firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15784):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_create_kaiser(input__type input__M input__m input__As)
  ```

  **Реализация C:** [firpfbch.proto.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-141)

  Источник: [liquid.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9484) · [LMX adapter: audio.lm2:15773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15773) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9534) · [LMX adapter: audio.lm2:15773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15773)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d00a9492c657a5e).

  <a id="reading-method-capi_8d00a9492c657a5e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16037)

  Создайте object канализатора многофазного банка фильтров FIR с прототипом фильтра корня-Найквиста.

  **Форма вызова [`firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16037):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_create_rnyquist(input__type input__M input__m input__beta input__ftype)
  ```

  **Реализация C:** [firpfbch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-183)

  Источник: [liquid.h:9495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9495) · [LMX adapter: audio.lm2:16024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16024) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9534) · [LMX adapter: audio.lm2:16024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16024)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1255322d560564b9).

  <a id="reading-method-capi_1255322d560564b9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7751)

  Уничтожить object firpfbch

  **Форма вызова [`firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7751):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_destroy(input__q)
  ```

  **Реализация C:** [firpfbch.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-225)

  Источник: [liquid.h:9508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9508) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7745) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9534) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3418df1ccd5df5a5).

  <a id="reading-method-capi_3418df1ccd5df5a5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7757)

  Вывести внутренние parameter firpfbch на стандартный вывод

  **Форма вызова [`firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7757):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_print(input__q)
  ```

  **Реализация C:** [firpfbch.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-264)

  Источник: [liquid.h:9514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9514) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7745) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9534) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cca54de91dd328ca).

  <a id="reading-method-capi_cca54de91dd328ca"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7763)

  Очистить/сбросить внутреннее состояние firpfbch

  **Форма вызова [`firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7763):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_reset(input__q)
  ```

  **Реализация C:** [firpfbch.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-251)

  Источник: [liquid.h:9511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9511) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7745) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9534) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dcfea3bef9f0db94).

  <a id="reading-method-capi_dcfea3bef9f0db94"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13856)

  Выполнить банк фильтров как синтезатор на блоке сэмплов

  **Форма вызова [`firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13856):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_synthesizer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [firpfbch.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=ru#line-280)

  Источник: [liquid.h:9517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9517) · [LMX adapter: audio.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13839) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9534) · [LMX adapter: audio.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5890fdaa517f0052).

  <a id="reading-method-capi_5890fdaa517f0052"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-firpfbchr"></a>
### Банк каналов с рациональным отношением частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_chans`, `_decim` | Число каналов P и коэффициент децимации M: на шаг обрабатываются M входных и P выходных отсчётов. |
| `_x`, `_y` | Входной буфер из M отсчётов и выходной из P отсчётов. |
| `_m`, `_h`, `_as` | Полудлина прототипа, его коэффициенты либо требуемое подавление в dB. |

- [`audio.dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26315)

  Создайте object канализатора передискретизации с рациональной скоростью (firpfbchr), напрямую задав коэффициенты фильтра.

  **Форма вызова [`firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26315):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_create(input__chans input__decim input__m input__h)
  ```

  **Реализация C:** [firpfbchr.proto.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-62)

  Источник: [liquid.h:9633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9633) · [LMX adapter: audio.lm2:26305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26305) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:26305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26305)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f9f40cfaaa51cdaa).

  <a id="reading-method-capi_f9f40cfaaa51cdaa"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26248)

  Создайте object канализатора передискретизации с рациональной скоростью (firpfbchr), задав parameter конструкции фильтра для прототипа Кайзера.

  **Форма вызова [`firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26248):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_create_kaiser(input__chans input__decim input__m input__as)
  ```

  **Реализация C:** [firpfbchr.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-125)

  Источник: [liquid.h:9644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9644) · [LMX adapter: audio.lm2:26237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26237) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:26237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26237)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71aa99c2dcca7581).

  <a id="reading-method-capi_71aa99c2dcca7581"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7774)

  Уничтожить object firpfbchr, освободив внутреннюю memory

  **Форма вызова [`firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7774):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_destroy(input__q)
  ```

  **Реализация C:** [firpfbchr.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-173)

  Источник: [liquid.h:9655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9655) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7768) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7768)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5e6e951c4308b253).

  <a id="reading-method-capi_5e6e951c4308b253"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13881)

  Выполнить канализатор банка фильтров, записывая сложные выборки основной полосы для каждого канала в выходной array.

  **Форма вызова [`firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13881):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_execute(input__q input__y)
  ```

  **Реализация C:** [firpfbchr.proto.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-270)

  Источник: [liquid.h:9687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9687) · [LMX adapter: audio.lm2:13873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13873) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:13873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b3417ab3583f196).

  <a id="reading-method-capi_1b3417ab3583f196"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L7795)

  **Форма вызова [`firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L7795):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_M(input__q)
  ```

  **Реализация C:** [firpfbchr.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-220)

  Источник: [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_506eff188a99df02).

  <a id="reading-method-capi_506eff188a99df02"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L7800)

  **Форма вызова [`firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L7800):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_P(input__q)
  ```

  **Реализация C:** [firpfbchr.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-232)

  Источник: [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29f0841e33490f72).

  <a id="reading-method-capi_29f0841e33490f72"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7806)

  Получить коэффициент децимации для канализатора

  **Форма вызова [`firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7806):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_decim_rate(input__q)
  ```

  <a id="worked-capi_f43c1c88e2a410bc"></a>
  **Пример на LMX · `firpfbchr_crcf_get_decim_rate`**

  Сравним результат `firpfbchr_crcf_get_decim_rate` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firpfbchr_crcf_get_decim_rate(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [firpfbchr.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-238)

  Источник: [liquid.h:9675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9675) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7790) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f43c1c88e2a410bc).

  <a id="reading-method-capi_f43c1c88e2a410bc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7812)

  получить полудлину прототипа фильтра канализатора

  **Форма вызова [`firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7812):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_m(input__q)
  ```

  **Реализация C:** [firpfbchr.proto.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-244)

  Источник: [liquid.h:9678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9678) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7790) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eaaaad35b1e55b72).

  <a id="reading-method-capi_eaaaad35b1e55b72"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L7818)

  Получить количество выходных каналов в канализаторе

  **Форма вызова [`firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L7818):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_num_channels(input__q)
  ```

  **Реализация C:** [firpfbchr.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-226)

  Источник: [liquid.h:9668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9668) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7790) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c89a9276c3afaa62).

  <a id="reading-method-capi_c89a9276c3afaa62"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7780)

  Вывести внутренние данные object firpfbchr на стандартный вывод

  **Форма вызова [`firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7780):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_print(input__q)
  ```

  **Реализация C:** [firpfbchr.proto.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-212)

  Источник: [liquid.h:9661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9661) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7768) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7768)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92ec3259b7c0c77b).

  <a id="reading-method-capi_92ec3259b7c0c77b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13869)

  Поместите buffer образцов в банк фильтров.

  **Форма вызова [`firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13869):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_push(input__q input__x)
  ```

  **Реализация C:** [firpfbchr.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-252)

  Источник: [liquid.h:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9681) · [LMX adapter: audio.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13861) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13861)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8641921198684b19).

  <a id="reading-method-capi_8641921198684b19"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7786)

  Сброс внутреннего состояния и buffer object firpfbchr

  **Форма вызова [`firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7786):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_reset(input__q)
  ```

  **Реализация C:** [firpfbchr.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=ru#line-198)

  Источник: [liquid.h:9658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9658) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7768) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-9695) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7768)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_05b599698677029f).

  <a id="reading-method-capi_05b599698677029f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
